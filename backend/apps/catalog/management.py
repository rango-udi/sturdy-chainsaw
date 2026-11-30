# SPDX-License-Identifier: AGPL-3.0-only
"""Seller-scoped product management with local ownership and resumable Saleor writes."""
import base64
import binascii
import json
from io import BytesIO
from html import escape
from decimal import Decimal, InvalidOperation
from PIL import Image
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import transaction, IntegrityError
from django.utils.text import slugify
from django.utils import timezone
from apps.accounts.services import require_user
from apps.core.errors import DomainError, ErrorCode
from apps.stores.models import Store
from .models import ManagedProduct
from .admin_client import admin_query, mutation

from .presets import KINDS, CONDITIONS, LANGUAGES

PRODUCT_LOOKUP = 'query($ref:String!){product(externalReference:$ref){id variants{id sku externalReference}}}'


def platform_admin(user):
    """A platform role alone never substitutes for the dedicated Django permission."""
    return user.role == 'ADMIN' and user.has_perm('catalog.manage_all_products')


def require_admin(request):
    """Return a permitted active platform admin or fail before calling Saleor."""
    user = require_user(request)
    if not platform_admin(user):
        raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    return user


def scoped_product(user, product_id, lock=False):
    """Resolve only owned records for sellers; hide foreign records as NOT_FOUND."""
    rows = ManagedProduct.objects.select_related('store')
    if lock:
        rows = rows.select_for_update()
    if not platform_admin(user):
        if user.role != 'SELLER':
            raise DomainError(ErrorCode.AUTH_FORBIDDEN)
        rows = rows.filter(store__owner=user, store__is_suspended=False, store__is_active=True)
    product = rows.filter(pk=product_id).first()
    if product is None:
        raise DomainError(ErrorCode.NOT_FOUND, 'id')
    from apps.stores.models import StoreClosure
    if StoreClosure.objects.filter(store_id=product.store_id).exists():
        raise DomainError(ErrorCode.CONFLICT, 'storeId')
    if lock:
        ensure_auction_product_removable(product)
    if product.sync_status == 'IMPORTING':
        raise DomainError(ErrorCode.CONFLICT, 'syncStatus', message='This product is still being prepared. Please try again after the import finishes.')
    return product


def validate_values(values, creating=False):
    """Validate bounded optional fields and explicit presets before persisting intent."""
    policy = settings.POLICY['products']
    if not values:
        raise DomainError(ErrorCode.VALIDATION_REQUIRED,'input')
    if any(value is None and key != 'low_stock_threshold' for key,value in values.items()):
        raise DomainError(ErrorCode.VALIDATION_INVALID, next(key for key,value in values.items() if value is None and key != 'low_stock_threshold'))
    threshold = values.get('low_stock_threshold')
    if threshold is not None and (type(threshold) is not int or not 1 <= threshold <= 1000000):
        raise DomainError(ErrorCode.VALIDATION_INVALID, 'lowStockThreshold')
    if creating:
        for key in ('name', 'product_type_id', 'sku', 'price'):
            if key not in values or values[key] == '':
                raise DomainError(ErrorCode.VALIDATION_REQUIRED, key)
    for key, max_length in (('name', policy['name_max_length']), ('description', policy['description_max_length']),
                            ('sku', 255), ('slug', 255), ('product_type_id', 255), ('category_id', 255)):
        if key in values and (len(values[key]) > max_length or (key in ('name','sku','product_type_id','slug') and not values[key].strip())):
            raise DomainError(ErrorCode.VALIDATION_INVALID, key)
    for key, presets in (('kind', KINDS), ('condition', CONDITIONS), ('language', LANGUAGES)):
        if key in values and values[key] not in presets:
            raise DomainError(ErrorCode.VALIDATION_INVALID, key)
    if 'tags' in values and (len(values['tags']) > policy['max_tags'] or any(not isinstance(tag,str) or not tag.strip() or len(tag) > policy['tag_max_length'] for tag in values['tags'])):
        raise DomainError(ErrorCode.VALIDATION_INVALID, 'tags')
    if 'price' in values:
        try:
            amount = Decimal(values['price'])
            if not amount.is_finite() or amount < 0:
                raise ValueError('Invalid price')
            values['price'] = amount
        except (InvalidOperation, ValueError, TypeError):
            raise DomainError(ErrorCode.VALIDATION_INVALID, 'price') from None


