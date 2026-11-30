# SPDX-License-Identifier: AGPL-3.0-only
"""Server-side Google and Facebook OAuth; browser sessions remain Django sessions."""
import json
import logging
import secrets
from datetime import timedelta
from urllib.parse import parse_qs, urlencode, urlsplit

from django.conf import settings
from django.contrib.auth import login
from django.db import IntegrityError, transaction
from django.http import HttpResponseRedirect, JsonResponse
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET, require_POST

from apps.core.errors import DomainError, ErrorCode
from . import services
from .backends import LocalAwareBackend
from .models import SocialIdentity, User


PROVIDERS = {
    'google': {
        'policy': 'google_login',
        'client_id': 'GOOGLE_OAUTH_CLIENT_ID',
        'client_secret': 'GOOGLE_OAUTH_CLIENT_SECRET',
        'redirect_uri': 'GOOGLE_OAUTH_REDIRECT_URI',
    },
    'facebook': {
        'policy': 'facebook_login',
        'client_id': 'FACEBOOK_OAUTH_CLIENT_ID',
        'client_secret': 'FACEBOOK_OAUTH_CLIENT_SECRET',
        'redirect_uri': 'FACEBOOK_OAUTH_REDIRECT_URI',
    },
}
PENDING_SESSION_KEY = 'social_oauth_pending'
logger = logging.getLogger(__name__)


def _provider_config(provider):
    config = PROVIDERS.get(provider)
    if not config or not settings.POLICY['features'][config['policy']]:
        raise DomainError(ErrorCode.FEATURE_UNAVAILABLE)
    values = {key: getattr(settings, name) for key, name in config.items()
              if key in ('client_id', 'client_secret', 'redirect_uri')}
    if not all(values.values()):
        raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
    callback = urlsplit(values['redirect_uri'])
    loopback = callback.hostname in ('localhost', '127.0.0.1', '::1')
    local_http = settings.FUZZY_PANCAKE_ENVIRONMENT == 'local' and loopback and callback.scheme == 'http'
    if (callback.scheme != 'https' and not local_http) or not callback.hostname or callback.username or callback.password or callback.query or callback.fragment or callback.path != f'/auth/social/{provider}/callback/':
        raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
    return values


def provider_enabled(provider):
    """Return whether the provider is both policy-enabled and fully configured."""
    try:
        _provider_config(provider)
    except DomainError:
        return False
    return True


def _oauth_client(provider, config):
    from authlib.integrations.django_client import OAuth

    oauth = OAuth()
    if provider == 'google':
        oauth.register(
            name='google',
            client_id=config['client_id'],
            client_secret=config['client_secret'],
            server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
            client_kwargs={'scope': 'openid email profile'},
        )
    else:
        version = settings.FACEBOOK_GRAPH_API_VERSION
        oauth.register(
            name='facebook',
            client_id=config['client_id'],
            client_secret=config['client_secret'],
            authorize_url=f'https://www.facebook.com/{version}/dialog/oauth',
            access_token_url=f'https://graph.facebook.com/{version}/oauth/access_token',
            api_base_url=f'https://graph.facebook.com/{version}/',
            client_kwargs={'scope': 'email,public_profile'},
        )
    return getattr(oauth, provider)


def _read_start_data(request):
    if request.content_type == 'application/json':
        try:
            value = json.loads(request.body or b'{}')
        except (json.JSONDecodeError, UnicodeDecodeError):
            raise DomainError(ErrorCode.VALIDATION_INVALID) from None
        if not isinstance(value, dict):
            raise DomainError(ErrorCode.VALIDATION_INVALID)
        return value
    return request.POST

    def provider_enabled(provider):
        """Return whether the provider is both policy-enabled and fully configured."""
        try:
            _provider_config(provider)
        except DomainError:
            return False
        return True


def _capture_consent(data):
    fields_present = any(key in data for key in ('legalPublicationId', 'acceptTerms', 'acceptPrivacy'))
    if not fields_present:
        return None
    if data.get('acceptTerms') not in (True, 'true', 'on', '1') or data.get('acceptPrivacy') not in (True, 'true', 'on', '1'):
        raise DomainError(ErrorCode.VALIDATION_REQUIRED, 'acceptTerms')
    reference = data.get('legalPublicationId')
    if not reference:
        raise DomainError(ErrorCode.VALIDATION_REQUIRED, 'legalPublicationId')
    from apps.legal.services import registration_publication
    with transaction.atomic():
        publication, _ = registration_publication(reference)
    return str(publication.pk)


