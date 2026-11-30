# SPDX-License-Identifier: AGPL-3.0-only
"""Receipt-confirmed seller reputation, moderated replies and withdrawal without content resurrection."""
from decimal import Decimal, ROUND_HALF_UP
import unicodedata
from django.conf import settings
from django.db import transaction
from django.db.models import Count
from apps.accounts.models import User
from apps.accounts.services import require_user
from apps.accounts.administration import identifier
from apps.commerce import orders
from apps.commerce.demo_shipping import reference, digest
from apps.commerce.models import OrderPlacement, OrderSellerEntitlement, OrderReceiptConfirmation
from apps.stores.models import Store
from apps.core.errors import DomainError, ErrorCode
from .models import SellerReview, SellerReviewReply, SellerReviewEvent

REASONS=('CONTENT_APPROVED','SPAM','ABUSE','PERSONAL_DATA','OFF_TOPIC','OTHER')


def config():return settings.POLICY['seller_reviews']


def gate():
    if not config()['enabled']:raise DomainError(ErrorCode.FEATURE_DISABLED)


def actor(request,lock=False,staff=False):
    current=require_user(request)
    user=(User.objects.select_for_update() if lock else User.objects).get(pk=current.pk)
    if not user.is_active:raise DomainError(ErrorCode.AUTH_REQUIRED)
    if staff and (user.role!='ADMIN' or not user.has_perm('catalog.moderate_seller_reviews')):raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    gate();return user


def stores():return Store.objects.filter(is_active=True,is_suspended=False,owner__is_active=True)


def published():return SellerReview.objects.filter(status='PUBLISHED',author__is_active=True)


def normalize_body(value,required=False):
    """Normalize bounded plain text; explicit null and control/surrogate characters are rejected."""
    maximum=config()['body_max_length']
    if not isinstance(value,str) or len(value)>maximum:raise DomainError(ErrorCode.VALIDATION_INVALID,'body')
    value=unicodedata.normalize('NFC',value.replace('\r\n','\n').replace('\r','\n')).strip()
    if (required and not value) or len(value)>maximum or any(unicodedata.category(c) in ('Cc','Cs') and c not in '\n\t' for c in value):
        raise DomainError(ErrorCode.VALIDATION_INVALID,'body')
    return value


def reply_projection(reply):
    return dict(id=reply.pk,body=reply.body,status=reply.status,created_at=reply.created_at)


def project(row,user=None,staff=False):
    """Anonymous public buyer label; order IDs are private to the author and never needed by sellers/moderators."""
    reply=SellerReviewReply.objects.filter(review=row).first()
    can_see_reply=reply and (reply.status=='PUBLISHED' or staff or (user is not None and reply.actor_id==user.pk))
    return dict(id=row.pk,store_id=row.store_id,order_id=row.entitlement.placement_id if user is not None and row.author_id==user.pk else None,
        buyer_label='Verified buyer',verified_purchase=True,source='RECEIPT_CONFIRMED_ORDER',
        stars=None if row.status=='WITHDRAWN' else row.stars,body=row.body,status=row.status,revision=row.revision,
        reply=reply_projection(reply) if can_see_reply else None,created_at=row.created_at,updated_at=row.updated_at)


def page(rows,projector,first=None,before_id=None):
    size=config()['page_size'] if first is None else first
    if type(size) is not int or not 1<=size<=config()['page_size']:raise DomainError(ErrorCode.VALIDATION_INVALID,'first')
    if before_id is not None:rows=rows.filter(pk__lt=identifier(before_id,'beforeId'))
    items=list(rows.select_related('entitlement').order_by('-id')[:size+1]);batch=items[:size]
    return dict(items=[projector(item) for item in batch],has_next_page=len(items)>size,end_id=batch[-1].pk if batch else None)


def public_store(slug):
    gate()
    if not isinstance(slug,str) or not 1<=len(slug)<=180:raise DomainError(ErrorCode.VALIDATION_INVALID,'storeSlug')
    store=stores().filter(slug=slug).first()
    if store is None:raise DomainError(ErrorCode.NOT_FOUND,'storeSlug')
    return store


def listing(request,store_slug,**values):
    store=public_store(store_slug)
    return page(published().filter(store=store),project,**values)


