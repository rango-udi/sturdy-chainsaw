# SPDX-License-Identifier: AGPL-3.0-only
"""Multi-shop purchase conservation and independent actual receipt contracts."""
import copy
import uuid
from decimal import Decimal
from django.conf import settings
from django.utils import timezone
from django.test import TestCase
from graphql import parse, validate
from apps.accounts.models import User
from apps.catalog.models import ManagedProduct
from apps.core.errors import ErrorCode
from apps.fuzcake.models import Persona, Wallet, WalletEntry
from apps.stores.models import Store
from apps.commerce import orders, multi_shop as m, seller_delivery as delivery, shop_receipts
from apps.commerce import wallet_payments as w, order_governance as g
from apps.commerce.models import (OrderPlacement, OrderShopAllocation, OrderShopReceipt,
    OrderReceiptConfirmation, OrderSellerEntitlement, OrderFunds, WalletOrderPayment)
from .test_wallet_payments import WalletFixture, EXTRA_KEYS
from .test_orders import schema as pinned_schema


def money(amount):
    return {'net':{'amount':str(amount),'currency':'VND'},'gross':{'amount':str(amount),'currency':'VND'}}


class MultiShopFixture(WalletFixture):
    def setUp(self):
        super().setUp()
        policy=copy.deepcopy(settings.POLICY)
        for key in ('multi_shop','seller_delivery','order_governance'):policy[key]['enabled']=True
        policy['order_governance']['held_transfer_enabled']=True
        self.enterContext(self.settings(POLICY=policy))
        self.seller2=User.objects.create_user('second_shop','second@example.test',None,display_name='Second seller',role='SELLER')
        self.store2=Store.objects.create(owner=self.seller2,name='Second Editions',slug='second-editions')
        Persona.objects.create(index=162,user=self.seller2)
        wallet=Wallet.objects.create(user=self.seller2,balance=300)
        WalletEntry.objects.create(wallet=wallet,reference='opening-credit',amount=300)
        ManagedProduct.objects.create(store=self.store2,saleor_id='p2',variant_id='v2',name='Second album',slug='second-album',sku='SECOND',price=150,product_type_id='album',desired_published=True,sync_status='READY',created_by=self.seller2,updated_by=self.seller2)
        first=self.row['lines'][0];first.update(quantity=1,unitPrice=money(50),totalPrice=money(50))
        second=copy.deepcopy(first);second.update(id='private-line-two',unitPrice=money(150),totalPrice=money(150));second['variant'].update(id='v2',sku='SECOND');second['variant']['product'].update(id='p2',name='Second album')
        self.row.update(lines=[first,second],subtotalPrice=money(200),shippingPrice=money(20),totalPrice=money(220))
        self.payment['totalBalance']['amount']='-220'
        self.current_method=w.METHOD
        self.provider.side_effect=self.native_multi
        for actor in (self.seller,self.seller2):
            delivery.save(self.req(actor),'standard',dict(name='Standard',carrier_code='SWEETLEMON_DELIVERY',fee_payer='RECIPIENT',instructions='Pay carrier charges directly.',active=True),0)
            option=delivery.StoreDeliveryOption.objects.get(store__owner=actor)
            delivery.select(self.req(),option.pk,option.revision)

    def native_order(self,checkout_id):
        value=super().native_order(checkout_id)
        value['metadata']=[{'key':'cxtra.payment_method','value':self.current_method}]
        value['lines']=[dict(productName=line['variant']['product']['name'],variantName='Edition',productSku=line['variant']['sku'],quantity=line['quantity'],unitPrice=copy.deepcopy(line['unitPrice']),totalPrice=copy.deepcopy(line['totalPrice']),variant={'id':line['variant']['id'],'product':{'id':line['variant']['product']['id']}}) for line in self.row['lines']]
        return value

    def native_multi(self,document,variables):
        if document==orders.CREATE.replace('value:"COD"',f'value:"{self.current_method}"'):
            self.assertEqual(validate(pinned_schema(),parse(document)),[])
            if self.current_method==w.METHOD:
                self.buyer_wallet.refresh_from_db();self.assertEqual(self.buyer_wallet.held_balance,220)
                self.assertEqual(sum(WalletOrderPayment.objects.values_list('amount',flat=True)),220)
            result=self.native(orders.CREATE,variables)
            payload=(result.get('orderCreateFromCheckout') or {}).get('order')
            if payload:
                for key in EXTRA_KEYS:payload.pop(key,None)
            return result
        return self.native_wallet(document,variables)

    def purchase(self,method=w.METHOD,**changes):
        self.current_method=method
        quote=m.quote(self.req(),method)
        values=self.wallet_values(expected_total=Decimal(220)) if method==w.METHOD else dict(self.values(expected_total=Decimal(220)),payment_method=method)
        if method=='HELD_TRANSFER':values['terms_version']=orders.config()['terms_version']
        values.update(multi_shop_digest=quote['quote_digest'],multi_shop_accepted=True)
        values.update(changes)
        return orders.place(self.req(),**values)

    def allocations(self):return list(OrderShopAllocation.objects.order_by('store_id'))
    def payments(self):return list(WalletOrderPayment.objects.select_related('placement').order_by('store_id'))

    def delivered_shop(self,index=0):
        from apps.commerce import seller_orders as seller,demo_shipping
        from apps.commerce.models import DemoShipment
        order=OrderPlacement.objects.get()
        ent=list(OrderSellerEntitlement.objects.filter(placement=order).order_by('store_id'))[index]
        owner=(self.seller,self.seller2)[index]
        row=seller.refresh(self.req(owner),ent.pk,mode='MANUAL')
        for status in ('ACCEPTED','PACKING','READY_FOR_HANDOVER','HANDED_OVER'):
            values=dict(carrier='SWEETLEMON_DELIVERY',tracking_number='ACTUAL-'+str(index),handover_reference='Carrier collection '+str(index)) if status=='HANDED_OVER' else {}
            row,_=seller.advance(self.req(owner),ent.pk,uuid.uuid4(),row['revision'],row['snapshot_revision'],status,True,mode='MANUAL',**values)
        shipment=DemoShipment.objects.get(pk=row['shipment_id'])
        for status in ('IN_TRANSIT','OUT_FOR_DELIVERY','DELIVERED'):
            demo_shipping.update(self.req(self.admin),shipment.pk,uuid.uuid4(),shipment.revision,status,mode='MANUAL',operations_confirmed=True,evidence_reference=uuid.uuid4())
            shipment.refresh_from_db()
        return shipment

    def cancel_all(self):
        from apps.commerce import cancellations as c,cancellation_execution as execution
        from apps.commerce.models import OrderCancellationRequest
        from django.utils.dateparse import parse_datetime
        order=OrderPlacement.objects.get()
        row,_=c.open_request(self.req(),order.pk,uuid.uuid4(),parse_datetime(order.snapshot['updated_at']),'CHANGED_MIND','Cancel the whole purchase.')
        for owner in (self.seller,self.seller2):
            request=OrderCancellationRequest.objects.get(pk=row['id'])
            row,_=g.decide_cancellation(self.req(owner),request.pk,uuid.uuid4(),request.revision,True)
        request=OrderCancellationRequest.objects.get(pk=row['id'])
        row,_=c.review(self.req(self.admin),request.pk,uuid.uuid4(),request.revision,'AWAITING_NATIVE_CANCELLATION','All three parties agreed.')
        return execution.execute(self.req(self.admin),row['id'],uuid.uuid4(),row['revision'],row['native_updated_at'],'Execute the agreed whole-order cancellation.')

    def funds_action(self,index,action,user=None,**changes):
        row=list(OrderFunds.objects.order_by('allocation__store_id'))[index]
        values=dict(order_id=row.placement_id,allocation_id=row.allocation_id,client_reference=uuid.uuid4(),expected_revision=row.revision,action=action,operations_confirmed=True)
        if action not in ('BUYER_COMPLETE','SELLER_COMPLETE'):values.update(amount=row.amount,currency=row.currency,evidence_reference=uuid.uuid4())
        values.update(changes)
        return g.funds_action(self.req(user or self.admin),**values)



