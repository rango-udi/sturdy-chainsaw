# SPDX-License-Identifier: AGPL-3.0-only
"""Transactional identity operations; public callers cannot assign privileges."""
import hashlib
import secrets
from datetime import timedelta

from django.conf import settings
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.hashers import make_password
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.utils import timezone

from apps.core.errors import DomainError, ErrorCode
from .models import ContactToken, RateBucket, User
from .backends import LocalAwareBackend


def require_user(request):
    """Return an active session user or raise AUTH_REQUIRED."""
    if not request.user.is_authenticated or not request.user.is_active:
        raise DomainError(ErrorCode.AUTH_REQUIRED)
    return request.user


def throttle(key):
    """Consume one fixed-window attempt; key is hashed before persistence."""
    digest = hashlib.sha256(key.encode()).hexdigest()
    now = timezone.now()
    with transaction.atomic():
        bucket, _ = RateBucket.objects.get_or_create(
            key=digest, defaults={'resets_at': now + timedelta(seconds=settings.AUTH_RATE_WINDOW)})
        bucket = RateBucket.objects.select_for_update().get(pk=bucket.pk)
        if bucket.resets_at <= now:
            bucket.count = 0
            bucket.resets_at = now + timedelta(seconds=settings.AUTH_RATE_WINDOW)
        if bucket.count >= settings.AUTH_RATE_LIMIT:
            raise DomainError(ErrorCode.RATE_LIMITED)
        bucket.count += 1
        bucket.save()


def validate_account(user, password=None):
    """Validate model and optional plaintext password; never save plaintext."""
    try:
        user.full_clean()
        if password is not None:
            validate_password(password, user)
    except ValidationError as error:
        fields = getattr(error, 'message_dict', {'password': error.messages})
        field = next(iter(fields))
        raise DomainError(ErrorCode.VALIDATION_INVALID, field, fields[field][0]) from error


def register(request, username, display_name, password, accept_terms, accept_privacy,
             email=None, phone_number=None, legal_publication_id=None):
    """Create a CUSTOMER after consent; email/phone are optional individually.

    Args:
        request: Django request used for the shared IP rate budget.
        username: Required unique handle constrained by server character presets.
        display_name: Required public name constrained by policy bounds.
        password: Required plaintext input; only its Django hash is persisted.
        accept_terms: Required explicit acceptance; must be True.
        accept_privacy: Required explicit acceptance; must be True.
        legal_publication_id: Required published collection read by the caller; no implicit default.
        email: Optional email, but email or phone_number must be present.
        phone_number: Optional E.164 contact; server policy may require it.

    Returns:
        The persisted unverified CUSTOMER without creating a login session.

    Raises:
        DomainError: Consent, policy, field, uniqueness or rate-budget failure.
    """
    throttle('register:' + request.META.get('REMOTE_ADDR', ''))
    if accept_terms is not True or accept_privacy is not True:
        raise DomainError(ErrorCode.VALIDATION_REQUIRED, 'acceptTerms' if accept_terms is not True else 'acceptPrivacy')
    policy = settings.POLICY['accounts']['registration']
    if email and not policy['email_enabled'] or phone_number and not policy['phone_enabled']:
        raise DomainError(ErrorCode.FEATURE_UNAVAILABLE)
    if policy['phone_required'] and not phone_number:
        raise DomainError(ErrorCode.VALIDATION_REQUIRED, 'phoneNumber')
    if (settings.FUZCAKE_ENABLED or policy['email_verification_required']) and not email:
        raise DomainError(ErrorCode.VALIDATION_REQUIRED, 'email', 'Enter the email address required for your platform account.')
    user = User(username=username, display_name=display_name, email=email,
                phone_number=phone_number)
    user.set_password(password)
    validate_account(user, password)
    try:
        with transaction.atomic():
            from apps.legal.services import registration_publication
            from apps.legal.models import RegistrationAcceptance
            publication, documents = registration_publication(legal_publication_id)
            now = timezone.now()
            user.terms_accepted_at = now;user.privacy_accepted_at = now
            user.save()
            RegistrationAcceptance.objects.create(user=user,publication=publication,terms=documents['terms'],privacy=documents['privacy'],accepted_at=now)
    except IntegrityError as error:
        raise DomainError(ErrorCode.CONFLICT) from error
    return user