def save_intent(request, store_id, values, product_id=None, expected_revision=None):
    """Create/patch desired state locally. Synchronization is a separate recoverable step.

    Args:
        request: Required active owner/admin session.
        store_id: Required only on creation; ownership cannot be reassigned here.
        values: Explicit patch fields; omitted fields remain unchanged; null rejected.
        product_id: Optional local UUID; omitted creates a draft.
        expected_revision: Required for a patch, preventing silent lost updates.
    """
    user = require_user(request)
    if user.role != 'SELLER' and not platform_admin(user):
        raise DomainError(ErrorCode.AUTH_FORBIDDEN)
    validate_values(values, creating=product_id is None)
    with transaction.atomic():
        if product_id is None:
            if store_id is None:
                raise DomainError(ErrorCode.VALIDATION_REQUIRED,'storeId')
            stores = Store.objects.filter(pk=store_id, is_active=True, is_suspended=False)
            if not platform_admin(user):
                stores = stores.filter(owner=user)
            store = stores.select_for_update().first()
            if store is None:
                raise DomainError(ErrorCode.NOT_FOUND, 'storeId')
            product = ManagedProduct(store=store, created_by=user, updated_by=user,
                kind=settings.POLICY['products']['default_kind'], condition=settings.POLICY['products']['default_condition'],
                language=settings.POLICY['products']['default_language'])
            values.setdefault('slug', slugify(values['name'])[:240] + '-' + product.id.hex[:12])
        else:
            product = scoped_product(user, product_id, lock=True)
            if expected_revision is None:
                raise DomainError(ErrorCode.VALIDATION_REQUIRED, 'expectedRevision')
            if product.revision != expected_revision:
                raise DomainError(ErrorCode.CONFLICT, 'expectedRevision')
            if product.sync_status == 'DELETED':
                raise DomainError(ErrorCode.NOT_FOUND, 'id')
            if 'product_type_id' in values and values['product_type_id'] != product.product_type_id:
                raise DomainError(ErrorCode.VALIDATION_INVALID, 'productTypeId')
            product.revision += 1
            if not platform_admin(user) and settings.POLICY['products']['seller_publication'] == 'APPROVAL_REQUIRED':
                product.desired_published = False
        if values.get('desired_published') and not platform_admin(user) and settings.POLICY['products']['seller_publication'] != 'DIRECT':
            raise DomainError(ErrorCode.AUTH_FORBIDDEN, 'desiredPublished')
        for key, value in values.items():
            setattr(product, key, value)
        product.updated_by = user
        product.sync_status = 'PENDING'
        try:
            product.full_clean()
            product.save()
        except (ValidationError, IntegrityError):
            raise DomainError(ErrorCode.VALIDATION_INVALID, 'input') from None
    return product