class MultiShopTests(MultiShopFixture,TestCase):
    def test_quote_has_exact_shares_and_no_native_capability(self):
        quote=m.quote(self.req(),w.METHOD)
        self.assertEqual([s['amount']['amount'] for s in quote['shops']],['55','165'])
        from django.core import signing
        payload=signing.loads(quote['quote_digest'],salt=m.SALT)
        self.assertEqual(set(payload),{'binding','expires'})
        self.assertNotIn(self.checkout_id,str(quote))
        self.assertFalse(OrderPlacement.objects.exists())

    def test_wallet_reserves_all_shares_before_one_create(self):
        self.purchase();self.assertEqual(self.create_count,1)
        self.assertEqual([p.status for p in self.payments()],['HELD','HELD'])
        self.assertEqual(sum(p.amount for p in self.payments()),220)
        self.assertEqual(self.balances(),(1000,220,200))
        self.assertEqual(len(m.purchases(self.req(),OrderPlacement.objects.get().pk)),2)
        self.assertEqual(len(m.purchases(self.req(self.seller2),OrderPlacement.objects.get().pk)),1)
        self.error(ErrorCode.NOT_FOUND,m.purchases,self.req(self.other),OrderPlacement.objects.get().pk)

    def test_quote_cannot_be_reused_after_price_change(self):
        quote=m.quote(self.req(),w.METHOD)
        self.row['lines'][0]['totalPrice']=money(49);self.row['lines'][1]['totalPrice']=money(151)
        self.error(ErrorCode.ORDER_SHOP_QUOTE_CHANGED,self.purchase,multi_shop_digest=quote['quote_digest'])
        self.assertFalse(WalletOrderPayment.objects.exists());self.assertEqual(self.create_count,0)

    def test_known_rejection_releases_all_reservations_without_debit(self):
        self.business_error='INSUFFICIENT_STOCK'
        self.purchase()
        self.assertEqual([p.status for p in self.payments()],['VOIDED','VOIDED'])
        self.assertEqual(self.balances(),(1000,0,200))
        self.assertEqual(WalletEntry.objects.count(),4)

    def test_lost_response_retains_all_and_read_only_recovery_does_not_create_twice(self):
        self.fail_after=True
        self.purchase();order=OrderPlacement.objects.get()
        self.assertEqual(order.state,'UNKNOWN');self.assertEqual(self.balances(),(1000,220,200))
        self.fail_after=False
        orders.reconcile(self.req(),order.client_reference)
        self.assertEqual(self.create_count,1)
        self.assertEqual([p.status for p in self.payments()],['HELD','HELD'])

    def test_independent_delivery_receipt_and_balanced_settlement(self):
        self.purchase();shipment=self.delivered_shop()
        first,second=self.payments()
        ent=OrderSellerEntitlement.objects.get(placement=first.placement,store=first.store)
        nonce=uuid.uuid4()
        row,changed=shop_receipts.confirm(self.req(),ent.pk,nonce,shipment.revision,True)
        self.assertTrue(changed);self.assertTrue(row['confirmed'])
        self.assertEqual(self.balances(),(945,165,255))
        self.assertEqual(Wallet.objects.get(user=self.seller2).balance,300)
        self.assertEqual([p.status for p in self.payments()],['RELEASED','HELD'])
        self.assertEqual(OrderShopReceipt.objects.count(),1);self.assertFalse(OrderReceiptConfirmation.objects.exists())
        self.assertFalse(shop_receipts.confirm(self.req(),ent.pk,nonce,shipment.revision,True)[1])
        self.assertEqual(self.balances(),(945,165,255))
        self.error(ErrorCode.ORDER_RECEIPT_NOT_READY,self.complete,second)
        self.delivered_shop(1);self.complete(self.payments()[1])
        self.assertEqual(self.balances(),(780,0,255));self.assertEqual(Wallet.objects.get(user=self.seller2).balance,465)
        self.assertEqual(sum(Wallet.objects.values_list('balance',flat=True)),1800)

    def test_held_transfer_allocates_without_wallet_entries(self):
        self.purchase('HELD_TRANSFER')
        self.assertFalse(WalletOrderPayment.objects.exists())
        self.assertEqual(list(OrderFunds.objects.order_by('allocation__store_id').values_list('amount',flat=True)),[55,165])
        self.error(ErrorCode.ORDER_SHOP_ALLOCATION_REQUIRED,g.funds,self.req(),OrderPlacement.objects.get().pk)
        self.assertEqual(len(g.funds_allocations(self.req(),OrderPlacement.objects.get().pk)),2)
        self.assertEqual(len(g.funds_allocations(self.req(self.seller),OrderPlacement.objects.get().pk)),1)

    def test_cod_allocates_without_fake_financial_records(self):
        self.purchase('COD')
        self.assertEqual(len(self.allocations()),2);self.assertFalse(OrderFunds.objects.exists());self.assertFalse(WalletOrderPayment.objects.exists())

    def test_missing_consent_never_creates_intent(self):
        self.error(ErrorCode.ORDER_SHOP_QUOTE_REQUIRED,self.purchase,multi_shop_accepted=False)
        self.assertEqual(self.create_count,0);self.assertFalse(OrderPlacement.objects.exists())

    def test_rounding_conserves_native_minor_units(self):
        self.assertEqual(m.apportion(Decimal('0.01'),{1:Decimal(1),2:Decimal(1)},2),{1:Decimal('0.01'),2:Decimal('0.00')})
        self.assertEqual(sum(m.apportion(Decimal(7),{1:Decimal(1),2:Decimal(2),3:Decimal(3)},0).values()),7)

    def test_shop_case_pauses_only_affected_wallet_share(self):
        self.purchase()
        ent=OrderSellerEntitlement.objects.get(store=self.store)
        g.open_complaint(self.req(),ent.pk,uuid.uuid4(),'DAMAGED','Please review this shop delivery.',True)
        first,second=self.payments()
        self.assertTrue(first.release_review_required);self.assertFalse(second.release_review_required)
        self.assertTrue(w.blocked(first.placement,self.store.pk));self.assertFalse(w.blocked(first.placement,self.store2.pk))
        self.delivered_shop(1);self.complete(self.payments()[1])
        self.assertEqual(Wallet.objects.get(user=self.seller2).balance,465)
        self.assertEqual(self.balances(),(835,55,200))

    def test_cancellation_refunds_each_original_share_once(self):
        self.purchase();self.cancel_all()
        for payment in self.payments():self.refund(payment)
        self.assertEqual([p.status for p in self.payments()],['REFUNDED','REFUNDED'])
        self.assertEqual(self.balances(),(1000,0,200));self.assertEqual(WalletEntry.objects.count(),4)
        self.assertEqual(self.cancel_calls,1)

    def test_native_same_total_price_transfer_blocks_preparation_and_settlement(self):
        self.purchase()
        native=self.native_orders[self.checkout_id]
        native['lines'][0]['totalPrice']=money(49);native['lines'][1]['totalPrice']=money(151)
        from apps.commerce import seller_orders
        ent=OrderSellerEntitlement.objects.get(store=self.store)
        self.error(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID,seller_orders.refresh,self.req(self.seller),ent.pk,mode='MANUAL')
        self.error(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID,self.complete,self.payments()[0])
        self.assertEqual(self.balances(),(1000,220,200))
        self.cancel_all()
        for payment in self.payments():self.refund(payment)
        self.assertEqual(self.balances(),(1000,0,200))

    def test_corrupt_slice_never_falls_back_to_legacy_money_rules(self):
        self.purchase();WalletOrderPayment.objects.filter(store=self.store2).update(amount=164)
        self.error(ErrorCode.ORDER_SHOP_ALLOCATION_INVALID,self.complete,self.payments()[0])
        self.assertEqual(self.balances(),(1000,220,200))

    def test_terms_are_immutable_after_first_purchase(self):
        self.purchase()
        from django.core import signing
        policy=copy.deepcopy(settings.POLICY);policy['multi_shop']['instructions']='Changed contract content without a version change.'
        order=OrderPlacement.objects.get()
        with self.settings(POLICY=policy):
            value=m.calculate(self.user,self.row,order.seller_snapshot,order.terms_snapshot['seller_delivery'],w.METHOD)
            token=signing.dumps(dict(binding=m.binding(self.user,self.row,value),expires=int(timezone.now().timestamp())+900),salt=m.SALT)
            self.error(ErrorCode.ORDER_SHOP_QUOTE_CHANGED,m.accept,self.user,self.row,order.seller_snapshot,order.terms_snapshot['seller_delivery'],w.METHOD,token,True)

    def test_cod_receipt_only_enables_actual_received_shop_reviews(self):
        self.purchase('COD');shipment=self.delivered_shop()
        ent=OrderSellerEntitlement.objects.get(store=self.store)
        shop_receipts.confirm(self.req(),ent.pk,uuid.uuid4(),shipment.revision,True)
        from apps.catalog import product_reviews as reviews
        eligible=reviews.eligibility(self.req(),ent.placement_id)
        self.assertEqual([i['product_id'] for i in eligible['items']],['p1'])
        row,_=reviews.create(self.req(),ent.placement_id,'p1',5,'Received and checked.',uuid.uuid4())
        from apps.fuzcake.models import ProductReview
        review=ProductReview.objects.get();self.assertIsNone(review.receipt_id);self.assertIsNotNone(review.shop_receipt_id)
        self.error(ErrorCode.REVIEW_INELIGIBLE,reviews.create,self.req(),ent.placement_id,'p2',5,'Not yet received.',uuid.uuid4())

    def test_held_transfer_scoped_custody_and_second_operator_disposition(self):
        self.purchase('HELD_TRANSFER')
        second_operator=User.objects.create_user('second_operator','custody@example.test',None,display_name='Custody reviewer',role='ADMIN',is_superuser=True)
        self.funds_action(0,'RECORD_HELD')
        first,second=list(OrderFunds.objects.order_by('allocation__store_id'))
        self.assertEqual((first.status,second.status),('HELD','AWAITING_PAYMENT'))
        self.error(ErrorCode.NOT_FOUND,self.funds_action,1,'SELLER_COMPLETE',self.seller)
        shipment=self.delivered_shop()
        ent=OrderSellerEntitlement.objects.get(store=self.store)
        shop_receipts.confirm(self.req(),ent.pk,uuid.uuid4(),shipment.revision,True)
        self.funds_action(0,'SELLER_COMPLETE',self.seller)
        self.funds_action(0,'AUTHORIZE_RELEASE')
        self.error(ErrorCode.AUTH_FORBIDDEN,self.funds_action,0,'RECORD_PAYOUT')
        self.funds_action(0,'RECORD_PAYOUT',second_operator)
        self.assertEqual(list(OrderFunds.objects.order_by('allocation__store_id').values_list('status',flat=True)),['PAID_OUT','AWAITING_PAYMENT'])
        self.assertEqual(WalletEntry.objects.count(),4)

    def test_creation_gate_off_preserves_existing_shop_disposition(self):
        self.purchase();shipment=self.delivered_shop()
        policy=copy.deepcopy(settings.POLICY);policy['multi_shop']['enabled']=False
        with self.settings(POLICY=policy):
            self.error(ErrorCode.FEATURE_DISABLED,m.quote,self.req(),w.METHOD)
            self.complete(self.payments()[0])
            self.assertEqual(len(m.purchases(self.req(),OrderPlacement.objects.get().pk)),2)
        self.assertEqual(self.balances(),(945,165,255))

    def test_graphql_quote_and_owner_progress_serialize_money_and_dates(self):
        from apps.core.schema import schema
        result=schema.execute('{myMultiShopQuote(paymentMethod:"FUZCAKE_WALLET"){expectedUpdatedAt expiresAt quoteDigest total{amount currency} shops{storeId amount{amount currency} nativeShipping{amount currency}}}}',context_value=self.req())
        self.assertIsNone(result.errors)
        self.assertEqual(sum(Decimal(str(r['amount']['amount'])) for r in result.data['myMultiShopQuote']['shops']),220)
        self.purchase()
        import json
        order=OrderPlacement.objects.get()
        placement=schema.execute('query($ref:UUID!){myOrderPlacement(clientReference:$ref){termsSnapshot}}',
            variable_values={'ref':str(order.client_reference)},context_value=self.req())
        self.assertIsNone(placement.errors)
        exposed=json.dumps(placement.data['myOrderPlacement']['termsSnapshot'])
        for key in ('seller_id','checkout_id','buyer_id','seller_snapshot'):
            self.assertNotIn('"'+key+'"',exposed)
        self.assertIn('seller_id',order.terms_snapshot['multi_shop']['groups'][0])
        self.assertEqual(len(m.validate_allocations(order)),2)
        result=schema.execute('query($id:ID!){myOrderShopPurchases(orderId:$id){amount{amount currency} receipt{confirmed} walletPayment{status amount{amount currency}}}}',variable_values={'id':str(OrderPlacement.objects.get().pk)},context_value=self.req())
        self.assertIsNone(result.errors);self.assertEqual(len(result.data['myOrderShopPurchases']),2)

    def test_wallet_audit_failure_rolls_back_receipt_and_both_balances(self):
        from unittest.mock import patch
        self.purchase();self.delivered_shop()
        with patch.object(w,'append',side_effect=RuntimeError('Audit unavailable')):
            with self.assertRaises(RuntimeError):self.complete(self.payments()[0])
        self.assertFalse(OrderShopReceipt.objects.exists());self.assertEqual(self.balances(),(1000,220,200))

    def test_discount_and_shipping_are_allocated_exactly_from_native_total(self):
        self.row['totalPrice']=money(190)
        quote=m.quote(self.req(),'COD')
        self.assertEqual(sum(Decimal(g['amount']['amount']) for g in quote['shops']),190)
        self.assertEqual(sum(Decimal(g['native_shipping']['amount']) for g in quote['shops']),20)
        self.assertEqual(sum(Decimal(g['adjustment']['amount']) for g in quote['shops']),-30)

    def test_expired_quote_and_other_owner_token_cannot_create(self):
        from unittest.mock import patch
        quote=m.quote(self.req(),w.METHOD)
        with patch('django.core.signing.time.time',return_value=0):
            old=__import__('django.core.signing',fromlist=['dumps']).dumps(dict(binding='old'),salt=m.SALT)
        self.error(ErrorCode.ORDER_SHOP_QUOTE_CHANGED,self.purchase,multi_shop_digest=old)
        self.assertEqual(self.create_count,0)

    def test_zero_price_shop_keeps_progress_without_fake_financial_obligation(self):
        self.row['lines'][0].update(unitPrice=money(0),totalPrice=money(0))
        self.row['lines'][1].update(unitPrice=money(200),totalPrice=money(200))
        self.purchase()
        self.assertEqual([a.amount for a in self.allocations()],[0,220])
        self.assertEqual([p.amount for p in self.payments()],[220])
        self.assertEqual(self.balances(),(1000,220,200))

    def test_lost_before_native_create_never_releases_or_resends(self):
        self.fail_before=True;self.purchase();order=OrderPlacement.objects.get()
        self.assertEqual(order.state,'UNKNOWN')
        orders.reconcile(self.req(),order.client_reference)
        self.assertEqual(self.create_count,1);self.assertEqual(self.balances(),(1000,220,200))


    def test_native_changed_total_can_cancel_and_refund_original_reservation(self):
        from unittest.mock import patch
        original=self.native_order
        def changed(checkout_id):
            row=original(checkout_id);row['total']=money(221);return row
        with patch.object(self,'native_order',side_effect=changed):self.purchase()
        self.assertEqual(OrderPlacement.objects.get().state,'CREATED_REVIEW_REQUIRED')
        self.assertEqual([p.status for p in self.payments()],['RESERVED','RESERVED'])
        self.cancel_all()
        for payment in self.payments():self.refund(payment)
        self.assertEqual(self.balances(),(1000,0,200))

    def test_native_authorization_cannot_be_recorded_as_local_custody(self):
        self.purchase('HELD_TRANSFER')
        self.native_orders[self.checkout_id]['authorizeStatus']='FULL'
        self.error(ErrorCode.ORDER_GOVERNANCE_STATE,self.funds_action,0,'RECORD_HELD')
        self.assertEqual(set(OrderFunds.objects.values_list('status',flat=True)),{'AWAITING_PAYMENT'})


    def test_terms_identity_survives_secret_rotation_with_new_quote(self):
        from django.core import signing
        self.purchase();order=OrderPlacement.objects.get()
        with self.settings(SECRET_KEY='rotated-isolated-quote-key',SECRET_KEY_FALLBACKS=[]):
            value=m.calculate(self.user,self.row,order.seller_snapshot,order.terms_snapshot['seller_delivery'],w.METHOD)
            token=signing.dumps(dict(binding=m.binding(self.user,self.row,value),expires=int(timezone.now().timestamp())+900),salt=m.SALT)
            result=m.accept(self.user,self.row,order.seller_snapshot,order.terms_snapshot['seller_delivery'],w.METHOD,token,True)
            self.assertEqual(result['terms'],m.terms())


    def test_increased_policy_ttl_never_extends_an_issued_quote(self):
        from unittest.mock import patch
        from datetime import timedelta
        quote=m.quote(self.req(),w.METHOD)
        policy=copy.deepcopy(settings.POLICY);policy['multi_shop']['quote_minutes']=60
        with self.settings(POLICY=policy),patch.object(m.timezone,'now',return_value=quote['expires_at']+timedelta(seconds=1)):
            self.error(ErrorCode.ORDER_SHOP_QUOTE_CHANGED,self.purchase,multi_shop_digest=quote['quote_digest'])
        self.assertEqual(self.create_count,0);self.assertFalse(OrderPlacement.objects.exists())