def password_owner(request, identifier, password):
    """Check credentials without a session, sharing the sign-in attempt budget.

    Verification may authenticate credentials before email is verified, but never
    bypasses active/local/profile guards or returns credentials to the client.
    """
    if len(password) > settings.POLICY['accounts']['password']['max_length'] or len(identifier) > max(254, settings.POLICY['accounts']['username']['max_length']):
        raise DomainError(ErrorCode.AUTH_INVALID_CREDENTIALS)
    identifier = identifier.strip()
    throttle('login:' + identifier.lower())
    throttle('login-ip:' + request.META.get('REMOTE_ADDR', ''))
    lookup = Q(email__iexact=identifier) if '@' in identifier else (
        Q(phone_number=identifier) if identifier.startswith('+') else Q(username__iexact=identifier))
    user = User.objects.filter(lookup).first()
    if not user:
        make_password(password)
        raise DomainError(ErrorCode.AUTH_INVALID_CREDENTIALS)
    if not user.check_password(password) or not LocalAwareBackend().user_can_authenticate(user):
        raise DomainError(ErrorCode.AUTH_INVALID_CREDENTIALS)
    return user


def sign_in(request, identifier, password, remember_me=False):
    """Authenticate normalized email, E.164 phone or username; rotate session.

    Args:
        request: Django request whose session will be rotated on success.
        identifier: Required registered email, E.164 phone or username.
        password: Required plaintext credential, never logged or returned.
        remember_me: Optional flag, default False, selecting the longer fixed expiry.

    Returns:
        The active authenticated user; session cookie is set by Django middleware.

    Raises:
        DomainError: Rate, credential or verification-policy failure.
    """
    user = password_owner(request, identifier, password)
    policy = settings.POLICY['accounts']['registration']
    if policy['email_verification_required'] and not user.email_verified or (
        policy['phone_verification_required'] and not user.phone_verified):
        raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    login(request, user, backend='apps.accounts.backends.LocalAwareBackend')
    key = 'remembered_session_seconds' if remember_me else 'session_seconds'
    request.session.set_expiry(timezone.now() + timedelta(seconds=settings.POLICY['auth'][key]))
    return user


def change_password(request, current_password, new_password, expected_account_id=None):
    """Change the caller's password, preserve this session and invalidate others."""
    user = require_user(request)
    if expected_account_id is not None and str(user.pk) != str(expected_account_id):
        raise DomainError(ErrorCode.CONFLICT, 'expectedAccountId', 'Your signed-in account changed. Open the security page again before changing a password.', {'accountChanged': True})
    throttle('password:' + str(user.pk))
    with transaction.atomic():
        user = User.objects.select_for_update().get(pk=user.pk)
        if not LocalAwareBackend().user_can_authenticate(user):
            raise DomainError(ErrorCode.AUTH_REQUIRED)
        if not user.check_password(current_password):
            raise DomainError(ErrorCode.AUTH_INVALID_CREDENTIALS, 'currentPassword')
        validate_account(user, new_password)
        user.set_password(new_password)
        user.save(update_fields=['password', 'updated_at'])
        # A previously mailed reset code must not undo an intentional password
        # change made with the current password.
        ContactToken.objects.filter(user=user, purpose='RESET_PASSWORD', consumed_at=None).update(consumed_at=timezone.now())
    update_session_auth_hash(request, user)
    return user


def update_profile(request, **changes):
    """Patch allowlisted optional profile fields; contacts and roles are immutable here."""
    caller = require_user(request)
    with transaction.atomic():
        user = User.objects.select_for_update().get(pk=caller.pk)
        for field, value in changes.items():
            if field not in ('display_name', 'first_name', 'last_name', 'bio', 'locale'):
                raise DomainError(ErrorCode.PARAMETER_UNKNOWN, field)
            if value is None:
                raise DomainError(ErrorCode.VALIDATION_INVALID, field)
            if len(value) > settings.PROFILE_TEXT_MAX_LENGTH:
                raise DomainError(ErrorCode.VALIDATION_INVALID, field)
            setattr(user, field, value)
        validate_account(user)
        user.save()
    return user


