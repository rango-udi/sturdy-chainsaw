# SPDX-License-Identifier: AGPL-3.0-only
import copy
import json
from unittest.mock import patch

from django.conf import settings
from django.http import HttpResponseRedirect
from django.test import Client, TestCase, override_settings

from apps.accounts.models import SocialIdentity, User
from apps.legal.models import RegistrationAcceptance


class SocialAuthTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        from apps.legal.test_support import prepare_policies
        scope = 'FUZCAKE' if settings.FUZCAKE_ENABLED else 'DEPLOYMENT'
        cls.publication, _ = prepare_policies(scope)

    def setUp(self):
        policy = copy.deepcopy(settings.POLICY)
        policy['features']['google_login'] = True
        policy['features']['facebook_login'] = True
        policy['accounts']['registration']['email_verification_required'] = False
        self.settings_context = override_settings(
            POLICY=policy,
            GOOGLE_OAUTH_CLIENT_ID='google-client',
            GOOGLE_OAUTH_CLIENT_SECRET='google-secret',
            GOOGLE_OAUTH_REDIRECT_URI='https://market.example/auth/social/google/callback/',
            FACEBOOK_OAUTH_CLIENT_ID='facebook-client',
            FACEBOOK_OAUTH_CLIENT_SECRET='facebook-secret',
            FACEBOOK_OAUTH_REDIRECT_URI='https://market.example/auth/social/facebook/callback/',
            EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend',
            AUTH_RATE_LIMIT=100,
        )
        self.settings_context.enable()
        self.addCleanup(self.settings_context.disable)
        self.browser = Client()

    def callback(self, provider, profile, publication_id=None, state='oauth-state'):
        from apps.accounts.social_auth import _provider_config
        _provider_config(provider)
        session = self.browser.session
        pending = session.get('social_oauth_pending', {})
        pending[state] = {
            'provider': provider,
            'publication_id': publication_id,
            'expires_at': 4102444800,
        }
        session['social_oauth_pending'] = pending
        session.save()
        with patch('apps.accounts.social_auth._profile', return_value=profile):
            return self.browser.get(f'/auth/social/{provider}/callback/?state={state}')

    def consent(self):
        return {
            'acceptTerms': True,
            'acceptPrivacy': True,
            'legalPublicationId': self.publication['id'],
        }

    def google_profile(self, **changes):
        return {
            'subject': 'google-subject-1',
            'email': 'new.member@example.com',
            'email_verified': True,
            'display_name': 'New Member',
            **changes,
        }

    def test_start_requires_current_consent_only_when_submitted_and_stores_oauth_state(self):
        class FakeOAuth:
            def authorize_redirect(self, request, redirect_uri):
                return HttpResponseRedirect('https://accounts.google.test/authorize?state=known-state')

        with patch('apps.accounts.social_auth._oauth_client', return_value=FakeOAuth()):
            response = self.browser.post(
                '/auth/social/google/start/',
                data=json.dumps(self.consent()),
                content_type='application/json',
            )
        self.assertEqual(response.status_code, 200, response.content)
        self.assertIn('known-state', response.json()['authorizationUrl'])
        self.assertEqual(
            self.browser.session['social_oauth_pending']['known-state']['publication_id'],
            self.publication['id'],
        )

    def test_public_config_reports_only_ready_social_providers(self):
        result = self.browser.post('/graphql/', {
            'query': '{publicConfig{socialLogin{google facebook}}}',
        }, content_type='application/json').json()
        self.assertEqual(result['data']['publicConfig']['socialLogin'], {
            'google': True,
            'facebook': True,
        })

    def test_first_social_login_creates_customer_and_session_when_consent_is_present(self):
        response = self.callback('google', self.google_profile(), self.publication['id'])
        self.assertEqual(response.status_code, 302)
        self.assertIn('social_auth=success', response['Location'])
        user = User.objects.get(email='new.member@example.com')
        self.assertEqual(user.role, User.Role.CUSTOMER)
        self.assertTrue(user.email_verified)
        self.assertFalse(user.has_usable_password())
        self.assertTrue(RegistrationAcceptance.objects.filter(user=user).exists())
        self.assertTrue(SocialIdentity.objects.filter(user=user, provider='GOOGLE', subject='google-subject-1').exists())
        self.assertEqual(str(self.browser.session['_auth_user_id']), str(user.pk))

    def test_first_social_login_without_consent_does_not_create_account(self):
        response = self.callback('google', self.google_profile())
        self.assertIn('social_auth=signup_required', response['Location'])
        self.assertFalse(User.objects.filter(email='new.member@example.com').exists())

    def test_email_collision_is_not_automatically_linked(self):
        existing = User.objects.create_user(
            username='existing', email='new.member@example.com', password='Existing-Password#2026',
            display_name='Existing Member',
        )
        response = self.callback('google', self.google_profile(), self.publication['id'])
        self.assertIn('social_auth=account_conflict', response['Location'])
        self.assertFalse(SocialIdentity.objects.filter(user=existing).exists())
        self.assertEqual(User.objects.filter(email='new.member@example.com').count(), 1)

    def test_facebook_email_requires_internal_proof_when_policy_requires_it(self):
        settings.POLICY['accounts']['registration']['email_verification_required'] = True
        response = self.callback(
            'facebook',
            self.google_profile(subject='facebook-subject-1', email_verified=False),
            self.publication['id'],
        )
        self.assertIn('social_auth=email_verification_required', response['Location'])
        user = User.objects.get(email='new.member@example.com')
        self.assertFalse(user.email_verified)
        self.assertNotIn('_auth_user_id', self.browser.session)
        from django.core import mail
        token = mail.outbox[-1].body.split('Confirmation code: ')[1].splitlines()[0]
        result = self.browser.post('/graphql/', {
            'query': 'mutation($t:String!){confirmSocialEmailVerification(token:$t){ok errors{code}}}',
            'variables': {'t': token},
        }, content_type='application/json').json()
        self.assertTrue(result['data']['confirmSocialEmailVerification']['ok'], result)
        self.assertTrue(User.objects.get(pk=user.pk).email_verified)
        response = self.callback(
            'facebook',
            self.google_profile(subject='facebook-subject-1', email_verified=False),
            state='facebook-retry',
        )
        self.assertIn('social_auth=success', response['Location'])
        self.assertEqual(str(self.browser.session['_auth_user_id']), str(user.pk))

    def test_anonymous_social_confirmation_cannot_verify_password_only_account(self):
        user = User.objects.create_user(
            username='password_user', email='new.member@example.com', password='Password-Only#2026',
            display_name='Password User',
        )
        from apps.accounts import services
        services.issue_email_token(user, 'VERIFY_EMAIL')
        from django.core import mail
        token = mail.outbox[-1].body.split('Confirmation code: ')[1].splitlines()[0]
        result = self.browser.post('/graphql/', {
            'query': 'mutation($t:String!){confirmSocialEmailVerification(token:$t){ok errors{code}}}',
            'variables': {'t': token},
        }, content_type='application/json').json()
        self.assertFalse(result['data']['confirmSocialEmailVerification']['ok'])
        self.assertFalse(User.objects.get(pk=user.pk).email_verified)

    def test_callback_rejects_missing_or_expired_state(self):
        response = self.browser.get('/auth/social/google/callback/?state=unknown')
        self.assertIn('social_auth=invalid_state', response['Location'])
        self.assertFalse(User.objects.filter(email='new.member@example.com').exists())