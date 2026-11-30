# SPDX-License-Identifier: AGPL-3.0-only
"""Immutable purchase ratings and revisioned seller/moderator operations.

Both setup profiles use this service. Persisted tables remain in the historical
fuzcake app; no native write, contact lookup or activity collection is performed.
"""
import unicodedata
from datetime import timedelta
from decimal import Decimal, ROUND_HALF_UP
from types import SimpleNamespace

from django.conf import settings
from django.db import transaction
from django.db.models import Count, Q
from django.utils import timezone

from apps.accounts.models import User
from apps.accounts.administration import identifier
from apps.accounts.backends import LocalAwareBackend
from apps.commerce import orders
from apps.commerce.demo_shipping import reference, digest
from apps.commerce.models import OrderPlacement, OrderSellerEntitlement, OrderReceiptConfirmation
from apps.core.errors import DomainError, ErrorCode
from apps.fuzcake.models import ProductReview as Review, ProductReviewReply as Reply, ProductReviewEvent as Event
from apps.stores.models import Store
from .schema import CatalogQuery

REASONS=('CONTENT_APPROVED','SPAM','ABUSE','PERSONAL_DATA','MISLEADING','OFF_TOPIC','OTHER')
SORTS={'NEWEST':('-id',),'OLDEST':('id',),'HIGHEST':('-stars','-id'),'LOWEST':('stars','-id')}


def config():return settings.POLICY['product_reviews']


def gate():
    if not config()['enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)


def actor(request,admin=False,write=False,lock=False):
    user=orders.actor(request,lock=lock)
    if admin:
        permission='moderate_product_reviews' if write else 'view_product_reviews'
        permitted=user.has_perm('fuzcake.'+permission) or not write and user.has_perm('fuzcake.moderate_product_reviews')
        if user.role!='ADMIN' or not permitted:raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    return user


def text(value,field,maximum,required=False):
    if not isinstance(value,str) or len(value)>maximum:raise DomainError(ErrorCode.VALIDATION_INVALID,field)
    value=unicodedata.normalize('NFC',value.replace('\r\n','\n').replace('\r','\n')).strip()
    if (required and not value) or len(value)>maximum or any(unicodedata.category(c) in ('Cc','Cs') and c not in '\n\t' for c in value):
        raise DomainError(ErrorCode.VALIDATION_INVALID,field)
    return value


def product_id(value):return text(value,'productId',255,True)


def active_users():
    users=User.objects.filter(is_active=True)
    if not settings.FUZCAKE_ENABLED:users=users.filter(persona__isnull=True)
    return users


def public_rows():return Review.objects.filter(hidden=False,author__in=active_users())


def visible_product(request,id):
    gate()
    row=CatalogQuery.resolve_product(None,SimpleNamespace(context=request),id=id)
    if row is None:raise DomainError(ErrorCode.NOT_FOUND,'productId')
    if row.get('id')!=id:raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)


def project(row,user=None,staff=False):
    """Private purchase identifiers are added only in the dedicated owner type."""
    reply=Reply.objects.select_related('actor').filter(review=row).first()
    mine=reply and user is not None and reply.actor_id==user.pk
    visible=reply and not reply.hidden and LocalAwareBackend().user_can_authenticate(reply.actor)
    result=dict(id=row.pk,product_id=row.product_id,display_name=row.author.display_name,
        stars=row.stars,body=row.body,verified_purchase=True,source='RECEIPT_CONFIRMED_PRODUCT_REVIEW',
        status='HIDDEN' if row.hidden else 'PUBLISHED',revision=row.revision,
        created_at=row.created_at,updated_at=row.updated_at or row.created_at,
        reply=dict(id=reply.pk,display_name=reply.actor.display_name,body=reply.body,
            status='HIDDEN' if reply.hidden else 'PUBLISHED',created_at=reply.created_at) if reply and (staff or mine or visible and not row.hidden) else None)
    if user is not None and user.pk==row.author_id:result['order_id']=row.placement_id
    return result


def scoped(user,side):
    rows=Review.objects.select_related('author','entitlement__store','placement')
    if side=='owner':return rows.filter(author=user)
    if side=='seller':
        if user.role not in ('SELLER','ADMIN'):raise DomainError(ErrorCode.AUTH_FORBIDDEN)
        return rows.filter(entitlement__seller=user,entitlement__store__owner=user)
    return rows


def owned(user,id,side):
    row=scoped(user,side).filter(pk=identifier(id)).first()
    if row is None:raise DomainError(ErrorCode.NOT_FOUND,'id')
    return row


