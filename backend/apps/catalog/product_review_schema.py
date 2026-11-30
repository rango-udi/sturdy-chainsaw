# SPDX-License-Identifier: AGPL-3.0-only
"""Purchase feedback contracts with a separate owner-only order identifier."""
import graphene
from apps.accounts.schema import IssueType
from apps.core.errors import DomainError
from . import product_reviews as service


class ProductReviewResponse(graphene.ObjectType):
    id=graphene.ID(required=True)
    display_name=graphene.String(required=True)
    body=graphene.String(required=True)
    status=graphene.String(required=True)
    created_at=graphene.DateTime(required=True)


class PurchaseProductReview(graphene.ObjectType):
    id=graphene.ID(required=True)
    product_id=graphene.ID(required=True)
    display_name=graphene.String(required=True)
    stars=graphene.Int(required=True)
    body=graphene.String(required=True)
    verified_purchase=graphene.Boolean(required=True)
    source=graphene.String(required=True)
    status=graphene.String(required=True)
    revision=graphene.Int(required=True)
    created_at=graphene.DateTime(required=True)
    updated_at=graphene.DateTime(required=True)
    reply=graphene.Field(ProductReviewResponse)


class MyPurchaseProductReview(PurchaseProductReview):
    order_id=graphene.ID(required=True)


class ProductReviewPage(graphene.ObjectType):
    items=graphene.List(graphene.NonNull(PurchaseProductReview),required=True)
    total_count=graphene.Int(required=True)
    page=graphene.Int(required=True)
    page_size=graphene.Int(required=True)
    has_next_page=graphene.Boolean(required=True)


class PrivateProductReviewPage(graphene.ObjectType):
    items=graphene.List(graphene.NonNull(PurchaseProductReview),required=True)
    total_count=graphene.Int(required=True)
    has_next_page=graphene.Boolean(required=True)
    end_id=graphene.ID()


class MyProductReviewPage(PrivateProductReviewPage):
    items=graphene.List(graphene.NonNull(MyPurchaseProductReview),required=True)


class ProductRatingBucket(graphene.ObjectType):
    stars=graphene.Int(required=True)
    count=graphene.Int(required=True)


class ProductReviewSummary(graphene.ObjectType):
    product_id=graphene.ID(required=True)
    review_count=graphene.Int(required=True)
    average_stars=graphene.Decimal()
    distribution=graphene.List(graphene.NonNull(ProductRatingBucket),required=True)
    source=graphene.String(required=True)


class ReviewableProduct(graphene.ObjectType):
    product_id=graphene.ID(required=True)
    product_name=graphene.String(required=True)
    reviewed=graphene.Boolean(required=True)
    deadline=graphene.DateTime()
    expired=graphene.Boolean()


class ProductReviewEligibility(graphene.ObjectType):
    items=graphene.List(graphene.NonNull(ReviewableProduct),required=True)
    deadline=graphene.DateTime()
    expired=graphene.Boolean(required=True)
    receipt_required=graphene.Boolean(required=True)


class ProductReviewAudit(graphene.ObjectType):
    revision=graphene.Int(required=True)
    kind=graphene.String(required=True)
    reason=graphene.String(required=True)
    display_name=graphene.String(required=True)
    created_at=graphene.DateTime(required=True)


def page_arguments():
    return dict(first=graphene.Int(),before_id=graphene.ID(),product=graphene.ID(),status=graphene.String())