def synchronize(request, product_id, expected_revision):
    """Synchronize one owned desired revision without retrying failed remote mutations.

    Local intent remains persisted after failure; an explicit repeated sync first
    resolves the stable externalReference, preventing blind duplicate creation.
    Remote side effects cannot be rolled back by a Django transaction.
    """
    user = require_user(request)
    authorized = False
    try:
        with transaction.atomic():
            product = scoped_product(user, product_id, lock=True)
            if product.revision != expected_revision:
                raise DomainError(ErrorCode.CONFLICT, 'expectedRevision')
            if product.sync_status == 'DELETED':
                raise DomainError(ErrorCode.NOT_FOUND, 'id')
            authorized = True
            ref = 'cxtra-listing-' + str(product.id)
            if product.saleor_id:
                node = admin_query('query($id:ID!){product(id:$id){id variants{id sku externalReference}}}', {'id':product.saleor_id}).get('product')
                if node is None:
                    raise DomainError(ErrorCode.NOT_FOUND, 'saleorId')
            else:
                node = admin_query(PRODUCT_LOOKUP, {'ref':ref}).get('product')
            metadata = [{'key':'cxtra.store_id','value':str(product.store_id)}, {'key':'cxtra.kind','value':product.kind},
                        {'key':'cxtra.condition','value':product.condition}, {'key':'cxtra.language','value':product.language},
                        {'key':'cxtra.tags','value':json.dumps(product.tags)}]
            channel = admin_query('query($slug:String!){channel(slug:$slug){id currencyCode isActive}}',{'slug':settings.SALEOR_CHANNEL}).get('channel')
            if not channel or not channel['isActive']:
                raise DomainError(ErrorCode.CART_CHANNEL_UNAVAILABLE)
            if product.expected_currency and channel.get('currencyCode')!=product.expected_currency:
                raise DomainError(ErrorCode.CATALOG_CURRENCY_MISMATCH,'expectedCurrency')
            if node is not None and not product.desired_published:
                mutation('productChannelListingUpdate','ProductChannelListingUpdateInput', {'updateChannels':[{'channelId':channel['id'],'isPublished':False,'visibleInListings':False,'isAvailableForPurchase':False}]},'product{id}',identity=node['id'])
            fields = {'name':product.name,'slug':product.slug,'description':json.dumps({'blocks':[{'type':'paragraph','data':{'text':escape(product.description)}}]}) if product.description else json.dumps({'blocks':[]}),
                      'category':product.category_id or None, 'metadata':metadata}
            if node is None:
                node = mutation('productCreate','ProductCreateInput', {**fields, 'productType':product.product_type_id,
                    'externalReference':ref}, 'product{id variants{id sku externalReference}}')['product']
            else:
                mutation('productUpdate','ProductInput', fields,'product{id}',identity=node['id'])
            product.saleor_id = node['id']
            variants = node['variants'] or []
            if product.variant_id:
                variant = next((item for item in variants if item['id'] == product.variant_id), None)
                if variant is None:
                    raise DomainError(ErrorCode.CONFLICT, 'variantId')
                mutation('productVariantUpdate','ProductVariantInput', {'sku':product.sku,'name':product.name},'productVariant{id}',identity=variant['id'])
            else:
                variant = next((item for item in variants if item.get('externalReference') == 'cxtra-listing-variant-'+str(product.id)), None) or next((item for item in variants if item['sku'] == product.sku), None)
                if variant is None:
                    variant = mutation('productVariantCreate','ProductVariantCreateInput', {'product':node['id'],'sku':product.sku,
                        'name':product.name,'externalReference':'cxtra-listing-variant-'+str(product.id),'attributes':[], 'trackInventory':settings.POLICY['products']['track_inventory']}, 'productVariant{id}')['productVariant']
            if variant.get('sku') and variant['sku'] != product.sku:
                mutation('productVariantUpdate','ProductVariantInput',{'sku':product.sku,'name':product.name},'productVariant{id}',identity=variant['id'])
            product.variant_id = variant['id']
            mutation('productChannelListingUpdate','ProductChannelListingUpdateInput', {'updateChannels':[{'channelId':channel['id'],'addVariants':[variant['id']]}]},'product{id}',identity=node['id'])
            mutation('productVariantChannelListingUpdate','[ProductVariantChannelListingAddInput!]', [{'channelId':channel['id'],'price':str(product.price)}],'variant{id}',identity=variant['id'])
            mutation('productChannelListingUpdate','ProductChannelListingUpdateInput', {'updateChannels':[{'channelId':channel['id'],
                'isPublished':product.desired_published,'visibleInListings':product.desired_published,
                'isAvailableForPurchase':product.desired_published}]},'product{id}',identity=node['id'])
            product.sync_status = 'READY'
            product.save(update_fields=['saleor_id','variant_id','sync_status','updated_at'])
            return product
    except DomainError:
        # Record a failure only after the lock transaction exits; desired state is retained.
        if authorized:
            ManagedProduct.objects.filter(pk=product_id, revision=expected_revision).exclude(sync_status='DELETED').update(sync_status='FAILED',updated_at=timezone.now())
        raise


def ensure_auction_product_removable(product, for_deletion=False):
    """Check marketplace obligations while the managed product row is locked."""
    from django.db.models import Q
    from apps.auctions.models import MarketplaceAuction,MarketplaceOrderBinding

    if for_deletion and MarketplaceOrderBinding.objects.filter(offer__auction__product=product,active=True,
            placement__wallet_payments__status__in=['RESERVED','HELD']).exists():
        raise DomainError(ErrorCode.CONFLICT,'productId',message='This product is still required by an unresolved auction order.')
    credit_auctions = MarketplaceAuction.objects.filter(product=product).exclude(
        credit_policy=MarketplaceAuction.CreditPolicy.SIMULATED,
    )
    if credit_auctions.filter(
        Q(status__in=['RESERVING', 'OPEN', 'AWAITING_PAYMENT', 'SCO_READY', 'SCO_OFFERED'])
        | Q(auctioncredithold__amount__gt=0),
    ).exists():
        raise DomainError(ErrorCode.CONFLICT, 'productId', message='This product has an unresolved auction obligation.')


