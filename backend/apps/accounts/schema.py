# SPDX-License-Identifier: AGPL-3.0-only
"""Explicit identity contract; secret fields and privileges are never writable."""
import graphene
from graphene.types.generic import GenericScalar
from django.contrib.auth import logout
from apps.core.errors import DomainError
from . import services


class UserType(graphene.ObjectType):
    """Owner-visible account fields; password hashes are excluded."""

    id = graphene.ID(required=True)
    username = graphene.String(required=True)
    display_name = graphene.String(required=True)
    email = graphene.String()
    phone_number = graphene.String()
    email_verified = graphene.Boolean(required=True)
    phone_verified = graphene.Boolean(required=True)
    role = graphene.String(required=True)
    first_name = graphene.String()
    last_name = graphene.String()
    bio = graphene.String()
    locale = graphene.String()
    date_joined = graphene.DateTime()
    updated_at = graphene.DateTime()


class IssueType(graphene.ObjectType):
    """Stable issue code, severity, safe message and field-relative location."""

    code = graphene.String(required=True)
    severity = graphene.String(required=True)
    field = graphene.String()
    message = graphene.String(required=True)
    params = GenericScalar()


class Result(graphene.ObjectType):
    """Expected failures return issues; successful commands return ok=true."""

    ok = graphene.Boolean(required=True)
    user = graphene.Field(UserType)
    errors = graphene.List(graphene.NonNull(IssueType), required=True)
    warnings = graphene.List(graphene.NonNull(IssueType), required=True)


def execute(operation, **arguments):
    """Translate domain failures into payload issues; unexpected failures propagate."""
    try:
        value = operation(**arguments)
        return Result(ok=True, user=value if hasattr(value, 'username') else None, errors=[], warnings=[])
    except DomainError as error:
        return Result(ok=False, errors=[error.as_dict()], warnings=[])


class Register(graphene.Mutation):
    """Create an unverified CUSTOMER without signing in automatically."""

    class Arguments:
        username = graphene.String(required=True)
        display_name = graphene.String(required=True)
        password = graphene.String(required=True)
        accept_terms = graphene.Boolean(required=True)
        accept_privacy = graphene.Boolean(required=True)
        legal_publication_id = graphene.UUID(required=True)
        email = graphene.String()
        phone_number = graphene.String()

    Output = Result

    @staticmethod
    def mutate(root, info, **arguments):
        """Validate consent and fields before committing the account."""
        return execute(services.register, request=info.context, **arguments)


class Login(graphene.Mutation):
    """Start an HttpOnly Django session with a fixed server-side expiry."""

    class Arguments:
        identifier = graphene.String(required=True)
        password = graphene.String(required=True)
        remember_me = graphene.Boolean(default_value=False)

    Output = Result

    @staticmethod
    def mutate(root, info, **arguments):
        """Authenticate using email, phone or username."""
        return execute(services.sign_in, request=info.context, **arguments)


class Logout(graphene.Mutation):
    """Revoke this browser session; repeated calls are safe."""

    Output = Result

    @staticmethod
    def mutate(root, info):
        """Flush the session and expire its cookie."""
        logout(info.context)
        return Result(ok=True, errors=[], warnings=[])


class UpdateProfile(graphene.Mutation):
    """Patch optional descriptive fields; omitted fields are preserved."""

    class Arguments:
        display_name = graphene.String()
        first_name = graphene.String()
        last_name = graphene.String()
        bio = graphene.String()
        locale = graphene.String()

    Output = Result

    @staticmethod
    def mutate(root, info, **changes):
        """Apply only fields explicitly supplied by the caller."""
        return execute(services.update_profile, request=info.context, **changes)


class ChangePassword(graphene.Mutation):
    """Require the current password and apply all Django password validators."""

    class Arguments:
        current_password = graphene.String(required=True)
        new_password = graphene.String(required=True)
        expected_account_id = graphene.ID()

    Output = Result

    @staticmethod
    def mutate(root, info, **arguments):
        """Preserve the caller's session after changing the password."""
        return execute(services.change_password, request=info.context, **arguments)


