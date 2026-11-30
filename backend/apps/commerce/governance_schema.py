# SPDX-License-Identifier: AGPL-3.0-only
"""Explicit participant agreements, complaints and manually recorded custody operations."""
import graphene
from apps.accounts.schema import IssueType
from apps.core.errors import DomainError
from . import order_governance as service, orders
from .order_schema import PlaceMyCodOrder, PlaceOrderResult, result


class CancellationAgreement(graphene.ObjectType):
    id=graphene.ID(required=True)
    order_id=graphene.ID(required=True)
    revision=graphene.Int(required=True)
    status=graphene.String(required=True)
    requester_kind=graphene.String(required=True)
    reason=graphene.String(required=True)
    message=graphene.String(required=True)
    required_count=graphene.Int(required=True)
    accepted_count=graphene.Int(required=True)
    all_accepted=graphene.Boolean(required=True)
    my_decision=graphene.String(required=True)


class Complaint(graphene.ObjectType):
    id=graphene.ID(required=True)
    order_id=graphene.ID(required=True)
    entitlement_id=graphene.ID(required=True)
    status=graphene.String(required=True)
    revision=graphene.Int(required=True)
    category=graphene.String(required=True)
    details=graphene.String(required=True)
    resolution=graphene.String(required=True)
    created_at=graphene.DateTime(required=True)
    closed_at=graphene.DateTime()


class HeldOrderFunds(graphene.ObjectType):
    id=graphene.ID()
    allocation_id=graphene.ID()
    store_id=graphene.ID()
    order_id=graphene.ID(required=True)
    status=graphene.String(required=True)
    revision=graphene.Int(required=True)
    amount=graphene.Decimal()
    currency=graphene.String(required=True)
    buyer_completed=graphene.Boolean(required=True)
    sellers_completed=graphene.Int(required=True)
    sellers_required=graphene.Int(required=True)
    source=graphene.String(required=True)
    bank_transfer_performed=graphene.Boolean(required=True)
    psp_hold_verified=graphene.Boolean(required=True)
    instructions=graphene.String(required=True)


class GovernancePolicy(graphene.ObjectType):
    enabled=graphene.Boolean(required=True)
    held_transfer_enabled=graphene.Boolean(required=True)
    page_size=graphene.Int(required=True)
    message_max_length=graphene.Int(required=True)
    max_cases_per_order=graphene.Int(required=True)
    max_events_per_order=graphene.Int(required=True)
    transfer_instructions=graphene.String(required=True)


class GovernanceEvent(graphene.ObjectType):
    id=graphene.ID(required=True)
    kind=graphene.String(required=True)
    actor_kind=graphene.String(required=True)
    message=graphene.String(required=True)
    created_at=graphene.DateTime(required=True)
    evidence_reference=graphene.UUID()


class OrderParticipant(graphene.ObjectType):
    id=graphene.ID(required=True)
    order_id=graphene.ID(required=True)
    store_id=graphene.ID(required=True)
    store_name=graphene.String(required=True)


class GovernanceQuery(graphene.ObjectType):
    my_order_participants=graphene.List(graphene.NonNull(OrderParticipant),order_id=graphene.ID(required=True),required=True)
    @staticmethod
    def resolve_my_order_participants(root,info,**values):return service.participants(info.context,**values)

    my_held_order_funds_history=graphene.List(graphene.NonNull(GovernanceEvent),order_id=graphene.ID(required=True),allocation_id=graphene.ID(),before_id=graphene.ID(),required=True)
    admin_held_order_funds_history=graphene.List(graphene.NonNull(GovernanceEvent),order_id=graphene.ID(required=True),allocation_id=graphene.ID(),before_id=graphene.ID(),required=True)
    order_complaint_messages=graphene.List(graphene.NonNull(GovernanceEvent),id=graphene.ID(required=True),before_id=graphene.ID(),required=True)
    @staticmethod
    def resolve_my_held_order_funds_history(root,info,**values):return service.funds_history(info.context,**values)
    @staticmethod
    def resolve_admin_held_order_funds_history(root,info,**values):return service.funds_history(info.context,staff=True,**values)
    @staticmethod
    def resolve_order_complaint_messages(root,info,**values):return service.complaint_messages(info.context,**values)

    order_governance_policy=graphene.Field(GovernancePolicy,required=True)
    my_order_cancellation_agreements=graphene.List(graphene.NonNull(CancellationAgreement),order_id=graphene.ID(required=True),before_id=graphene.ID(),required=True)
    my_order_complaints=graphene.List(graphene.NonNull(Complaint),order_id=graphene.ID(required=True),before_id=graphene.ID(),required=True)
    admin_order_complaints=graphene.List(graphene.NonNull(Complaint),order_id=graphene.ID(required=True),before_id=graphene.ID(),required=True)
    my_held_order_funds=graphene.Field(HeldOrderFunds,order_id=graphene.ID(required=True),allocation_id=graphene.ID())
    admin_held_order_funds=graphene.Field(HeldOrderFunds,order_id=graphene.ID(required=True),allocation_id=graphene.ID())
    @staticmethod
    def resolve_order_governance_policy(root,info):return service.config()
    @staticmethod
    def resolve_my_order_cancellation_agreements(root,info,**values):return service.cancellation_inbox(info.context,**values)
    @staticmethod
    def resolve_my_order_complaints(root,info,**values):return service.complaints(info.context,**values)
    @staticmethod
    def resolve_admin_order_complaints(root,info,**values):return service.complaints(info.context,staff=True,**values)
    @staticmethod
    def resolve_my_held_order_funds(root,info,**values):return service.funds(info.context,**values)
    @staticmethod
    def resolve_admin_held_order_funds(root,info,**values):return service.funds(info.context,staff=True,**values)


