# SPDX-License-Identifier: AGPL-3.0-only
import re
import uuid
from django.contrib.auth.models import AbstractUser, UserManager
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models.functions import Lower
from django.conf import settings
from django.utils.crypto import salted_hmac
from .presets import valid_username, username_guidance

class AccountManager(UserManager):
    """Create validated accounts using Django password hashing."""
    def _create_user(self, username, email, password, **extra_fields):
        email = email.strip().lower() if email else None
        user = self.model(username=username, email=email, **extra_fields)
        user.set_password(password)
        user.full_clean()
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault("role", "ADMIN")
        if extra_fields["role"] != "ADMIN":
            raise ValueError("Superuser must have ADMIN role")
        return super().create_superuser(username, email, password, **extra_fields)

class User(AbstractUser):
    """Platform identity; contact verification is independent of registration."""
    class Role(models.TextChoices):
        CUSTOMER = "CUSTOMER", "Customer"
        SELLER = "SELLER", "Seller"
        ADMIN = "ADMIN", "Admin"

    # Internal primary login field remains username for Django management commands.
    # Public email/phone login is handled by the identity service.
    username = models.CharField(max_length=30, unique=True)
    email = models.EmailField(null=True, blank=True)
    display_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=16, unique=True, null=True, blank=True)
    email_verified = models.BooleanField(default=False)
    phone_verified = models.BooleanField(default=False)
    role = models.CharField(max_length=10, choices=Role.choices, default=Role.CUSTOMER)
    session_version = models.PositiveIntegerField(default=0, editable=False)
    is_local_admin = models.BooleanField(default=False, editable=False)
    saleor_user_id = models.CharField(max_length=255, unique=True, null=True, blank=True)
    terms_accepted_at = models.DateTimeField(null=True, blank=True)
    privacy_accepted_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    bio = models.TextField(blank=True)
    locale = models.CharField(max_length=20, blank=True)
    REQUIRED_FIELDS = ["email", "display_name"]
    objects = AccountManager()

    def _get_session_auth_hash(self, secret=None):
        """Revoke old sessions after a status change, including after reactivation.

        Version zero retains Django's existing hash for pre-upgrade sessions.
        Django's secret-key fallback mechanism calls this same method.
        """
        original = super()._get_session_auth_hash(secret=secret)
        if self.session_version == 0:
            return original
        return salted_hmac('cxtra.account.status', f'{original}:{self.session_version}',
                           secret=secret, algorithm='sha256').hexdigest()

    class Meta:
        permissions = [
            ('view_platform_accounts', 'View platform account summaries and status history'),
            ('view_account_contacts', 'View private account contact information'),
            ('manage_account_status', 'Suspend and reactivate non-administrative accounts'),
            ('view_identity_submissions', 'View private manual identity submissions'),
            ('review_identity_submissions', 'Review manual identity submissions'),
        ]
        constraints = [
            models.UniqueConstraint(Lower("username"), name="account_username_ci_unique"),
            models.UniqueConstraint(Lower("email"), name="account_email_ci_unique", condition=models.Q(email__isnull=False)),
            models.CheckConstraint(condition=models.Q(email__isnull=False) | models.Q(phone_number__isnull=False), name="account_has_contact"),
            models.CheckConstraint(condition=~models.Q(email="") & ~models.Q(phone_number=""), name="account_contacts_not_empty"),
        ]

    def clean(self):
        super().clean()
        self.email = self.email.strip().lower() if self.email else None
        self.phone_number = self.phone_number.strip() if self.phone_number else None
        errors = {}
        if not self.email and not self.phone_number:
            errors["email"] = "An email address or phone number is required."
        for field in ("username", "display_name"):
            value = getattr(self, field)
            limits = settings.POLICY["accounts"][field]
            if not limits["min_length"] <= len(value) <= limits["max_length"]:
                errors[field] = f"Use between {limits['min_length']} and {limits['max_length']} characters for your {'username' if field == 'username' else 'display name'}."
        if not valid_username(self.username, settings.POLICY["accounts"]["username"]["presets"]):
            errors["username"] = username_guidance(settings.POLICY["accounts"]["username"]["presets"])
        if self.phone_number and not re.fullmatch(r"\+[1-9][0-9]{7,14}", self.phone_number):
            errors["phone_number"] = "Use an international phone number starting with + and a country code, such as +84901234567."
        if errors:
            raise ValidationError(errors)