class RequestEmailVerification(graphene.Mutation):
    """Send email proof to the authenticated account's registered address."""

    Output = Result

    @staticmethod
    def mutate(root, info):
        """Throttle owner requests and send proof without returning the token."""
        def send():
            user = services.require_user(info.context)
            services.throttle('verify:' + str(user.pk))
            services.issue_email_token(user, 'VERIFY_EMAIL')
        return execute(send)


class VerifyEmail(graphene.Mutation):
    """Confirm a single-use proof for the authenticated owner."""

    class Arguments:
        token = graphene.String(required=True)

    Output = Result

    @staticmethod
    def mutate(root, info, token):
        """Consume email verification proof atomically."""
        return execute(services.consume_token, request=info.context, token=token, purpose='VERIFY_EMAIL')


class RequestPasswordRecovery(graphene.Mutation):
    """Accept an email address without exposing account existence."""

    class Arguments:
        email = graphene.String(required=True)

    Output = Result

    @staticmethod
    def mutate(root, info, email):
        """Return generic acceptance for eligible and unknown addresses."""
        return execute(services.request_recovery, request=info.context, email=email)


class RequestSignInEmailVerification(graphene.Mutation):
    """Send a mailbox proof after checking credentials, without a login session."""

    class Arguments:
        identifier = graphene.String(required=True)
        password = graphene.String(required=True)

    Output = Result

    @staticmethod
    def mutate(root, info, **arguments):
        return execute(services.request_sign_in_email_verification, request=info.context, **arguments)


class ConfirmSignInEmailVerification(graphene.Mutation):
    """Verify email using current credentials and single-use mailbox proof."""

    class Arguments:
        identifier = graphene.String(required=True)
        password = graphene.String(required=True)
        token = graphene.String(required=True)

    Output = Result

    @staticmethod
    def mutate(root, info, **arguments):
        return execute(services.confirm_sign_in_email_verification, request=info.context, **arguments)


class ConfirmSocialEmailVerification(graphene.Mutation):
    """Confirm provider signup email ownership using its single-use mailbox proof."""

    class Arguments:
        token = graphene.String(required=True)

    Output = Result

    @staticmethod
    def mutate(root, info, token):
        return execute(services.consume_token, request=info.context, token=token,
                       purpose='VERIFY_EMAIL', allow_anonymous=True)


class ResetPassword(graphene.Mutation):
    """Set a validated password using an unexpired recovery proof."""

    class Arguments:
        token = graphene.String(required=True)
        new_password = graphene.String(required=True)

    Output = Result

    @staticmethod
    def mutate(root, info, **arguments):
        """Consume recovery proof and invalidate existing password sessions."""
        return execute(services.consume_token, request=info.context, purpose='RESET_PASSWORD', **arguments)


class AccountQuery(graphene.ObjectType):
    """Private identity queries resolved from the current session."""

    me = graphene.Field(UserType)
    login_methods = graphene.List(graphene.NonNull(graphene.String), required=True)

    @staticmethod
    def resolve_me(root, info):
        """Return the caller's account, or null for anonymous requests."""
        return info.context.user if info.context.user.is_authenticated else None

    @staticmethod
    def resolve_login_methods(root, info):
        """List local identifiers; provider-based methods are never fabricated."""
        user = services.require_user(info.context)
        methods = ['USERNAME_PASSWORD'] + (['EMAIL_PASSWORD'] if user.email else []) + (
            ['PHONE_PASSWORD'] if user.phone_number else [])
        return methods + sorted(identity.provider for identity in user.social_identities.all())


class AccountMutation(graphene.ObjectType):
    """Explicitly mounted identity commands."""

    register = Register.Field()
    login = Login.Field()
    logout = Logout.Field()
    update_profile = UpdateProfile.Field()
    change_password = ChangePassword.Field()
    request_email_verification = RequestEmailVerification.Field()
    request_sign_in_email_verification = RequestSignInEmailVerification.Field()
    confirm_sign_in_email_verification = ConfirmSignInEmailVerification.Field()
    confirm_social_email_verification = ConfirmSocialEmailVerification.Field()
    verify_email = VerifyEmail.Field()
    request_password_recovery = RequestPasswordRecovery.Field()
    reset_password = ResetPassword.Field()
