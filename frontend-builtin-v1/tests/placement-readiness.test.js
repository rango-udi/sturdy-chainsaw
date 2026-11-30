// Copyright (C) 2026 cxtra contributors.
// SPDX-License-Identifier: AGPL-3.0-only
import test from 'node:test';
import assert from 'node:assert/strict';
import { paymentAvailable, placementBlockers } from '../src/marketplace/placementReadiness.js';
const ready = {checkout: {detailsComplete:true, cart:{lines:[{}]}}, review:true, agreed:true,
  method:'COD', policy:{orders:{codEnabled:true}}, sellerDelivery:{complete:true}};

test('complete reviewed order stays blocked with an explanation when COD is disabled', () => {
  const reasons = placementBlockers({...ready, policy:{orders:{codEnabled:false}}});
  assert.deepEqual(reasons.map(r=>r.code), ['PAYMENT']);
  assert.match(reasons[0].message, /no payment method is enabled/);
  assert.deepEqual(placementBlockers(ready), []);
});

test('held transfer requires both governance and transfer enabled', () => {
  for (const [enabled, heldTransferEnabled, expected] of [[false,true,false],[true,false,false],[true,true,true]]) {
    assert.equal(paymentAvailable('HELD_TRANSFER', {orderGovernance:{enabled,heldTransferEnabled}}), expected);
  }
  assert.equal(paymentAvailable(null, ready.policy), false);
});

test('every independent placement gate explains why the button is disabled', () => {
  const variants = [ [{review:false}, 'REVIEW'], [{busy:true}, 'BUSY'], [{reference:'pending'}, 'PENDING'],
    [{agreed:false}, 'TERMS'], [{sellerDelivery:{complete:false}}, 'SELLER_DELIVERY'],
    [{checkout:{detailsComplete:false, cart:{lines:[{}]}}}, 'DETAILS'],
    [{checkout:{detailsComplete:true, cart:{lines:[]}}}, 'EMPTY'] ];
  for (const [change, code] of variants) {
    const reasons = placementBlockers({...ready,...change});
    assert.deepEqual(reasons.map(r=>r.code), [code]);
    assert.ok(reasons[0].message);
  }
});

test('multi-shop placement needs a current quote and separate acceptance',()=>{
 const values={...ready,policy:{...ready.policy,multiShop:{enabled:true}},sellerDelivery:{complete:true,groups:[{},{ }]}};
 assert.deepEqual(placementBlockers(values).map(r=>r.code),['SHOP_QUOTE','SHOP_TERMS']);
 assert.deepEqual(placementBlockers({...values,shopQuote:{quoteDigest:'signed'},shopAccepted:true}),[]);
 assert.equal(paymentAvailable('FUZCAKE_WALLET',{walletPayments:{enabled:true}}),true);
});