def issue_email_token(user, purpose):
    """Send a single-use proof via SMTP; persist only its SHA-256 digest."""
    if purpose not in ('VERIFY_EMAIL', 'RESET_PASSWORD'):
        raise DomainError(ErrorCode.VALIDATION_INVALID, 'purpose')
    token = secrets.token_urlsafe(settings.AUTH_TOKEN_BYTES)
    with transaction.atomic():
        user = User.objects.select_for_update().get(pk=user.pk)
        if not LocalAwareBackend().user_can_authenticate(user):
            raise DomainError(ErrorCode.AUTH_FORBIDDEN)
        if not user.email:
            raise DomainError(ErrorCode.VALIDATION_REQUIRED, 'email', 'This account needs an email address before a confirmation code can be sent. Contact your marketplace for help.')
        if purpose == 'VERIFY_EMAIL' and user.email_verified:
            return
        ContactToken.objects.filter(user=user, purpose=purpose, consumed_at=None).update(consumed_at=timezone.now())
        ContactToken.objects.create(user=user, purpose=purpose, contact=user.email,
                                   digest=hashlib.sha256(token.encode()).hexdigest(),
                                   expires_at=timezone.now() + timedelta(seconds=settings.AUTH_TOKEN_SECONDS))
        try:
            name = settings.EXPERIENCE['PLATFORM_NAME']
            verification = purpose == 'VERIFY_EMAIL'
            action = 'Verify your email' if verification else 'Reset your password'
            destination = 'Verify email' if verification else 'Reset password'
            lifetime = (f'{settings.AUTH_TOKEN_SECONDS // 60} minutes' if settings.AUTH_TOKEN_SECONDS % 60 == 0
                        else f'{settings.AUTH_TOKEN_SECONDS} seconds')
            send_mail(f'{name}: {action.lower()}',
                      f'{action} for your {name} account.\n\n'
                      f'Confirmation code: {token}\n\n'
                      f'Return to your marketplace account page, choose {destination}, and paste this code. '
                      f'This code is valid for {lifetime} and can be used once. '
                      'Requesting a new code replaces any earlier code for this action.\n\n'
                      'Do not share this code. If you did not request it, you can ignore this email. '
                      'Your password has not been changed by this message.',
                      settings.DEFAULT_FROM_EMAIL, [user.email], fail_silently=False)
        except Exception as error:
            raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE) from error


def request_sign_in_email_verification(request, identifier, password):
    """Send to the registered address after credentials, without signing in."""
    user = password_owner(request, identifier, password)
    throttle('verify:' + str(user.pk))
    issue_email_token(user, 'VERIFY_EMAIL')
    return True


def confirm_sign_in_email_verification(request, identifier, password, token):
    """Require both current credentials and mailbox proof; never start a session."""
    user = password_owner(request, identifier, password)
    return consume_token(request, token, 'VERIFY_EMAIL', credential_owner=user)


def request_recovery(request, email):
    """Send recovery proof when eligible; always return a generic acceptance."""
    email = email.strip().lower()
    try:
        if len(email) > 254:
            raise ValidationError('Email is too long.')
        validate_email(email)
    except ValidationError:
        raise DomainError(ErrorCode.VALIDATION_INVALID, 'email', 'Enter a complete email address, such as name@yourmail.com.') from None
    throttle('recovery-ip:' + request.META.get('REMOTE_ADDR', ''))
    throttle('recovery:' + email)
    user = User.objects.filter(email__iexact=email, is_active=True).first()
    if user and LocalAwareBackend().user_can_authenticate(user):
        try:
            issue_email_token(user, 'RESET_PASSWORD')
        except DomainError:
            # Preserve account-existence privacy; infrastructure logs omit contact data.
            import logging
            logging.getLogger(__name__).warning('Recovery delivery unavailable')
    return True