from django.test import TransactionTestCase


class MultiShopConcurrencyTests(MultiShopFixture,TransactionTestCase):
    race=__import__('apps.commerce.tests.test_wallet_payments',fromlist=['WalletPaymentConcurrencyTests']).WalletPaymentConcurrencyTests.race

    def test_different_shop_completions_conserve_one_shared_buyer_balance(self):
        self.purchase();self.delivered_shop();self.delivered_shop(1)
        first,second=self.payments()
        results=self.race([lambda:self.complete(first),lambda:self.complete(second)])
        self.assertEqual(sum(row[0]=='OK' for row in results),2,results)
        self.assertEqual(self.balances(),(780,0,255))
        self.assertEqual(Wallet.objects.get(user=self.seller2).balance,465)
        self.assertEqual(OrderShopReceipt.objects.count(),2)

    def test_same_nonce_cannot_sign_two_shops_or_move_twice(self):
        self.purchase();self.delivered_shop();self.delivered_shop(1)
        first,second=self.payments();nonce=uuid.uuid4()
        results=self.race([lambda:self.complete(first,client_reference=nonce),lambda:self.complete(second,client_reference=nonce)])
        self.assertEqual(sum(row[0]=='OK' for row in results),1,results)
        self.assertEqual(OrderShopReceipt.objects.count(),1)
        self.assertEqual(WalletOrderPayment.objects.filter(status='RELEASED').count(),1)
        buyer=Wallet.objects.get(user=self.user)
        self.assertEqual(buyer.balance-buyer.held_balance,780)


