# SPDX-License-Identifier: AGPL-3.0-only
"""Buyer-owned COD placement and history; native Saleor capabilities are never exposed."""
import graphene
from graphene.types.generic import GenericScalar
from apps.accounts.schema import IssueType
from apps.catalog.schema import Money
from apps.core.errors import DomainError, ErrorCode
from .schema import TaxedAmount
from .checkout_schema import CheckoutAddress
from . import orders


class BuyerOrderLine(graphene.ObjectType):
    product_name=graphene.String(required=True)
    variant_name=graphene.String(required=True)
    sku=graphene.String()
    quantity=graphene.Int(required=True)
    unit_price=graphene.Field(TaxedAmount,required=True)
    total_price=graphene.Field(TaxedAmount,required=True)


class BuyerOrder(graphene.ObjectType):
    payment_method=graphene.String(required=True)
    id=graphene.ID(required=True)
    number=graphene.String(required=True)
    status=graphene.String(required=True)
    created=graphene.DateTime(required=True)
    updated_at=graphene.DateTime(required=True)
    observed_at=graphene.DateTime(required=True)
    is_paid=graphene.Boolean(required=True)
    charge_status=graphene.String(required=True)
    total_charged=graphene.Field(Money,required=True)
    email=graphene.String()
    shipping_required=graphene.Boolean(required=True)
    shipping_method=graphene.String()
    shipping_address=graphene.Field(CheckoutAddress)
    billing_address=graphene.Field(CheckoutAddress)
    subtotal=graphene.Field(TaxedAmount,required=True)
    shipping_price=graphene.Field(TaxedAmount,required=True)
    total=graphene.Field(TaxedAmount,required=True)
    lines=graphene.List(graphene.NonNull(BuyerOrderLine),required=True)
    attention_reasons=graphene.List(graphene.NonNull(graphene.String),required=True)


class BuyerOrderSummary(graphene.ObjectType):
    payment_method=graphene.String(required=True)
    id=graphene.ID(required=True)
    number=graphene.String(required=True)
    status=graphene.String(required=True)
    is_paid=graphene.Boolean(required=True)
    total=graphene.Field(TaxedAmount,required=True)
    attention_reasons=graphene.List(graphene.NonNull(graphene.String),required=True)
    observed_at=graphene.DateTime(required=True)
    created_at=graphene.DateTime(required=True)


class BuyerOrderPage(graphene.ObjectType):
    items=graphene.List(graphene.NonNull(BuyerOrderSummary),required=True)
    has_next_page=graphene.Boolean(required=True)
    end_id=graphene.ID()
    end_cursor=graphene.String()
    total_count=graphene.Int(required=True)


BuyerOrderStatus = graphene.Enum('BuyerOrderStatus', [(s, s) for s in orders.STATUSES])


class BuyerOrderHistoryOrder(graphene.Enum):
    NEWEST = 'NEWEST'
    OLDEST = 'OLDEST'


class BuyerOrderHistoryFilter(graphene.InputObjectType):
    search = graphene.String()
    statuses = graphene.List(graphene.NonNull(BuyerOrderStatus))
    is_paid = graphene.Boolean()
    needs_attention = graphene.Boolean()
    placed_from = graphene.DateTime()
    placed_until = graphene.DateTime()


class BuyerOrderPlacement(graphene.ObjectType):
    client_reference=graphene.UUID(required=True)
    id=graphene.ID(required=True)
    status=graphene.String(required=True)
    payment_method=graphene.String(required=True)
    failure_code=graphene.String()
    order=graphene.Field(BuyerOrder)
    terms_snapshot=GenericScalar(required=True)
    created_at=graphene.DateTime(required=True)
    updated_at=graphene.DateTime(required=True)


class PlaceOrderResult(graphene.ObjectType):
    ok=graphene.Boolean(required=True)
    placement=graphene.Field(BuyerOrderPlacement)
    errors=graphene.List(graphene.NonNull(IssueType),required=True)


def result(operation,request,**values):
    try:
        row=operation(request,**values)
        if row['status'] in orders.CREATED:return PlaceOrderResult(ok=True,placement=row,errors=[])
        code=ErrorCode(row['failure_code']) if row['status']=='REJECTED' and row['failure_code'] else ErrorCode.ORDER_OUTCOME_UNKNOWN
        return PlaceOrderResult(ok=False,placement=row,errors=[DomainError(code).as_dict()])
    except DomainError as error:return PlaceOrderResult(ok=False,placement=None,errors=[error.as_dict()])


class OrderQuery(graphene.ObjectType):
    my_pending_order_placement=graphene.Field(BuyerOrderPlacement)
    my_orders=graphene.Field(BuyerOrderPage,first=graphene.Int(),before_id=graphene.ID(),after=graphene.String(),
        filter=graphene.Argument(BuyerOrderHistoryFilter),order=BuyerOrderHistoryOrder(),required=True)
    my_order=graphene.Field(BuyerOrder,id=graphene.ID(required=True),required=True)
    my_order_placement=graphene.Field(BuyerOrderPlacement,client_reference=graphene.UUID(required=True),required=True)

    @staticmethod
    def resolve_my_pending_order_placement(root,info):return orders.pending(info.context)

    @staticmethod
    def resolve_my_orders(root,info,**values):
        if values.get('order') is not None:values['order']=values['order'].value
        if values.get('filter') is not None:
            values['filter']=dict(values['filter'])
            if values['filter'].get('statuses') is not None:
                values['filter']['statuses']=[status.value for status in values['filter']['statuses']]
        return orders.listing(info.context,**values)
    @staticmethod
    def resolve_my_order(root,info,**values):return orders.get_order(info.context,**values)
    @staticmethod
    def resolve_my_order_placement(root,info,**values):return orders.get_placement(info.context,**values)


class PlaceMyCodOrder(graphene.Mutation):
    class Arguments:
        multi_shop_digest=graphene.String()
        multi_shop_accepted=graphene.Boolean()
        client_reference=graphene.UUID(required=True)
        expected_updated_at=graphene.DateTime(required=True)
        expected_total=graphene.Decimal(required=True)
        currency=graphene.String(required=True)
        terms_version=graphene.String(required=True)
        accepted_terms=graphene.Boolean(required=True)
    Output=PlaceOrderResult
    @staticmethod
    def mutate(root,info,**values):return result(orders.place,info.context,**values)


class ReconcileMyOrderPlacement(graphene.Mutation):
    class Arguments:
        client_reference=graphene.UUID(required=True)
    Output=PlaceOrderResult
    @staticmethod
    def mutate(root,info,**values):return result(orders.reconcile,info.context,**values)


class RefreshMyOrder(graphene.Mutation):
    class Arguments:
        id=graphene.ID(required=True)
    ok=graphene.Boolean(required=True)
    order=graphene.Field(BuyerOrder)
    errors=graphene.List(graphene.NonNull(IssueType),required=True)
    @staticmethod
    def mutate(root,info,**values):
        try:return RefreshMyOrder(ok=True,order=orders.refresh(info.context,**values),errors=[])
        except DomainError as error:return RefreshMyOrder(ok=False,order=None,errors=[error.as_dict()])


class OrderMutation(graphene.ObjectType):
    place_my_cod_order=PlaceMyCodOrder.Field()
    reconcile_my_order_placement=ReconcileMyOrderPlacement.Field()
    refresh_my_order=RefreshMyOrder.Field()