def execute(output,fn,request,field,**values):
    try:
        row,changed=fn(request,**values)
        return output(ok=True,changed=changed,errors=[],**{field:row})
    except DomainError as error:return output(ok=False,changed=False,errors=[error.as_dict()])


class DecideCancellation(graphene.Mutation):
    class Arguments:
        id=graphene.ID(required=True)
        client_reference=graphene.UUID(required=True)
        expected_revision=graphene.Int(required=True)
        accepted=graphene.Boolean(required=True)
    ok=graphene.Boolean(required=True)
    changed=graphene.Boolean(required=True)
    agreement=graphene.Field(CancellationAgreement)
    errors=graphene.List(graphene.NonNull(IssueType),required=True)
    @staticmethod
    def mutate(root,info,**values):return execute(DecideCancellation,service.decide_cancellation,info.context,'agreement',**values)


class OpenComplaint(graphene.Mutation):
    class Arguments:
        entitlement_id=graphene.ID(required=True)
        client_reference=graphene.UUID(required=True)
        category=graphene.String(required=True)
        details=graphene.String(required=True)
        share_with_counterparty=graphene.Boolean(required=True)
    ok=graphene.Boolean(required=True)
    changed=graphene.Boolean(required=True)
    complaint=graphene.Field(Complaint)
    errors=graphene.List(graphene.NonNull(IssueType),required=True)
    @staticmethod
    def mutate(root,info,**values):return execute(OpenComplaint,service.open_complaint,info.context,'complaint',**values)


class CloseComplaint(graphene.Mutation):
    class Arguments:
        id=graphene.ID(required=True)
        client_reference=graphene.UUID(required=True)
        expected_revision=graphene.Int(required=True)
        message=graphene.String(required=True)
        withdraw=graphene.Boolean(default_value=False)
    ok=graphene.Boolean(required=True)
    changed=graphene.Boolean(required=True)
    complaint=graphene.Field(Complaint)
    errors=graphene.List(graphene.NonNull(IssueType),required=True)
    @staticmethod
    def mutate(root,info,**values):return execute(CloseComplaint,service.close_complaint,info.context,'complaint',**values)


class MessageComplaint(graphene.Mutation):
    class Arguments:
        id=graphene.ID(required=True)
        client_reference=graphene.UUID(required=True)
        expected_revision=graphene.Int(required=True)
        message=graphene.String(required=True)
        share_with_counterparty=graphene.Boolean(required=True)
    ok=graphene.Boolean(required=True)
    changed=graphene.Boolean(required=True)
    complaint=graphene.Field(Complaint)
    errors=graphene.List(graphene.NonNull(IssueType),required=True)
    @staticmethod
    def mutate(root,info,**values):return execute(MessageComplaint,service.message_complaint,info.context,'complaint',**values)


class ActOnHeldFunds(graphene.Mutation):
    class Arguments:
        allocation_id=graphene.ID()
        order_id=graphene.ID(required=True)
        client_reference=graphene.UUID(required=True)
        expected_revision=graphene.Int(required=True)
        action=graphene.String(required=True)
        operations_confirmed=graphene.Boolean(required=True)
        amount=graphene.Decimal()
        currency=graphene.String()
        evidence_reference=graphene.UUID()
    ok=graphene.Boolean(required=True)
    changed=graphene.Boolean(required=True)
    funds=graphene.Field(HeldOrderFunds)
    errors=graphene.List(graphene.NonNull(IssueType),required=True)
    @staticmethod
    def mutate(root,info,**values):return execute(ActOnHeldFunds,service.funds_action,info.context,'funds',**values)


class PlaceHeldTransferOrder(graphene.Mutation):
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
    def mutate(root,info,**values):return result(orders.place,info.context,payment_method='HELD_TRANSFER',**values)


class GovernanceMutation(graphene.ObjectType):
    message_order_complaint=MessageComplaint.Field()
    decide_my_order_cancellation=DecideCancellation.Field()
    open_my_order_complaint=OpenComplaint.Field()
    close_order_complaint=CloseComplaint.Field()
    act_on_held_order_funds=ActOnHeldFunds.Field()
    place_my_held_transfer_order=PlaceHeldTransferOrder.Field()
