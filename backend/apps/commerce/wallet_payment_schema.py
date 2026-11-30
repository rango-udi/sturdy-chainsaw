# SPDX-License-Identifier: AGPL-3.0-only
"""Owner/seller/operator views of order-bound test-credit payments."""
import graphene
from graphene.types.generic import GenericScalar
from apps.accounts.schema import IssueType
from apps.catalog.schema import Money
from apps.core.errors import DomainError
from . import orders, wallet_payments as service
from .order_schema import PlaceOrderResult, result as placement_result


class WalletPaymentTimeline(graphene.ObjectType):
    revision=graphene.Int(required=True)
    status=graphene.String(required=True)
    kind=graphene.String(required=True)
    display_name=graphene.String(required=True)
    created_at=graphene.DateTime(required=True)


class WalletOrderPaymentView(graphene.ObjectType):
    platform_fee_collected=graphene.Boolean(required=True)
    platform_fee=graphene.Field(Money,required=True)
    seller_amount=graphene.Field(Money,required=True)
    id=graphene.ID(required=True)
    order_id=graphene.ID(required=True)
    store_name=graphene.String(required=True)
    amount=graphene.Field(Money,required=True)
    status=graphene.String(required=True)
    revision=graphene.Int(required=True)
    release_days=graphene.Int(required=True)
    release_at=graphene.DateTime()
    has_open_case=graphene.Boolean(required=True)
    release_review_required=graphene.Boolean(required=True)
    terms=GenericScalar(required=True)
    source=graphene.String(required=True)
    test_credit=graphene.Boolean(required=True)
    native_payment_created=graphene.Boolean(required=True)
    created_at=graphene.DateTime(required=True)
    updated_at=graphene.DateTime(required=True)
    completed_at=graphene.DateTime()
    events=graphene.List(graphene.NonNull(WalletPaymentTimeline),required=True)


class WalletPaymentPage(graphene.ObjectType):
    items=graphene.List(graphene.NonNull(WalletOrderPaymentView),required=True)
    total_count=graphene.Int(required=True)
    has_next_page=graphene.Boolean(required=True)
    end_id=graphene.ID()


def page_arguments():return dict(first=graphene.Int(),before_id=graphene.ID(),status=graphene.String(),release_review_required=graphene.Boolean())


class WalletPaymentQuery(graphene.ObjectType):
    my_wallet_payments=graphene.Field(WalletPaymentPage,required=True,**page_arguments())
    my_seller_wallet_payments=graphene.Field(WalletPaymentPage,required=True,**page_arguments())
    admin_wallet_payments=graphene.Field(WalletPaymentPage,required=True,**page_arguments())
    my_wallet_payment=graphene.Field(WalletOrderPaymentView,id=graphene.ID(required=True),required=True)
    admin_wallet_payment=graphene.Field(WalletOrderPaymentView,id=graphene.ID(required=True),required=True)
    my_wallet_order_payment=graphene.Field(WalletOrderPaymentView,order_id=graphene.ID(required=True))

    @staticmethod
    def resolve_my_wallet_payments(root,info,**values):return service.listing(info.context,**values)
    @staticmethod
    def resolve_my_seller_wallet_payments(root,info,**values):return service.listing(info.context,side='seller',**values)
    @staticmethod
    def resolve_admin_wallet_payments(root,info,**values):return service.listing(info.context,side='admin',**values)
    @staticmethod
    def resolve_my_wallet_payment(root,info,**values):return service.detail(info.context,**values)
    @staticmethod
    def resolve_admin_wallet_payment(root,info,**values):return service.detail(info.context,side='admin',**values)
    @staticmethod
    def resolve_my_wallet_order_payment(root,info,order_id):
        user=service.actor(info.context)
        row=orders.owned(info.context,id=order_id)
        payments=list(service.scoped(user,'buyer').filter(placement=row).order_by('pk')[:2])
        return service.project(payments[0]) if len(payments)==1 else None


class PlaceMyWalletOrder(graphene.Mutation):
    class Arguments:
        multi_shop_digest=graphene.String()
        multi_shop_accepted=graphene.Boolean()
        auction_offer_id=graphene.UUID()
        client_reference=graphene.UUID(required=True)
        expected_updated_at=graphene.DateTime(required=True)
        expected_total=graphene.Decimal(required=True)
        currency=graphene.String(required=True)
        terms_version=graphene.String(required=True)
        accepted_terms=graphene.Boolean(required=True)
        wallet_scope=graphene.String(required=True)
        wallet_terms_digest=graphene.String(required=True)
    Output=PlaceOrderResult
    @staticmethod
    def mutate(root,info,**values):return placement_result(orders.place,info.context,payment_method=service.METHOD,**values)


class WalletPaymentResult(graphene.ObjectType):
    ok=graphene.Boolean(required=True)
    recorded=graphene.Boolean(required=True)
    payment=graphene.Field(WalletOrderPaymentView)
    errors=graphene.List(graphene.NonNull(IssueType),required=True)


def execute(request,**values):
    try:
        row,recorded=service.execute(request,**values)
        return WalletPaymentResult(ok=True,recorded=recorded,payment=row,errors=[])
    except DomainError as error:return WalletPaymentResult(ok=False,recorded=False,payment=None,errors=[error.as_dict()])


class CompleteMyWalletOrder(graphene.Mutation):
    class Arguments:
        id=graphene.ID(required=True)
        expected_revision=graphene.Int(required=True)
        client_reference=graphene.UUID(required=True)
        received=graphene.Boolean(required=True)
    Output=WalletPaymentResult
    @staticmethod
    def mutate(root,info,received,**values):return execute(info.context,action='COMPLETE',acknowledged=received,**values)


class RefundMyCanceledWalletOrder(graphene.Mutation):
    class Arguments:
        id=graphene.ID(required=True)
        expected_revision=graphene.Int(required=True)
        client_reference=graphene.UUID(required=True)
        confirmed=graphene.Boolean(required=True)
    Output=WalletPaymentResult
    @staticmethod
    def mutate(root,info,confirmed,**values):return execute(info.context,action='REFUND',acknowledged=confirmed,**values)


class SettleAdminWalletOrder(graphene.Mutation):
    class Arguments:
        id=graphene.ID(required=True)
        expected_revision=graphene.Int(required=True)
        client_reference=graphene.UUID(required=True)
        action=graphene.String(required=True)
        operations_confirmed=graphene.Boolean(required=True)
    Output=WalletPaymentResult
    @staticmethod
    def mutate(root,info,operations_confirmed,action,**values):
        if action not in ('RELEASE','REFUND'):
            from apps.core.errors import ErrorCode
            return WalletPaymentResult(ok=False,recorded=False,errors=[DomainError(ErrorCode.VALIDATION_INVALID,'action').as_dict()])
        return execute(info.context,side='admin',action=action,acknowledged=operations_confirmed,**values)


class WalletPaymentMutation(graphene.ObjectType):
    place_my_wallet_order=PlaceMyWalletOrder.Field()
    complete_my_wallet_order=CompleteMyWalletOrder.Field()
    refund_my_canceled_wallet_order=RefundMyCanceledWalletOrder.Field()
    settle_admin_wallet_order=SettleAdminWalletOrder.Field()