@require_POST
@never_cache
def start(request, provider):
    """Start login, optionally carrying consent for first-time account creation."""
    try:
        config = _provider_config(provider)
        if request.user.is_authenticated:
            raise DomainError(ErrorCode.CONFLICT)
        data = _read_start_data(request)
        publication_id = _capture_consent(data)
        services.throttle(f'social-start:{provider}:{request.META.get("REMOTE_ADDR", "")}')
        try:
            client = _oauth_client(provider, config)
            response = client.authorize_redirect(request, config['redirect_uri'])
        except Exception as error:
            if isinstance(error, DomainError):
                raise
            logger.exception('OAuth authorization URL creation failed for provider=%s', provider)
            raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE) from error
        query = parse_qs(urlsplit(response['Location']).query)
        state = query.get('state', [None])[0]
        if not state:
            raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
        now = int(timezone.now().timestamp())
        pending = {key: value for key, value in request.session.get(PENDING_SESSION_KEY, {}).items()
                   if value.get('expires_at', 0) > now}
        pending[state] = {
            'provider': provider,
            'publication_id': publication_id,
            'expires_at': now + 600,
        }
        request.session[PENDING_SESSION_KEY] = pending
        return JsonResponse({'authorizationUrl': response['Location']}, headers={'Cache-Control': 'no-store'})
    except DomainError as error:
        status = (503 if error.code == ErrorCode.PROVIDER_UNAVAILABLE else
                  429 if error.code == ErrorCode.RATE_LIMITED else
                  409 if error.code == ErrorCode.CONFLICT else 400)
        return JsonResponse({'error': error.as_dict()}, status=status, headers={'Cache-Control': 'no-store'})


def _profile(request, provider, config):
    client = _oauth_client(provider, config)
    token = client.authorize_access_token(request, timeout=10)
    if provider == 'google':
        claims = token.get('userinfo')
        if not claims:
            raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
        return {
            'subject': str(claims.get('sub') or ''),
            'email': claims.get('email'),
            'email_verified': claims.get('email_verified') is True or claims.get('email_verified') == 'true',
            'display_name': claims.get('name') or '',
        }
    response = client.get('me', token=token, params={'fields': 'id,name,email'}, timeout=10)
    data = response.json()
    return {
        'subject': str(data.get('id') or ''),
        'email': data.get('email'),
        'email_verified': False,
        'display_name': data.get('name') or '',
    }


def _new_username():
    config = settings.POLICY['accounts']['username']
    minimum, maximum = config['min_length'], config['max_length']
    presets = {item.strip() for item in config['presets'].split(',') if item.strip()}
    alphabet = ('0123456789' if 'NUMBER_ONLY' in presets else
                'abcdefghijklmnopqrstuvwxyz' if 'EN_CHARACTERS_ONLY' in presets else
                'abcdefghijklmnopqrstuvwxyz0123456789')
    for _ in range(10):
        tail = ''.join(secrets.choice(alphabet) for _ in range(max(1, minimum)))
        candidate = tail[:maximum]
        if not User.objects.filter(username__iexact=candidate).exists():
            return candidate
    raise DomainError(ErrorCode.CONFLICT)


def _create_user(provider, profile, publication_id):
    email = (profile.get('email') or '').strip().lower()
    if not email or len(email) > 254:
        raise DomainError(ErrorCode.VALIDATION_REQUIRED, 'email')
    if not settings.POLICY['accounts']['registration']['email_enabled']:
        raise DomainError(ErrorCode.FEATURE_UNAVAILABLE)
    registration = settings.POLICY['accounts']['registration']
    if registration['phone_required'] or registration['phone_verification_required']:
        raise DomainError(ErrorCode.FEATURE_UNAVAILABLE)
    if User.objects.filter(email__iexact=email).exists():
        raise DomainError(ErrorCode.CONFLICT, 'email', 'This email is already used by an account. Sign in to that account first.')
    if publication_id is None:
        raise DomainError(ErrorCode.VALIDATION_REQUIRED, 'legalPublicationId', 'Accept the current Terms and Privacy policy before creating an account.')
    display_name = (profile.get('display_name') or email.partition('@')[0]).strip()
    bounds = settings.POLICY['accounts']['display_name']
    display_name = display_name[:bounds['max_length']]
    if len(display_name) < bounds['min_length']:
        display_name = (email.partition('@')[0] or 'Member')[:bounds['max_length']]
    if len(display_name) < bounds['min_length']:
        display_name = ('Member' * bounds['min_length'])[:bounds['max_length']]
    user = User(
        username=_new_username(),
        display_name=display_name,
        email=email,
        email_verified=profile['email_verified'],
        role=User.Role.CUSTOMER,
    )
    user.set_unusable_password()
    try:
        with transaction.atomic():
            from apps.legal.models import RegistrationAcceptance
            from apps.legal.services import registration_publication

            publication, documents = registration_publication(publication_id)
            now = timezone.now()
            user.terms_accepted_at = now
            user.privacy_accepted_at = now
            user.full_clean()
            user.save()
            RegistrationAcceptance.objects.create(
                user=user,
                publication=publication,
                terms=documents['terms'],
                privacy=documents['privacy'],
                accepted_at=now,
            )
            SocialIdentity.objects.create(user=user, provider=provider.upper(), subject=profile['subject'])
            needs_verification = registration['email_verification_required'] and not user.email_verified
            if needs_verification:
                services.issue_email_token(user, 'VERIFY_EMAIL')
    except IntegrityError as error:
        raise DomainError(ErrorCode.CONFLICT) from error
    return user, needs_verification