class MultiShopMigrationTests(WalletFixture,TransactionTestCase):
    def test_legacy_rows_and_digests_survive_without_invented_shop_history(self):
        from django.db import connection
        from django.db.migrations.executor import MigrationExecutor
        if connection.vendor!='postgresql':self.skipTest('PostgreSQL migration required')
        self.buy();order=OrderPlacement.objects.get();payment=WalletOrderPayment.objects.get()
        old_order=(order.pk,order.digest,order.terms_snapshot,order.snapshot)
        old_payment=(payment.pk,payment.amount,payment.status,payment.terms)
        latest=MigrationExecutor(connection).loader.graph.leaf_nodes()
        before=[('commerce','0027_remove_checkoutsellerdelivery_checkout_seller_delivery_unique_and_more')]
        try:
            MigrationExecutor(connection).migrate(before)
            MigrationExecutor(connection).migrate(latest)
            order.refresh_from_db();payment.refresh_from_db()
            self.assertEqual((order.pk,order.digest,order.terms_snapshot,order.snapshot),old_order)
            self.assertEqual((payment.pk,payment.amount,payment.status,payment.terms),old_payment)
            self.assertIsNone(payment.allocation_id);self.assertFalse(OrderShopAllocation.objects.exists());self.assertFalse(OrderShopReceipt.objects.exists())
            self.assertEqual(self.balances(),(1000,100,200))
            from apps.commerce.models import MultiShopTermsVersion
            MultiShopTermsVersion.objects.create(version='11.0.0',digest='a'*64,terms={'version':'11.0.0'})
            with self.assertRaisesRegex(RuntimeError,'Keep multi-shop'):MigrationExecutor(connection).migrate(before)
            self.assertEqual(self.balances(),(1000,100,200))
        finally:MigrationExecutor(connection).migrate(latest)