def delete_product(request, product_id, expected_revision):
    """Delete an owned upstream product, retaining a local tombstone for audit."""
    user = require_user(request)
    with transaction.atomic():
        product = scoped_product(user, product_id, lock=True)
        if product.revision != expected_revision:
            raise DomainError(ErrorCode.CONFLICT, 'expectedRevision')
        if product.sync_status == 'DELETED':
            return product
        ensure_auction_product_removable(product, for_deletion=True)
        if product.saleor_id:
            delete_upstream(product.saleor_id)
        else:
            node = admin_query(PRODUCT_LOOKUP, {'ref':'cxtra-listing-'+str(product.id)}).get('product')
            if node:
                delete_upstream(node['id'])
        from .product_assets import detach
        detach(product)
        product.sync_status = 'DELETED'
        product.desired_published = False
        product.revision += 1
        product.updated_by = user
        product.save()
        return product


def delete_upstream(saleor_id):
    """Delete a Saleor product by internal identity, safely handling an absent resource."""
    data = admin_query('mutation($id:ID!){productDelete(id:$id){errors{code field}}}', {'id':saleor_id})
    try:
        errors = data['productDelete']['errors']
        if not isinstance(errors,list):
            raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
        if errors and errors[0]['code'] != 'NOT_FOUND':
            raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
    except (KeyError, TypeError):
        raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE) from None


def admin_edit(request, saleor_id, values, expected_revision=None):
    """Edit public information/publication across Saleor, including unassigned products.

    For linked products expectedRevision is mandatory. Only name, description and
    desired_published are accepted by the public schema; no owner/token input.
    """
    user = require_admin(request)
    validate_values(values)
    with transaction.atomic():
        linked = ManagedProduct.objects.select_for_update().filter(saleor_id=saleor_id).first()
        if linked and linked.sync_status == 'IMPORTING':
            raise DomainError(ErrorCode.CONFLICT, 'syncStatus', message='This product is still being prepared. Please try again after the import finishes.')
        if linked and linked.revision != expected_revision:
            raise DomainError(ErrorCode.CONFLICT, 'expectedRevision')
        fields = {key: value for key,value in values.items() if key == 'name'}
        if 'description' in values:
            fields['description'] = json.dumps({'blocks':[{'type':'paragraph','data':{'text':escape(values['description'])}}]})
        if fields:
            mutation('productUpdate','ProductInput',fields,'product{id}',identity=saleor_id)
        if 'desired_published' in values:
            channel = admin_query('query($slug:String!){channel(slug:$slug){id}}',{'slug':settings.SALEOR_CHANNEL}).get('channel')
            if not channel:
                raise DomainError(ErrorCode.CART_CHANNEL_UNAVAILABLE)
            flag = values['desired_published']
            mutation('productChannelListingUpdate','ProductChannelListingUpdateInput', {'updateChannels':[{'channelId':channel['id'],
                'isPublished':flag,'visibleInListings':flag,'isAvailableForPurchase':flag}]},'product{id}',identity=saleor_id)
        if linked:
            for key,value in values.items():
                setattr(linked,key,value)
            linked.revision += 1
            linked.updated_by = user
            linked.save()
    return True


def admin_delete(request, saleor_id, expected_revision=None):
    """Delete any platform product; preserve linked ownership records as tombstones."""
    user = require_admin(request)
    with transaction.atomic():
        linked = ManagedProduct.objects.select_for_update().filter(saleor_id=saleor_id).first()
        if linked and linked.sync_status == 'IMPORTING':
            raise DomainError(ErrorCode.CONFLICT, 'syncStatus', message='This product is still being prepared. Please try again after the import finishes.')
        if linked and linked.revision != expected_revision:
            raise DomainError(ErrorCode.CONFLICT, 'expectedRevision')
        if linked:
            ensure_auction_product_removable(linked, for_deletion=True)
        delete_upstream(saleor_id)
        if linked:
            from .product_assets import detach
            detach(linked)
            linked.sync_status = 'DELETED'
            linked.desired_published = False
            linked.revision += 1
            linked.updated_by = user
            linked.save()
    return True


