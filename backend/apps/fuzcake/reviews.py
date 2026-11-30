# SPDX-License-Identifier: AGPL-3.0-only
"""Compatible HTTP routes for the shared purchase-review service.

The original module path and catalog symbol remain for existing integrations;
all authorization, provenance and state changes live in the catalog service.
"""
import json
from django.http import JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET, require_http_methods
from apps.catalog.schema import CatalogQuery
from apps.catalog import product_reviews as service
from apps.core.errors import DomainError, ErrorCode
from .community import payload


def failure(error):
    status={ErrorCode.AUTH_REQUIRED:401,ErrorCode.AUTH_FORBIDDEN:403,ErrorCode.NOT_FOUND:404,
        ErrorCode.CONFLICT:409,ErrorCode.REVIEW_INELIGIBLE:409,ErrorCode.REVIEW_STATE:409,
        ErrorCode.FEATURE_DISABLED:403,ErrorCode.RATE_LIMITED:429,
        ErrorCode.PROVIDER_UNAVAILABLE:503,ErrorCode.UPSTREAM_NETWORK:503}.get(error.code,400)
    return JsonResponse({'message':error.message,'error':error.as_dict()},status=status)


def project(row):
    result={key:row[name] for key,name in [('id','id'),('productId','product_id'),('displayName','display_name'),
        ('stars','stars'),('body','body'),('verifiedPurchase','verified_purchase'),('status','status'),('revision','revision'),('source','source')]}
    result['createdAt']=row['created_at'].isoformat();result['updatedAt']=row['updated_at'].isoformat()
    reply=row['reply'];result['reply']=dict(id=reply['id'],displayName=reply['display_name'],body=reply['body'],status=reply['status'],createdAt=reply['created_at'].isoformat()) if reply else None
    return result


@never_cache
@require_GET
def eligible(request,order_id):
    try:
        row=service.eligibility(request,order_id)
        return JsonResponse(dict(items=[dict(productId=r['product_id'],productName=r['product_name'],reviewed=r['reviewed'],deadline=r['deadline'].isoformat(),expired=r['expired']) for r in row['items']],
            deadline=row['deadline'].isoformat() if row['deadline'] else None,expired=row['expired'],receiptRequired=row['receipt_required']))
    except DomainError as error:return failure(error)


@never_cache
@require_http_methods(['GET','POST'])
def reviews(request):
    try:
        if request.method=='GET':
            allowed={'productId','page','stars','search','sort'}
            if any(key not in allowed or len(request.GET.getlist(key))!=1 for key in request.GET):raise ValueError()
            row=service.listing(request,request.GET.get('productId',''),page=int(request.GET.get('page','1')),
                stars=int(request.GET['stars']) if 'stars' in request.GET else None,search=request.GET.get('search',''),sort=request.GET.get('sort','newest').upper())
            return JsonResponse(dict(items=[project(r) for r in row['items']],total=row['total_count'],page=row['page'],pageSize=row['page_size'],hasNextPage=row['has_next_page']))
        values=payload(request)
        if any(key not in ('productId','orderId','stars','body','clientReference') for key in values) or type(values.get('orderId')) is not int:raise ValueError()
        row,recorded=service.create(request,order_id=values.get('orderId'),product=values.get('productId'),stars=values.get('stars'),body=values.get('body',''),client_reference=values.get('clientReference'))
        return JsonResponse({'review':project(row),'recorded':recorded},status=201 if recorded else 200)
    except DomainError as error:return failure(error)
    except (ValueError,TypeError,json.JSONDecodeError):return failure(DomainError(ErrorCode.VALIDATION_INVALID,message='Check your rating and try again.'))