def consume_token(request, token, purpose, new_password=None, *, credential_owner=None, allow_anonymous=False):
    """Consume an unexpired proof once; verification additionally requires its owner."""
    throttle('token-ip:' + request.META.get('REMOTE_ADDR', ''))
    if purpose not in ('VERIFY_EMAIL', 'RESET_PASSWORD') or not token or len(token) > max(256, settings.AUTH_TOKEN_BYTES * 2):
        raise DomainError(ErrorCode.TOKEN_INVALID, 'token')
    snapshot = ContactToken.objects.filter(digest=hashlib.sha256(token.encode()).hexdigest()).first()
    if not snapshot:
        raise DomainError(ErrorCode.TOKEN_INVALID, 'token')
    with transaction.atomic():
        user = User.objects.select_for_update().get(pk=snapshot.user_id)
        proof = ContactToken.objects.select_for_update().filter(
            digest=hashlib.sha256(token.encode()).hexdigest(), purpose=purpose,
            consumed_at=None, expires_at__gt=timezone.now()).first()
        if not proof:
            raise DomainError(ErrorCode.TOKEN_INVALID, 'token')
        if not LocalAwareBackend().user_can_authenticate(user) or proof.contact != user.email:
            raise DomainError(ErrorCode.TOKEN_INVALID, 'token')
        if purpose == 'VERIFY_EMAIL':
            if credential_owner is not None:
                if credential_owner.pk != user.pk or credential_owner.password != user.password:
                    raise DomainError(ErrorCode.TOKEN_INVALID, 'token')
            elif allow_anonymous:
                if not user.social_identities.exists():
                    raise DomainError(ErrorCode.TOKEN_INVALID, 'token')
            elif require_user(request).pk != user.pk:
                raise DomainError(ErrorCode.TOKEN_INVALID, 'token')
            user.email_verified = True
            user.save(update_fields=['email_verified', 'updated_at'])
        else:
            validate_account(user, new_password)
            user.set_password(new_password)
            user.save(update_fields=['password', 'updated_at'])
            ContactToken.objects.filter(user=user, purpose=purpose, consumed_at=None).update(consumed_at=timezone.now())
        proof.consumed_at = timezone.now()
        proof.save(update_fields=['consumed_at'])
    if purpose == 'RESET_PASSWORD':
        logout(request)
    return True


def address_owner(request, lock=False):
    """Recheck current identity/profile gates, using the owner-first writer lock."""
    actor = require_user(request)
    rows = User.objects.select_for_update() if lock else User.objects
    user = rows.filter(pk=actor.pk).first()
    if user is None or not LocalAwareBackend().user_can_authenticate(user) or user.password != actor.password:
        raise DomainError(ErrorCode.AUTH_REQUIRED)
    return user


def address_version(address, expected_updated_at):
    """Optional compatibility guard: omitted/null keeps legacy write semantics."""
    if expected_updated_at is None:
        return
    from datetime import datetime
    if not isinstance(expected_updated_at, datetime) or timezone.is_naive(expected_updated_at):
        raise DomainError(ErrorCode.VALIDATION_INVALID, 'expectedUpdatedAt')
    if address is None or address.updated_at != expected_updated_at:
        raise DomainError(ErrorCode.CONFLICT, 'expectedUpdatedAt', 'This address has changed. Reload it before continuing.')


def save_address(request, address_id=None, expected_updated_at=None, **changes):
    """Create or patch an owner address; optional fields default to empty strings."""
    from .models import Address
    with transaction.atomic():
        user = address_owner(request, lock=True)
        if address_id is None:
            address = Address(user=user)
        else:
            address = Address.objects.filter(pk=address_id, user=user).first()
            if not address:
                raise DomainError(ErrorCode.NOT_FOUND, 'id')
        address_version(address if address.pk else None, expected_updated_at)
        if address_id is None and not Address.objects.filter(user=user).exists():
            changes['is_default'] = True
        if changes.get('is_default'):
            Address.objects.filter(user=user, is_default=True).exclude(pk=address.pk).update(is_default=False, updated_at=timezone.now())
        allowed = ('label', 'recipient', 'phone_number', 'company', 'street_line1', 'street_line2',
                   'city', 'district', 'region', 'postal_code', 'country', 'delivery_note', 'is_default')
        for field, value in changes.items():
            if field not in allowed:
                raise DomainError(ErrorCode.PARAMETER_UNKNOWN, field)
            if value is None:
                raise DomainError(ErrorCode.VALIDATION_INVALID, field)
            setattr(address, field, value)
        try:
            address.full_clean()
        except ValidationError as error:
            field = next(iter(error.message_dict))
            raise DomainError(ErrorCode.VALIDATION_INVALID, field, error.message_dict[field][0]) from error
        address.save()
    return True


def delete_address(request, address_id, expected_updated_at=None):
    """Delete an owned address; deleting a default does not choose another implicitly."""
    from .models import Address
    with transaction.atomic():
        user = address_owner(request, lock=True)
        address = Address.objects.filter(pk=address_id, user=user).first()
        if not address:
            raise DomainError(ErrorCode.NOT_FOUND, 'id')
        address_version(address, expected_updated_at)
        address.delete()
    return True