def reputation(request,store_slug):
    store=public_store(store_slug);rows=published().filter(store=store)
    counts={item['stars']:item['n'] for item in rows.values('stars').annotate(n=Count('id'))}
    count=sum(counts.values());total=sum(star*n for star,n in counts.items())
    return dict(store_id=store.pk,review_count=count,average_stars=(Decimal(total)/count).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP) if count else None,
        distribution=[dict(stars=star,count=counts.get(star,0)) for star in range(1,6)],source='PUBLISHED_RECEIPT_CONFIRMED_REVIEWS')


def mine(request,**values):
    user=actor(request)
    return page(SellerReview.objects.filter(author=user),lambda row:project(row,user),**values)


def seller(request,**values):
    user=actor(request)
    store=stores().filter(owner=user).first()
    if user.role not in ('SELLER','ADMIN') or store is None:raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    return page(published().filter(store=store),lambda row:project(row,user),**values)


def queue(request,status='PENDING',**values):
    user=actor(request,staff=True)
    if status not in ('PENDING','PUBLISHED','HIDDEN','WITHDRAWN'):raise DomainError(ErrorCode.VALIDATION_INVALID,'status')
    # A pending child response must remain discoverable even when the parent is already published.
    from django.db.models import Q
    rows=SellerReview.objects.filter(Q(status=status)|Q(seller_reply__status=status)).distinct()
    return page(rows,lambda row:project(row,user,True),**values)


def reviewable(request,order_id):
    user=actor(request);orders.history_gate()
    order=orders.owned(request,id=order_id)
    from apps.commerce.shop_receipts import receipt_for
    if order.state not in orders.CREATED:return []
    return [dict(store_id=item.store_id,store_name=item.store.name,already_reviewed=SellerReview.objects.filter(entitlement=item).exists())
        for item in OrderSellerEntitlement.objects.select_related('store').filter(placement=order).exclude(seller=user)
        if receipt_for(order,item.store_id,user.pk) and item.store.owner_id==item.seller_id and stores().filter(pk=item.store_id).exists()]


def event(row,user,ref,hashed,kind,reason=''):
    SellerReviewEvent.objects.create(review=row,actor=user,client_reference=ref,digest=hashed,kind=kind,reason=reason,revision=row.revision)


def revision(row,expected):
    if type(expected) is not int or expected<1:raise DomainError(ErrorCode.VALIDATION_INVALID,'expectedRevision')
    if row.revision!=expected:raise DomainError(ErrorCode.CONFLICT,'expectedRevision')


def budget(row):
    if row.revision>=config()['max_updates']:raise DomainError(ErrorCode.REVIEW_UPDATE_LIMIT)


def replay(user,ref,hashed):
    previous=SellerReviewEvent.objects.filter(actor=user,client_reference=ref).select_related('review__entitlement').first()
    if previous and previous.digest!=hashed:raise DomainError(ErrorCode.CONFLICT,'clientReference')
    return previous


@transaction.atomic
def create(request,order_id,store_id,client_reference,stars,body=''):
    """Require proven historical store mapping and an explicit native-fulfilled buyer receipt; no implicit tracking."""
    user=actor(request,lock=True);orders.history_gate();ref=reference(client_reference)
    order_id=identifier(order_id,'orderId');store_id=identifier(store_id,'storeId');content=normalize_body(body)
    if type(stars) is not int or not 1<=stars<=5:raise DomainError(ErrorCode.VALIDATION_INVALID,'stars')
    hashed=digest(['review',order_id,store_id,stars,content])
    previous=replay(user,ref,hashed)
    if previous:return project(previous.review,user),False
    order=OrderPlacement.objects.select_for_update().filter(pk=order_id,user=user,state__in=orders.CREATED).first()
    if order is None:raise DomainError(ErrorCode.NOT_FOUND,'orderId')
    entitlement=OrderSellerEntitlement.objects.select_related('store').filter(placement=order,store_id=store_id).first()
    from apps.commerce.shop_receipts import receipt_for
    if (entitlement is None or entitlement.seller_id==user.pk or entitlement.store.owner_id!=entitlement.seller_id
        or not receipt_for(order,store_id,user.pk) or not stores().filter(pk=store_id).exists()):
        raise DomainError(ErrorCode.REVIEW_INELIGIBLE)
    if SellerReview.objects.filter(entitlement=entitlement).exists():raise DomainError(ErrorCode.CONFLICT,'orderId')
    row=SellerReview.objects.create(entitlement=entitlement,author=user,store_id=store_id,client_reference=ref,digest=hashed,stars=stars,body=content)
    event(row,user,ref,hashed,'SUBMITTED');return project(row,user),True