def listing(request,product, page=1,stars=None,search='',sort='NEWEST'):
    product=product_id(product);visible_product(request,product)
    if type(page) is not int or not 1<=page<=10000:raise DomainError(ErrorCode.VALIDATION_INVALID,'page')
    if sort not in SORTS:raise DomainError(ErrorCode.VALIDATION_INVALID,'sort')
    rows=public_rows().filter(product_id=product)
    if stars is not None:
        if type(stars) is not int or not 1<=stars<=5:raise DomainError(ErrorCode.VALIDATION_INVALID,'stars')
        rows=rows.filter(stars=stars)
    search=text(search,'search',200)
    if search:rows=rows.filter(Q(body__icontains=search)|Q(author__display_name__icontains=search))
    total=rows.count();size=config()['page_size'];start=(page-1)*size
    return dict(items=[project(row) for row in rows.select_related('author').order_by(*SORTS[sort])[start:start+size]],
        total_count=total,page=page,page_size=size,has_next_page=start+size<total)


def reputation(request,product):
    product=product_id(product);visible_product(request,product)
    counts={r['stars']:r['count'] for r in public_rows().filter(product_id=product).values('stars').annotate(count=Count('id'))}
    count=sum(counts.values())
    average=(Decimal(sum(k*v for k,v in counts.items()))/count).quantize(Decimal('.01'),rounding=ROUND_HALF_UP) if count else None
    return dict(product_id=product,review_count=count,average_stars=average,
        distribution=[dict(stars=n,count=counts.get(n,0)) for n in range(1,6)],source='PUBLISHED_RECEIPT_CONFIRMED_PRODUCT_REVIEWS')


def private_page(request,side,first=None,before_id=None,product=None,status=None):
    user=actor(request,admin=side=='admin');rows=scoped(user,side)
    if product is not None:rows=rows.filter(product_id=product_id(product))
    if status is not None:
        if status not in ('PUBLISHED','HIDDEN'):raise DomainError(ErrorCode.VALIDATION_INVALID,'status')
        # Hidden replies remain discoverable when their parent is published.
        rows=rows.filter(Q(hidden=True)|Q(seller_reply__hidden=True)) if status=='HIDDEN' else rows.filter(hidden=False)
    size=config()['page_size'] if first is None else first
    if type(size) is not int or not 1<=size<=config()['page_size']:raise DomainError(ErrorCode.VALIDATION_INVALID,'first')
    count=rows.count()
    if before_id is not None:rows=rows.filter(pk__lt=identifier(before_id,'beforeId'))
    batch=list(rows.order_by('-id')[:size+1]);visible=batch[:size]
    return dict(items=[project(row,user,side=='admin') for row in visible],total_count=count,
        has_next_page=len(batch)>size,end_id=visible[-1].pk if visible else None)


def detail(request,id,side='owner'):
    user=actor(request,admin=side=='admin');return project(owned(user,id,side),user,side=='admin')


def purchase_choices(order,user):
    """Use captured exact product/variant bindings and proven seller aggregates.

    Never backfill a seller or purchase using a matching SKU, email or
    the current catalog owner. Historical records without enough proof stay out.
    """
    if not isinstance(order.seller_snapshot,list):return {}
    entitlements={(ent.store_id,ent.seller_id):ent for ent in order.seller_entitlements.select_related('store')}
    groups={}
    for line in order.seller_snapshot:
        if not isinstance(line,dict):continue
        keys=('store_id','seller_id','product_id','variant_id','quantity')
        if not all(key in line for key in keys):continue
        if any(type(line[key]) is not int or line[key]<1 for key in ('store_id','seller_id','quantity')):continue
        if any(not isinstance(line[key],str) or not 1<=len(line[key])<=255 for key in ('product_id','variant_id')):continue
        groups.setdefault((line['store_id'],line['seller_id']),[]).append(line)
    candidates={};ambiguous=set()
    for key,lines in groups.items():
        ent=entitlements.get(key)
        if ent is None or sum(line['quantity'] for line in lines)!=ent.quantity:continue
        if ent.seller_id==user.pk or ent.store.owner_id==user.pk:continue
        for line in lines:
            product=line['product_id']
            if product in candidates and candidates[product].pk!=ent.pk:ambiguous.add(product)
            candidates[product]=ent
    return {key:value for key,value in candidates.items() if key not in ambiguous}