def _finish_login(request, provider, profile, publication_id):
    subject = profile['subject']
    if not subject or len(subject) > 255:
        raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
    with transaction.atomic():
        identity = SocialIdentity.objects.select_related('user').filter(
            provider=provider.upper(), subject=subject).first()
        if identity:
            user = identity.user
            if not LocalAwareBackend().user_can_authenticate(user):
                raise DomainError(ErrorCode.AUTH_FORBIDDEN)
            if profile['email_verified'] and profile.get('email') and user.email and user.email.casefold() == profile['email'].strip().casefold() and not user.email_verified:
                user.email_verified = True
                user.save(update_fields=['email_verified', 'updated_at'])
            needs_verification = settings.POLICY['accounts']['registration']['email_verification_required'] and not user.email_verified
            if needs_verification:
                services.throttle(f'social-verify:{user.pk}')
                services.issue_email_token(user, 'VERIFY_EMAIL')
        else:
            user, needs_verification = _create_user(provider, profile, publication_id)
        if needs_verification:
            return 'email_verification_required'
        registration = settings.POLICY['accounts']['registration']
        if registration['phone_verification_required'] and not user.phone_verified:
            raise DomainError(ErrorCode.AUTH_FORBIDDEN)
        login(request, user, backend='apps.accounts.backends.LocalAwareBackend')
        request.session.set_expiry(timezone.now() + timedelta(seconds=settings.POLICY['auth']['session_seconds']))
    return 'success'


def _return_to_app(result, provider):
    return HttpResponseRedirect('/?' + urlencode({'social_auth': result, 'provider': provider}))


@require_GET
@never_cache
def callback(request, provider):
    """Consume one provider callback and create a session or safe frontend result."""
    try:
        config = _provider_config(provider)
    except DomainError:
        return _return_to_app('unavailable', provider)
    state = request.GET.get('state', '')
    pending = request.session.get(PENDING_SESSION_KEY, {})
    attempt = pending.pop(state, None)
    request.session[PENDING_SESSION_KEY] = pending
    if not attempt or attempt.get('provider') != provider or attempt.get('expires_at', 0) < int(timezone.now().timestamp()):
        return _return_to_app('invalid_state', provider)
    if request.GET.get('error'):
        return _return_to_app('cancelled', provider)
    try:
        services.throttle(f'social-callback:{provider}:{request.META.get("REMOTE_ADDR", "")}')
        profile = _profile(request, provider, config)
        result = _finish_login(request, provider, profile, attempt.get('publication_id'))
    except DomainError as error:
        result = {
            ErrorCode.CONFLICT: 'account_conflict',
            ErrorCode.FEATURE_UNAVAILABLE: 'unavailable',
            ErrorCode.VALIDATION_REQUIRED: 'signup_required',
            ErrorCode.AUTH_FORBIDDEN: 'verification_required',
            ErrorCode.RATE_LIMITED: 'rate_limited',
            ErrorCode.PROVIDER_UNAVAILABLE: 'provider_error',
        }.get(error.code, 'provider_error')
        if error.code == ErrorCode.CONFLICT and error.field == 'legalPublicationId':
            result = 'policy_changed'
        return _return_to_app(result, provider)
    except Exception:
        return _return_to_app('provider_error', provider)
    return _return_to_app(result, provider)
