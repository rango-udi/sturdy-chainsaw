# SPDX-License-Identifier: AGPL-3.0-only
"""Typed, owner-bound shop quotes, independent progress and receipt assertions."""
import graphene
from django.conf import settings

from apps.accounts.schema import IssueType
from apps.catalog.schema import Money
from apps.core.errors import DomainError
from . import multi_shop as service,shop_receipts,order_governance
from .wallet_payment_schema import WalletOrderPaymentView
from .governance_schema import HeldOrderFunds


class MultiShopPolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    max_shops=graphene.Int(required=True)
    quote_minutes=graphene.Int(required=True)
    terms_version=graphene.String(required=True)
    instructions=graphene.String(required=True)
    currencies=graphene.List(graphene.NonNull(graphene.String),required=True)
    allocation_method=graphene.String(required=True)


class ShopQuotePart(graphene.ObjectType):
    store_id=graphene.ID(required=True)
    store_name=graphene.String(required=True)
    quantity=graphene.Int(required=True)
    amount=graphene.Field(Money,required=True)
    merchandise=graphene.Field(Money,required=True)
    original_gross=graphene.Field(Money,required=True)
    adjustment=graphene.Field(Money,required=True)
    native_shipping=graphene.Field(Money,required=True)
    delivery_name=graphene.String(required=True)
    fee_payer=graphene.String(required=True)


class MultiShopQuote(graphene.ObjectType):
    payment_method=graphene.String(required=True)
    expected_updated_at=graphene.DateTime(required=True)
    currency=graphene.String(required=True)
    total=graphene.Field(Money,required=True)
    terms_version=graphene.String(required=True)
    instructions=graphene.String(required=True)
    allocation_method=graphene.String(required=True)
    quote_digest=graphene.String(required=True)
    expires_at=graphene.DateTime(required=True)
    shops=graphene.List(graphene.NonNull(ShopQuotePart),required=True)


class ShopReceipt(graphene.ObjectType):
    order_id=graphene.ID(required=True)
    entitlement_id=graphene.ID(required=True)
    store_id=graphene.ID(required=True)
    confirmed=graphene.Boolean(required=True)
    confirmed_at=graphene.DateTime()
    shipment_revision=graphene.Int()
    review_window_days=graphene.Int()
    source=graphene.String(required=True)


class OrderShopPurchase(graphene.ObjectType):
    order_id=graphene.ID(required=True)
    allocation_id=graphene.ID()
    entitlement_id=graphene.ID()
    store_id=graphene.ID(required=True)
    store_name=graphene.String(required=True)
    currency=graphene.String(required=True)
    amount=graphene.Field(Money)
    allocation_source=graphene.String(required=True)
    payment_method=graphene.String(required=True)
    placement_state=graphene.String(required=True)
    preparation_status=graphene.String()
    delivery_status=graphene.String()
    shipment_revision=graphene.Int()
    receipt=graphene.Field(ShopReceipt)
    wallet_payment=graphene.Field(WalletOrderPaymentView)
    held_funds=graphene.Field(HeldOrderFunds)


class MultiShopQuery(graphene.ObjectType):
    multi_shop_policy=graphene.Field(MultiShopPolicy,required=True)
    my_multi_shop_quote=graphene.Field(MultiShopQuote,payment_method=graphene.String(default_value='COD'),required=True)
    my_order_shop_purchases=graphene.List(graphene.NonNull(OrderShopPurchase),order_id=graphene.ID(required=True),required=True)
    admin_order_shop_purchases=graphene.List(graphene.NonNull(OrderShopPurchase),order_id=graphene.ID(required=True),required=True)
    my_order_shop_receipt=graphene.Field(ShopReceipt,entitlement_id=graphene.ID(required=True),required=True)
    my_held_order_fund_allocations=graphene.List(graphene.NonNull(HeldOrderFunds),order_id=graphene.ID(required=True),required=True)
    admin_held_order_fund_allocations=graphene.List(graphene.NonNull(HeldOrderFunds),order_id=graphene.ID(required=True),required=True)

    @staticmethod
    def resolve_multi_shop_policy(root,info):
        return dict(**service.config(),currencies=list(service.CURRENCY_SCALES),allocation_method=service.ALLOCATION_METHOD)
    @staticmethod
    def resolve_my_multi_shop_quote(root,info,**values):return service.quote(info.context,**values)
    @staticmethod
    def resolve_my_order_shop_purchases(root,info,**values):return service.purchases(info.context,**values)
    @staticmethod
    def resolve_admin_order_shop_purchases(root,info,**values):return service.purchases(info.context,staff=True,**values)
    @staticmethod
    def resolve_my_order_shop_receipt(root,info,**values):return shop_receipts.detail(info.context,**values)
    @staticmethod
    def resolve_my_held_order_fund_allocations(root,info,**values):return order_governance.funds_allocations(info.context,**values)
    @staticmethod
    def resolve_admin_held_order_fund_allocations(root,info,**values):return order_governance.funds_allocations(info.context,staff=True,**values)


class ConfirmOrderShopReceipt(graphene.Mutation):
    class Arguments:
        entitlement_id=graphene.ID(required=True)
        client_reference=graphene.UUID(required=True)
        expected_shipment_revision=graphene.Int(required=True)
        received=graphene.Boolean(required=True)
    ok=graphene.Boolean(required=True)
    recorded=graphene.Boolean(required=True)
    receipt=graphene.Field(ShopReceipt)
    errors=graphene.List(graphene.NonNull(IssueType),required=True)

    @staticmethod
    def mutate(root,info,**values):
        try:
            receipt,recorded=shop_receipts.confirm(info.context,**values)
            return ConfirmOrderShopReceipt(ok=True,recorded=recorded,receipt=receipt,errors=[])
        except DomainError as error:
            return ConfirmOrderShopReceipt(ok=False,recorded=False,receipt=None,errors=[error.as_dict()])


class MultiShopMutation(graphene.ObjectType):
    confirm_my_order_shop_receipt=ConfirmOrderShopReceipt.Field()
