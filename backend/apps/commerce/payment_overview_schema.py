# SPDX-License-Identifier: AGPL-3.0-only
"""Owner-only payment observations, with explicit source availability and no combined balance."""
import graphene
from apps.accounts.schema import IssueType
from apps.catalog.schema import Money
from apps.core.errors import DomainError
from . import payment_overview as service
from .wallet_payment_schema import WalletOrderPaymentView


class PaymentSource(graphene.ObjectType):
    source=graphene.String(required=True)
    is_demo=graphene.Boolean(required=True)
    availability=graphene.String(required=True)


class NativePaymentSource(PaymentSource):
    is_paid=graphene.Boolean()
    charge_status=graphene.String()
    order_status=graphene.String()
    total=graphene.Field(Money)
    total_charged=graphene.Field(Money)
    observed_at=graphene.DateTime()
    native_updated_at=graphene.DateTime()


class CashPaymentSource(PaymentSource):
    id=graphene.ID()
    status=graphene.String()
    revision=graphene.Int()
    amount=graphene.Field(Money)
    collected_at=graphene.DateTime()
    updated_at=graphene.DateTime()
    voided_at=graphene.DateTime()
    posting_state=graphene.String()
    posting_confirmed_at=graphene.DateTime()
    posting_matches_observation=graphene.Boolean()


class SandboxPaymentSource(PaymentSource):
    attempt_count=graphene.Int()
    pending_count=graphene.Int()
    expired_pending_count=graphene.Int()
    succeeded_count=graphene.Int()
    failed_count=graphene.Int()
    review_required_count=graphene.Int()
    latest_id=graphene.ID()
    latest_status=graphene.String()
    latest_expired=graphene.Boolean()
    latest_amount=graphene.Field(Money)
    observed_at=graphene.DateTime()


class OwnerPaymentOverview(graphene.ObjectType):
    wallet_allocations=graphene.List(graphene.NonNull(WalletOrderPaymentView))
    wallet_credit=graphene.Field(WalletOrderPaymentView)
    order_id=graphene.ID(required=True)
    placement_state=graphene.String(required=True)
    original_total=graphene.Field(Money,required=True)
    source=graphene.String(required=True)
    as_of=graphene.DateTime(required=True)
    native=graphene.Field(NativePaymentSource,required=True)
    cod_cash=graphene.Field(CashPaymentSource,required=True)
    vnpay_sandbox=graphene.Field(SandboxPaymentSource,required=True)
    requires_review=graphene.Boolean(required=True)
    review_reasons=graphene.List(graphene.NonNull(graphene.String),required=True)
    attention_reasons=graphene.List(graphene.NonNull(graphene.String),required=True)
    refresh_recommended=graphene.Boolean(required=True)


class PaymentOverviewQuery(graphene.ObjectType):
    my_order_payment_overview=graphene.Field(OwnerPaymentOverview,order_id=graphene.ID(required=True),required=True)
    @staticmethod
    def resolve_my_order_payment_overview(root,info,**values):return service.get(info.context,**values)


class PaymentOverviewResult(graphene.ObjectType):
    ok=graphene.Boolean(required=True)
    overview=graphene.Field(OwnerPaymentOverview)
    errors=graphene.List(graphene.NonNull(IssueType),required=True)


class RefreshPaymentOverview(graphene.Mutation):
    class Arguments:
        order_id=graphene.ID(required=True)
    Output=PaymentOverviewResult
    @staticmethod
    def mutate(root,info,**values):
        try:return PaymentOverviewResult(ok=True,overview=service.refresh(info.context,**values),errors=[])
        except DomainError as error:return PaymentOverviewResult(ok=False,overview=None,errors=[error.as_dict()])


class PaymentOverviewMutation(graphene.ObjectType):
    refresh_my_order_payment_overview=RefreshPaymentOverview.Field()