class SocialIdentity(models.Model):
    """Provider-scoped stable identity; email is never an identity key."""
    class Provider(models.TextChoices):
        GOOGLE = "GOOGLE", "Google"
        FACEBOOK = "FACEBOOK", "Facebook"

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="social_identities")
    provider = models.CharField(max_length=16, choices=Provider.choices)
    subject = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=("provider", "subject"), name="social_identity_provider_subject_unique")]
        indexes = [models.Index(fields=("user", "provider"), name="social_identity_user_provider")]


class ContactToken(models.Model):
    """Single-use hashed proof, bound to a user, purpose and email snapshot."""

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    digest = models.CharField(max_length=64, unique=True)
    purpose = models.CharField(max_length=20)
    contact = models.EmailField()
    expires_at = models.DateTimeField(db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    consumed_at = models.DateTimeField(null=True, blank=True)


class RateBucket(models.Model):
    """Database-backed fixed-window budget shared across API processes."""

    key = models.CharField(max_length=64, primary_key=True)
    count = models.PositiveIntegerField(default=0)
    resets_at = models.DateTimeField(db_index=True)


class Address(models.Model):
    """Private address-book entry; checkout addresses remain owned by Saleor."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='addresses')
    label = models.CharField(max_length=80, blank=True)
    recipient = models.CharField(max_length=150)
    phone_number = models.CharField(max_length=16, blank=True)
    company = models.CharField(max_length=150, blank=True)
    street_line1 = models.CharField(max_length=255)
    street_line2 = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=120)
    district = models.CharField(max_length=120, blank=True)
    region = models.CharField(max_length=120, blank=True)
    postal_code = models.CharField(max_length=30, blank=True)
    country = models.CharField(max_length=2)
    delivery_note = models.CharField(max_length=500, blank=True)
    is_default = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['user'], condition=models.Q(is_default=True),
                                               name='address_one_default_per_user')]

    def clean(self):
        """Validate ISO-style country syntax and optional E.164 contact."""
        super().clean()
        self.country = self.country.upper()
        if not re.fullmatch('[A-Z]{2}', self.country):
            raise ValidationError({'country': 'Use a two-letter country code.'})
        if self.phone_number and not re.fullmatch(r'\+[1-9][0-9]{7,14}', self.phone_number):
            raise ValidationError({'phone_number': 'Use E.164 format.'})


class AccountStatusEvent(models.Model):
    """Minimal administrative history; no free text, contacts or request payload."""

    actor = models.ForeignKey(User, on_delete=models.PROTECT, related_name='account_status_actions')
    target = models.ForeignKey(User, on_delete=models.PROTECT, related_name='status_events')
    previous_active = models.BooleanField()
    active = models.BooleanField()
    revision = models.PositiveIntegerField()
    reason = models.CharField(max_length=30)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-id']
        indexes = [models.Index(fields=['target', '-id'], name='account_status_target_page')]


class DemoPhoneChallenge(models.Model):
    """Owner-only simulated SMS challenge; no plaintext OTP or real phone-verification privilege."""
    reference = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.PROTECT, related_name='demo_phone_challenges')
    client_reference = models.UUIDField()
    phone_snapshot = models.CharField(max_length=16)
    security_stamp = models.CharField(max_length=64)
    key_tag = models.CharField(max_length=64)
    code_digest = models.CharField(max_length=64)
    digits = models.PositiveSmallIntegerField()
    max_attempts = models.PositiveSmallIntegerField()
    attempts = models.PositiveSmallIntegerField(default=0)
    status = models.CharField(max_length=16, default='PENDING')
    expires_at = models.DateTimeField()
    verified_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['user','client_reference'],name='demo_phone_owner_reference'),
            models.UniqueConstraint(fields=['user'],condition=models.Q(status='PENDING'),name='demo_phone_one_pending'),
            models.CheckConstraint(condition=models.Q(status__in=['PENDING','VERIFIED','LOCKED','SUPERSEDED','EXPIRED','INVALIDATED']),name='demo_phone_valid_status'),
            models.CheckConstraint(condition=models.Q(attempts__lte=models.F('max_attempts')),name='demo_phone_attempt_bound')]
        indexes = [models.Index(fields=['created_at'],name='demo_phone_retention')]


class DemoPhoneProof(models.Model):
    """Short-lived simulation result; never consulted by real authentication or recovery policy."""
    user = models.OneToOneField(User, on_delete=models.PROTECT, related_name='demo_phone_proof')
    challenge = models.OneToOneField(DemoPhoneChallenge, on_delete=models.PROTECT, related_name='proof')
    phone_snapshot = models.CharField(max_length=16)
    verified_at = models.DateTimeField()
    expires_at = models.DateTimeField()


class IdentitySubmission(models.Model):
    """Private manual review; never grants authentication or seller privileges."""
    reference = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    owner = models.ForeignKey(User, on_delete=models.PROTECT, related_name='identity_submissions')
    client_reference = models.UUIDField()
    request_digest = models.CharField(max_length=64)
    legal_name = models.CharField(max_length=150)
    country = models.CharField(max_length=2)
    evidence_reference = models.UUIDField()
    status = models.CharField(max_length=20, default='PENDING')
    revision = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(db_index=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['owner', 'client_reference'], name='identity_owner_nonce'),
            models.UniqueConstraint(fields=['owner'], condition=models.Q(status__in=['PENDING', 'NEEDS_INFO']), name='identity_one_open'),
            models.CheckConstraint(condition=models.Q(status__in=['PENDING', 'NEEDS_INFO', 'APPROVED', 'REJECTED', 'WITHDRAWN', 'EXPIRED']), name='identity_valid_status'),
        ]


class IdentitySubmissionEvent(models.Model):
    """Immutable submission versions and decisions; deleted with retention cleanup."""
    submission = models.ForeignKey(IdentitySubmission, on_delete=models.CASCADE, related_name='events')
    actor = models.ForeignKey(User, on_delete=models.PROTECT, related_name='identity_actions')
    client_reference = models.UUIDField()
    request_digest = models.CharField(max_length=64)
    revision = models.PositiveIntegerField()
    action = models.CharField(max_length=20)
    status = models.CharField(max_length=20)
    legal_name = models.CharField(max_length=150)
    country = models.CharField(max_length=2)
    evidence_reference = models.UUIDField()
    message = models.CharField(max_length=1000, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['submission', 'client_reference'], name='identity_event_nonce'),
            models.UniqueConstraint(fields=['submission', 'revision'], name='identity_event_revision'),
        ]


class IdentityEvidenceImage(models.Model):
    """Private immutable photo attached to an exact identity-reference/version."""
    submission = models.ForeignKey(IdentitySubmission, on_delete=models.CASCADE, related_name='evidence_images')
    evidence_reference = models.UUIDField()
    client_reference = models.UUIDField()
    kind = models.CharField(max_length=5)
    digest = models.CharField(max_length=64)
    size = models.PositiveIntegerField()
    created_revision = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['submission','client_reference'], name='identity_image_nonce'),
            models.UniqueConstraint(fields=['submission','evidence_reference','kind'], name='identity_image_reference_kind'),
            models.CheckConstraint(condition=models.Q(kind__in=['FRONT','BACK']), name='identity_image_kind'),
        ]


class IdentityEvidenceContent(models.Model):
    """Normalized JPEG bytes, excluded from ordinary identity listings and metadata."""
    image = models.OneToOneField(IdentityEvidenceImage, on_delete=models.CASCADE, primary_key=True, related_name='blob')
    content = models.BinaryField(editable=False)