def eligibility(request,order_id):
    user=actor(request);orders.history_gate();gate()
    row=OrderPlacement.objects.filter(pk=identifier(order_id,'orderId'),user=user,state__in=orders.CREATED).first()
    if row is None:raise DomainError(ErrorCode.NOT_FOUND,'orderId')
    from apps.commerce.shop_receipts import receipt_for
    reviewed=set(Review.objects.filter(placement=row).values_list('product_id',flat=True))
    choices=purchase_choices(row,user)
    from .models import ManagedProduct
    names=dict(ManagedProduct.objects.filter(saleor_id__in=choices).values_list('saleor_id','name'))
    items=[]
    for product,ent in choices.items():
        receipt=receipt_for(row,ent.store_id,user.pk)
        if receipt is None:continue
        deadline=receipt.confirmed_at+timedelta(days=receipt.review_window_days)
        items.append(dict(product_id=product,product_name=names.get(product) or 'Product in this purchase',
            reviewed=product in reviewed,deadline=deadline,expired=timezone.now()>deadline))
    # Legacy aggregate fields remain usable; each shop's actual receipt controls
    # its own window and the selected product must use the item deadline.
    return dict(items=items,deadline=max((i['deadline'] for i in items),default=None),
        expired=bool(items) and all(i['expired'] for i in items),receipt_required=not items)


def replay(user,ref,hashed,side):
    event=Event.objects.filter(actor=user,client_reference=ref).first()
    if event:
        if event.digest!=hashed:raise DomainError(ErrorCode.CONFLICT,'clientReference')
        return owned(user,event.review_id,side)


def append(row,user,ref,hashed,kind,reason=''):
    Event.objects.create(review=row,actor=user,client_reference=ref,digest=hashed,revision=row.revision,kind=kind,reason=reason)


@transaction.atomic
def create(request,order_id,product,stars,body,client_reference):
    user=actor(request,lock=True);id=identifier(order_id,'orderId');product=product_id(product)
    if type(stars) is not int or not 1<=stars<=5:raise DomainError(ErrorCode.VALIDATION_INVALID,'stars')
    body=text(body,'body',10000);ref=reference(client_reference)
    hashed=digest(['CREATE',id,product,stars,body])
    old=replay(user,ref,hashed,'owner')
    if old:return project(old,user),False
    # Compatibility with immutable reviews created before the event journal.
    old=Review.objects.filter(author=user,client_reference=ref).first()
    if old:
        if (old.placement_id,old.product_id,old.stars,old.body)!=(id,product,stars,body):raise DomainError(ErrorCode.CONFLICT,'clientReference')
        return project(old,user),False
    gate();orders.history_gate()
    if len(body)>config()['body_max_length']:raise DomainError(ErrorCode.VALIDATION_INVALID,'body')
    order=OrderPlacement.objects.select_for_update().filter(pk=id,user=user,state__in=orders.CREATED).first()
    if order is None:raise DomainError(ErrorCode.NOT_FOUND,'orderId')
    if not OrderReceiptConfirmation.objects.filter(placement=order,confirmed_by=user).exists() and not order.seller_entitlements.filter(buyer_receipt__confirmed_by=user).exists():
        raise DomainError(ErrorCode.REVIEW_INELIGIBLE,'orderId')
    ent=purchase_choices(order,user).get(product)
    if ent is None:raise DomainError(ErrorCode.AUTH_FORBIDDEN,'productId','This product is not eligible for a review from this purchase.')
    from apps.commerce.shop_receipts import receipt_for
    from apps.commerce.models import OrderShopReceipt
    receipt=receipt_for(order,ent.store_id,user.pk)
    if receipt is None:raise DomainError(ErrorCode.REVIEW_INELIGIBLE,'orderId','Confirm that you received this shop delivery before reviewing its products.')
    if timezone.now()>receipt.confirmed_at+timedelta(days=receipt.review_window_days):
        raise DomainError(ErrorCode.REVIEW_STATE,'orderId','The review period for this purchase has ended.')
    if Review.objects.filter(placement=order,product_id=product).exists():raise DomainError(ErrorCode.CONFLICT,'productId','You already reviewed this product for this purchase.')
    row=Review.objects.create(placement=order,receipt=None if isinstance(receipt,OrderShopReceipt) else receipt,shop_receipt=receipt if isinstance(receipt,OrderShopReceipt) else None,entitlement=ent,author=user,product_id=product,client_reference=ref,stars=stars,body=body)
    append(row,user,ref,hashed,'CREATED')
    return project(row,user),True


def participants(request,preview,admin=False):
    ids={request.user.pk,preview.author_id}
    if preview.entitlement_id:ids.add(preview.entitlement.seller_id)
    list(User.objects.select_for_update().filter(pk__in=ids).order_by('pk'))
    return actor(request,admin=admin,write=admin)


def revision(row,expected):
    if type(expected) is not int or not 1<=expected<=2147483646:raise DomainError(ErrorCode.VALIDATION_INVALID,'expectedRevision')
    if row.revision!=expected:raise DomainError(ErrorCode.CONFLICT,'expectedRevision')


def budget(row,hiding=False):
    # Hiding still works at the quota so abusive text cannot be trapped online.
    if row.revision>=config()['max_events'] and not hiding:raise DomainError(ErrorCode.REVIEW_UPDATE_LIMIT)


