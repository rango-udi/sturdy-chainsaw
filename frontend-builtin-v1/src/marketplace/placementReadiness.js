// Copyright (C) 2026 cxtra contributors.
// SPDX-License-Identifier: AGPL-3.0-only
export function paymentAvailable(method, policy) {
  if (method === "FUZCAKE_WALLET") return policy?.walletPayments?.enabled === true;
  if (method === "COD") return policy?.orders?.codEnabled === true;
  if (method === "HELD_TRANSFER") return policy?.orderGovernance?.enabled === true &&
    policy?.orderGovernance?.heldTransferEnabled === true;
  return false;
}

export function placementBlockers({checkout, policy, method, review, agreed, busy, reference, sellerDelivery, shopQuote, shopAccepted, walletReady}) {
  const reasons = [];
  if (!review) reasons.push({code: "REVIEW", message: "Review your order before placing it."});
  if (busy) reasons.push({code: "BUSY", message: "Wait for the current update to finish."});
  if (reference) reasons.push({code: "PENDING", message: "Check the pending order request before placing another order."});
  if (!checkout?.cart?.lines?.length) reasons.push({code: "EMPTY", message: "Add items to your bag first."});
  if (!checkout?.detailsComplete) reasons.push({code: "DETAILS", message: "Complete or update your delivery and contact details."});
  if (sellerDelivery?.complete === false) reasons.push({code: "SELLER_DELIVERY", message: "Choose a delivery arrangement for every seller."});
  if (!paymentAvailable(method, policy)) reasons.push({code: "PAYMENT", message:
    !paymentAvailable("COD", policy) && !paymentAvailable("HELD_TRANSFER", policy) && !paymentAvailable("FUZCAKE_WALLET",policy)
      ? "Ordering is currently unavailable because no payment method is enabled. Contact the platform operator."
      : "Choose an available payment method in Delivery & payment."});
  if (policy?.multiShop?.enabled && sellerDelivery?.groups?.length > 1) {
    if (!shopQuote) reasons.push({code:"SHOP_QUOTE",message:"Load the current allocation for every shop."});
    if (!shopAccepted) reasons.push({code:"SHOP_TERMS",message:"Accept the displayed shop allocations and terms."});
  }
  if (method === "FUZCAKE_WALLET" && walletReady !== true) reasons.push({code:"WALLET",message:"Load your current wallet before placing this test-credit purchase."});
  if (!agreed) reasons.push({code: "TERMS", message: "Agree to the order terms and displayed total."});
  return reasons;
}