class ProductReviewQuery(graphene.ObjectType):
    product_reviews=graphene.Field(ProductReviewPage,product=graphene.ID(required=True),page=graphene.Int(default_value=1),stars=graphene.Int(),search=graphene.String(default_value=''),sort=graphene.String(default_value='NEWEST'),required=True)
    product_review_summary=graphene.Field(ProductReviewSummary,product=graphene.ID(required=True),required=True)
    my_product_review_eligibility=graphene.Field(ProductReviewEligibility,order_id=graphene.ID(required=True),required=True)
    my_product_reviews=graphene.Field(MyProductReviewPage,required=True,**page_arguments())
    my_product_review=graphene.Field(MyPurchaseProductReview,id=graphene.ID(required=True),required=True)
    my_store_product_reviews=graphene.Field(PrivateProductReviewPage,required=True,**page_arguments())
    admin_product_reviews=graphene.Field(PrivateProductReviewPage,required=True,**page_arguments())
    admin_product_review=graphene.Field(PurchaseProductReview,id=graphene.ID(required=True),required=True)
    admin_product_review_history=graphene.List(graphene.NonNull(ProductReviewAudit),id=graphene.ID(required=True),required=True)

    @staticmethod
    def resolve_product_reviews(root,info,**values):return service.listing(info.context,**values)
    @staticmethod
    def resolve_product_review_summary(root,info,**values):return service.reputation(info.context,**values)
    @staticmethod
    def resolve_my_product_review_eligibility(root,info,**values):return service.eligibility(info.context,**values)
    @staticmethod
    def resolve_my_product_reviews(root,info,**values):return service.private_page(info.context,'owner',**values)
    @staticmethod
    def resolve_my_product_review(root,info,**values):return service.detail(info.context,**values)
    @staticmethod
    def resolve_my_store_product_reviews(root,info,**values):return service.private_page(info.context,'seller',**values)
    @staticmethod
    def resolve_admin_product_reviews(root,info,**values):return service.private_page(info.context,'admin',**values)
    @staticmethod
    def resolve_admin_product_review(root,info,**values):return service.detail(info.context,side='admin',**values)
    @staticmethod
    def resolve_admin_product_review_history(root,info,**values):return service.history(info.context,**values)


class ProductReviewResult(graphene.ObjectType):
    ok=graphene.Boolean(required=True)
    recorded=graphene.Boolean(required=True)
    review=graphene.Field(PurchaseProductReview)
    errors=graphene.List(graphene.NonNull(IssueType),required=True)


class MyProductReviewResult(ProductReviewResult):
    review=graphene.Field(MyPurchaseProductReview)


def execute(operation,result_type,request,**values):
    try:
        row,recorded=operation(request,**values)
        return result_type(ok=True,recorded=recorded,review=row,errors=[])
    except DomainError as error:
        return result_type(ok=False,recorded=False,review=None,errors=[error.as_dict()])


class CreateMyProductReview(graphene.Mutation):
    class Arguments:
        order_id=graphene.ID(required=True)
        product=graphene.ID(required=True)
        stars=graphene.Int(required=True)
        body=graphene.String(default_value='')
        client_reference=graphene.UUID(required=True)
    Output=MyProductReviewResult
    @staticmethod
    def mutate(root,info,**values):return execute(service.create,MyProductReviewResult,info.context,**values)


class RespondMyProductReview(graphene.Mutation):
    class Arguments:
        id=graphene.ID(required=True)
        expected_revision=graphene.Int(required=True)
        body=graphene.String(required=True)
        client_reference=graphene.UUID(required=True)
    Output=ProductReviewResult
    @staticmethod
    def mutate(root,info,**values):return execute(service.respond,ProductReviewResult,info.context,**values)


class ModerateProductReview(graphene.Mutation):
    class Arguments:
        id=graphene.ID(required=True)
        expected_revision=graphene.Int(required=True)
        target=graphene.String(required=True)
        hidden=graphene.Boolean(required=True)
        reason=graphene.String()
        client_reference=graphene.UUID(required=True)
    Output=ProductReviewResult
    @staticmethod
    def mutate(root,info,**values):return execute(service.moderate,ProductReviewResult,info.context,**values)


class ProductReviewMutation(graphene.ObjectType):
    create_my_product_review=CreateMyProductReview.Field()
    respond_my_product_review=RespondMyProductReview.Field()
    moderate_product_review=ModerateProductReview.Field()