def respond(request,id,expected_revision,body,client_reference):
    user=actor(request);preview=owned(user,id,'seller')
    if type(expected_revision) is not int or not 1<=expected_revision<=2147483646:raise DomainError(ErrorCode.VALIDATION_INVALID,'expectedRevision')
    body=text(body,'body',10000,True);ref=reference(client_reference)
    hashed=digest(['REPLY',preview.pk,expected_revision,body])
    old=replay(user,ref,hashed,'seller')
    if old:return project(old,user),False
    if Review.objects.filter(author=user,client_reference=ref).exists():raise DomainError(ErrorCode.CONFLICT,'clientReference')
    gate()
    if len(body)>config()['reply_max_length']:raise DomainError(ErrorCode.VALIDATION_INVALID,'body')
    with transaction.atomic():
        user=participants(request,preview)
        store=Store.objects.select_for_update().get(pk=preview.entitlement.store_id)
        row=owned(user,preview.pk,'seller')
        row=Review.objects.select_for_update().get(pk=row.pk)
        old=replay(user,ref,hashed,'seller')
        if old:return project(old,user),False
        revision(row,expected_revision);budget(row)
        if store.is_suspended or row.hidden or not LocalAwareBackend().user_can_authenticate(row.author):raise DomainError(ErrorCode.REVIEW_STATE)
        if Reply.objects.filter(review=row).exists():raise DomainError(ErrorCode.CONFLICT,'id','This review already has a seller response.')
        Reply.objects.create(review=row,actor=user,body=body)
        row.revision+=1;row.save(update_fields=['revision','updated_at'])
        append(row,user,ref,hashed,'REPLIED')
        return project(row,user),True


def moderate(request,id,expected_revision,target,hidden,client_reference,reason=None):
    user=actor(request,admin=True,write=True);preview=owned(user,id,'admin')
    if type(expected_revision) is not int or not 1<=expected_revision<=2147483646:raise DomainError(ErrorCode.VALIDATION_INVALID,'expectedRevision')
    if target not in ('REVIEW','REPLY') or type(hidden) is not bool:raise DomainError(ErrorCode.VALIDATION_INVALID,'target')
    if reason is None:reason='OTHER' if hidden else 'CONTENT_APPROVED'
    if reason not in REASONS or (not hidden and reason!='CONTENT_APPROVED') or (hidden and reason=='CONTENT_APPROVED'):
        raise DomainError(ErrorCode.VALIDATION_INVALID,'reason')
    ref=reference(client_reference);hashed=digest(['MODERATE',preview.pk,expected_revision,target,hidden,reason])
    old=replay(user,ref,hashed,'admin')
    if old:return project(old,user,True),False
    if Review.objects.filter(author=user,client_reference=ref).exists():raise DomainError(ErrorCode.CONFLICT,'clientReference')
    with transaction.atomic():
        user=participants(request,preview,True)
        row=Review.objects.select_for_update().get(pk=preview.pk)
        old=replay(user,ref,hashed,'admin')
        if old:return project(old,user,True),False
        revision(row,expected_revision);budget(row,hiding=hidden)
        source=row if target=='REVIEW' else Reply.objects.select_for_update().filter(review=row).first()
        if source is None:raise DomainError(ErrorCode.NOT_FOUND,'reply')
        if source.hidden==hidden:raise DomainError(ErrorCode.REVIEW_STATE)
        source.hidden=hidden
        if target=='REPLY':source.save(update_fields=['hidden'])
        row.revision+=1;row.save(update_fields=['hidden','revision','updated_at'])
        append(row,user,ref,hashed,target+('_HIDDEN' if hidden else '_RESTORED'),reason)
        return project(row,user,True),True


def history(request,id):
    user=actor(request,admin=True);row=owned(user,id,'admin')
    return [dict(revision=e.revision,kind=e.kind,reason=e.reason,display_name=e.actor.display_name,created_at=e.created_at)
        for e in row.events.select_related('actor').order_by('revision')]


def report_subject(info,kind,reference):
    """Public content reference only; no receipt, order, contacts or body copy."""
    gate()
    if kind=='PRODUCT_REVIEW':
        row=public_rows().filter(pk=identifier(reference,'targetReference')).first()
        if row is None:raise DomainError(ErrorCode.NOT_FOUND,'targetReference')
        user_id=row.author_id
    else:
        reply=Reply.objects.select_related('review').filter(pk=identifier(reference,'targetReference'),hidden=False,actor__in=active_users(),review__in=public_rows()).first()
        if reply is None:raise DomainError(ErrorCode.NOT_FOUND,'targetReference')
        row=reply.review;user_id=reply.actor_id
    visible_product(info.context,row.product_id)
    return user_id