@transaction.atomic
def reply(request,id,client_reference,expected_revision,body):
    """Only the current active seller may author one moderated response to a published transaction review."""
    user=actor(request,lock=True);ref=reference(client_reference);content=normalize_body(body,True)
    hashed=digest(['reply',identifier(id),content])
    row=SellerReview.objects.select_for_update().select_related('store').filter(pk=identifier(id)).first()
    if row is None:raise DomainError(ErrorCode.NOT_FOUND,'id')
    if user.role not in ('SELLER','ADMIN') or row.store.owner_id!=user.pk or not stores().filter(pk=row.store_id).exists():raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    previous=replay(user,ref,hashed)
    if previous:return project(previous.review,user),False
    revision(row,expected_revision)
    if row.status!='PUBLISHED' or row.author_id==user.pk:raise DomainError(ErrorCode.REVIEW_STATE)
    if SellerReviewReply.objects.filter(review=row).exists():raise DomainError(ErrorCode.CONFLICT,'id')
    budget(row)
    SellerReviewReply.objects.create(review=row,actor=user,client_reference=ref,digest=hashed,body=content)
    row.revision+=1;row.save(update_fields=['revision','updated_at']);event(row,user,ref,hashed,'REPLY_SUBMITTED')
    return project(row,user),True


@transaction.atomic
def moderate(request,id,client_reference,expected_revision,target,status,reason):
    """Permission-separated publication; never let the author/seller approve their own content."""
    user=actor(request,lock=True,staff=True);ref=reference(client_reference)
    if target not in ('REVIEW','REPLY') or status not in ('PUBLISHED','HIDDEN') or reason not in REASONS:
        raise DomainError(ErrorCode.VALIDATION_INVALID,'status')
    if status=='PUBLISHED' and reason!='CONTENT_APPROVED' or status=='HIDDEN' and reason=='CONTENT_APPROVED':raise DomainError(ErrorCode.VALIDATION_INVALID,'reason')
    hashed=digest(['moderate',identifier(id),target,status,reason]);previous=replay(user,ref,hashed)
    if previous:return project(previous.review,user,True),False
    row=SellerReview.objects.select_for_update().select_related('store').filter(pk=identifier(id)).first()
    if row is None:raise DomainError(ErrorCode.NOT_FOUND,'id')
    if user.pk in (row.author_id,row.store.owner_id,row.entitlement.seller_id):raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    revision(row,expected_revision);budget(row)
    if row.status=='WITHDRAWN':raise DomainError(ErrorCode.REVIEW_STATE)
    if target=='REVIEW':
        if row.status==status:raise DomainError(ErrorCode.REVIEW_STATE)
        row.status=status
    else:
        response=SellerReviewReply.objects.select_for_update().filter(review=row).first()
        if response is None:raise DomainError(ErrorCode.NOT_FOUND,'reply')
        if response.status in ('WITHDRAWN',status) or row.status!='PUBLISHED':raise DomainError(ErrorCode.REVIEW_STATE)
        response.status=status;response.save(update_fields=['status'])
    row.revision+=1;row.save(update_fields=['status','revision','updated_at']);event(row,user,ref,hashed,target+'_'+status,reason)
    return project(row,user,True),True


@transaction.atomic
def withdraw(request,id,client_reference,expected_revision):
    """Redact author text and seller reply; irreversible through this API and excluded from all public statistics."""
    user=actor(request,lock=True);ref=reference(client_reference);id=identifier(id)
    hashed=digest(['withdraw',id]);previous=replay(user,ref,hashed)
    if previous:return project(previous.review,user),False
    row=SellerReview.objects.select_for_update().filter(pk=id,author=user).first()
    if row is None:raise DomainError(ErrorCode.NOT_FOUND,'id')
    revision(row,expected_revision)
    if row.status=='WITHDRAWN':raise DomainError(ErrorCode.REVIEW_STATE)
    row.body='';row.status='WITHDRAWN';row.revision+=1;row.save(update_fields=['body','status','revision','updated_at'])
    SellerReviewReply.objects.filter(review=row).update(body='',status='WITHDRAWN')
    event(row,user,ref,hashed,'WITHDRAWN');return project(row,user),True