def set_stock(request, product_id, warehouse_id, quantity, expected_revision):
    """Set absolute stock for the owned variant in an allowed warehouse and enable tracking."""
    user = require_user(request)
    allowed = [value.strip() for value in settings.POLICY['products']['warehouse_ids'].split(',') if value.strip()]
    if not warehouse_id or len(warehouse_id) > 255 or type(quantity) is not int or not 0 <= quantity <= settings.POLICY['products']['max_stock']:
        raise DomainError(ErrorCode.VALIDATION_INVALID,'quantity')
    if not platform_admin(user) and warehouse_id not in allowed:
        raise DomainError(ErrorCode.AUTH_FORBIDDEN,'warehouseId')
    with transaction.atomic():
        product = scoped_product(user, product_id, lock=True)
        if product.revision != expected_revision:
            raise DomainError(ErrorCode.CONFLICT,'expectedRevision')
        if product.sync_status != 'READY' or not product.variant_id:
            raise DomainError(ErrorCode.CONFLICT,'syncStatus')
        mutation('productVariantUpdate','ProductVariantInput',{'trackInventory':True},'productVariant{id}',identity=product.variant_id)
        data = admin_query('mutation($id:ID!,$stocks:[StockInput!]!){productVariantStocksUpdate(variantId:$id,stocks:$stocks){errors{code field}}}',
                           {'id':product.variant_id,'stocks':[{'warehouse':warehouse_id,'quantity':quantity}]})
        if (data.get('productVariantStocksUpdate') or {}).get('errors') != []:
            raise DomainError(ErrorCode.VALIDATION_INVALID,'warehouseId')
        product.revision += 1
        product.updated_by = user
        product.save(update_fields=['revision','updated_by','updated_at'])
    return product


def reassign(request, product_id, store_id, expected_revision):
    """Explicit admin-only ownership transfer; never infer ownership from Saleor metadata."""
    user = require_admin(request)
    with transaction.atomic():
        product = scoped_product(user, product_id, lock=True)
        if product.revision != expected_revision or product.sync_status == 'DELETED':
            raise DomainError(ErrorCode.CONFLICT,'expectedRevision')
        store = Store.objects.select_for_update().filter(pk=store_id,is_active=True,is_suspended=False,owner__is_active=True).first()
        if store is None:
            raise DomainError(ErrorCode.NOT_FOUND,'storeId')
        product.store = store
        product.desired_published = False
        product.revision += 1
        product.sync_status = 'PENDING'
        product.updated_by = user
        product.save()
    return product


def media_for(request, product_id):
    """Read only the caller's owned product gallery, including private drafts."""
    product = scoped_product(require_user(request), product_id)
    from .product_assets import gallery
    if not product.saleor_id:
        return gallery(product)
    data = admin_query('query($id:ID!){product(id:$id){media{id url alt}}}',{'id':product.saleor_id})
    try:
        return data['product']['media'] + gallery(product)
    except (KeyError,TypeError):
        raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE) from None


UNCERTAIN_MEDIA_ERRORS = (ErrorCode.UPSTREAM_NETWORK, ErrorCode.PROVIDER_UNAVAILABLE)


def seller_media_approval_channel(user):
    """Resolve the approval channel before any write can have an uncertain outcome."""
    if platform_admin(user) or settings.POLICY['products']['seller_publication'] != 'APPROVAL_REQUIRED':
        return None
    data = admin_query(
        'query($slug:String!){channel(slug:$slug){id}}',
        {'slug': settings.SALEOR_CHANNEL},
    )
    channel = data.get('channel')
    if not isinstance(channel, dict) or not channel.get('id'):
        raise DomainError(ErrorCode.CART_CHANNEL_UNAVAILABLE)
    return channel['id']


def hide_for_seller_edit(product, channel_id):
    """Record an unpublished recovery target even when Saleor's outcome is unknown."""
    try:
        result = mutation(
            'productChannelListingUpdate', 'ProductChannelListingUpdateInput',
            {'updateChannels': [{
                'channelId': channel_id,
                'isPublished': False,
                'visibleInListings': False,
                'isAvailableForPurchase': False,
            }]},
            'product{id}', identity=product.saleor_id,
        )
        acknowledged = result.get('product')
        if not isinstance(acknowledged, dict) or acknowledged.get('id') != product.saleor_id:
            raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
    except DomainError as error:
        if error.code in UNCERTAIN_MEDIA_ERRORS:
            product.desired_published = False
        raise
    product.desired_published = False


