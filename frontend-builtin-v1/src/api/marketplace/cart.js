// Copyright (C) 2026 cxtra contributors.
// SPDX-License-Identifier: AGPL-3.0-only
import { graphql } from "../client";
import { unpack, call } from "./request";
// Dedicated storefront selections include real money fields, not inspection placeholders.
export const cartFields = `lines { variantId quantity name productId productName thumbnailUrl localPurchaseAllowed unitPrice { gross { amount currency } } totalPrice { gross { amount currency } } } subtotalPrice { gross { amount currency } } shippingPrice { gross { amount currency } } totalPrice { gross { amount currency } } updatedAt`;
export const cartDocument = `query MarketplaceCart { myCart { ok cart { ${cartFields} } errors { code message } warnings { code message } } }`;
export const checkoutDocument = `query MarketplaceCheckout { myCheckout { ok checkout { cart { ${cartFields} } email shippingRequired selectedOptionId selectedOptionName detailsComplete missingFields preparationIssues shippingAddress { firstName lastName streetAddress1 streetAddress2 city cityArea country countryArea postalCode phone } billingAddress { firstName lastName streetAddress1 streetAddress2 city cityArea country countryArea postalCode phone } } errors { code message } warnings { code message } } }`;
export const getCart = async () =>
  unpack(await graphql(cartDocument), "myCart");
export const getCheckout = async () =>
  unpack(await graphql(checkoutDocument), "myCheckout");
export const setQuantity = async (variantId, quantity) =>
  unpack(
    await graphql(
      `mutation MarketplaceSetCartLine($variantId: ID!, $quantity: Int!) {
    setCartLine(variantId: $variantId, quantity: $quantity) { ok cart { ${cartFields} } errors { code message } warnings { code message } }
  }`,
      { variantId, quantity },
    ),
    "setCartLine",
  );
export const setEmail = (values) => call("setMyCheckoutEmail", values);
export const setAddress = (values) => call("setMyCheckoutAddress", values);
export const deliveryOptions = () => call("calculateMyCheckoutDeliveryOptions");
export const selectDelivery = (values) =>
  call("selectMyCheckoutDelivery", values);
export const checkoutPolicy = async () => {
  const [policy, governance, multiShop] = await Promise.all([
    call("publicConfig"),
    call("orderGovernancePolicy"),
    call("multiShopPolicy"),
  ]);
  return { ...policy, orderGovernance: governance, multiShop };
};
export const placeOrder = (method, values) =>
  call(
    method === "FUZCAKE_WALLET" ? "placeMyWalletOrder" : method === "HELD_TRANSFER" ? "placeMyHeldTransferOrder" : "placeMyCodOrder",
    values,
  );
export const pendingPlacement = () => call("myPendingOrderPlacement");
export const reconcilePlacement = (clientReference) =>
  call("reconcileMyOrderPlacement", { clientReference });

export const sellerDeliveryChoices = () => call("myCheckoutSellerDelivery");
export const selectSellerDelivery = option => call("selectMySellerDelivery",{optionId:option.id,expectedRevision:option.revision});

export const shopQuote = paymentMethod => call("myMultiShopQuote",{paymentMethod});