def upload_image(request, product_id, expected_revision, image_base64, alt=''):
    """Upload a bounded JPEG/PNG to Saleor; no arbitrary URL fetching or local file paths."""
    user = require_user(request)
    limit = settings.POLICY['products']['image_max_bytes']
    if len(image_base64) > ((limit+2)//3)*4 or alt is None or len(alt)>255:
        raise DomainError(ErrorCode.VALIDATION_INVALID,'imageBase64')
    try:
        image = base64.b64decode(image_base64,validate=True)
        if not image or len(image) > limit:
            raise ValueError('Invalid image byte length')
        with Image.open(BytesIO(image), formats=('JPEG', 'PNG')) as source:
            if source.width * source.height > 16_000_000 or getattr(source, 'n_frames', 1) != 1:
                raise ValueError('Image exceeds the bounds for a still image')
            source.load()
    except (ValueError, binascii.Error, OSError, EOFError, SyntaxError, Image.DecompressionBombError):
        raise DomainError(ErrorCode.VALIDATION_INVALID, 'imageBase64') from None
    return edit_product_media(request, user, product_id, expected_revision, image=image, alt=alt)


def delete_image(request, product_id, expected_revision, media_id):
    """Delete only a gallery item confirmed to belong to the owned product."""
    import uuid
    from .models import ProductAssetReference
    from .product_assets import change
    try:
        local_id = uuid.UUID(str(media_id))
    except (ValueError, TypeError, AttributeError):
        local_id = None
    if local_id and ProductAssetReference.objects.filter(product_id=product_id, asset_id=local_id).exists():
        change(request, product_id, expected_revision, uuid.uuid4(), 'REMOVE', asset_id=media_id)
        return scoped_product(require_user(request), product_id)
    return edit_product_media(request, require_user(request), product_id, expected_revision, media_id=media_id)


def edit_product_media(request, user, product_id, expected_revision, *, image=None, alt='', media_id=None):
    """Keep confirmed publication changes even if the following media write fails."""
    failure = None
    with transaction.atomic():
        product = scoped_product(user, product_id, lock=True)
        if product.revision != expected_revision or product.sync_status != 'READY' or not product.saleor_id:
            raise DomainError(ErrorCode.CONFLICT, 'expectedRevision')

        media = media_for(request, product_id)
        if image is not None:
            if len(media) >= settings.POLICY['products']['max_images']:
                raise DomainError(ErrorCode.VALIDATION_INVALID, 'imageBase64')
        elif media_id not in {item['id'] for item in media}:
            raise DomainError(ErrorCode.NOT_FOUND, 'mediaId')

        channel_id = seller_media_approval_channel(user)
        was_published = product.desired_published
        try:
            if channel_id is not None:
                hide_for_seller_edit(product, channel_id)
            if image is not None:
                uploaded = mutation(
                    'productMediaCreate', 'ProductMediaCreateInput',
                    {'product': product.saleor_id, 'image': None, 'alt': alt},
                    'media{id}', image=image,
                )
                uploaded_media = uploaded.get('media')
                if not isinstance(uploaded_media, dict) or not uploaded_media.get('id'):
                    raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
            else:
                data = admin_query(
                    'mutation($id:ID!){productMediaDelete(id:$id){product{id} media{id} errors{code field}}}',
                    {'id': media_id},
                )
                result = data.get('productMediaDelete')
                if not isinstance(result, dict) or result.get('errors') != []:
                    raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
                deleted_media = result.get('media')
                affected_product = result.get('product')
                if (not isinstance(deleted_media, dict) or deleted_media.get('id') != media_id
                        or not isinstance(affected_product, dict) or affected_product.get('id') != product.saleor_id):
                    raise DomainError(ErrorCode.PROVIDER_UNAVAILABLE)
        except DomainError as error:
            failure = error
            if error.code in UNCERTAIN_MEDIA_ERRORS:
                product.sync_status = 'FAILED'

        if failure is None or product.desired_published != was_published or product.sync_status == 'FAILED':
            product.revision += 1
            product.updated_by = user
            product.save(update_fields=['revision', 'updated_by', 'desired_published', 'sync_status', 'updated_at'])

    if failure is not None:
        raise failure
    return product
