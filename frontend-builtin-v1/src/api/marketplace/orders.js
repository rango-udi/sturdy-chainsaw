// Copyright (C) 2026 cxtra contributors.
// SPDX-License-Identifier: AGPL-3.0-only
import { call } from "./request";
export const listOrders = (beforeId) =>
  call("myOrders", { first: 20, beforeId });
export const getOrder = (id) => call("myOrder", { id });
export const refreshOrder = (id) => call("refreshMyOrder", { id });
export const getDelivery = (id) => call("myOrderDelivery", { id });
export const refreshDelivery = (id) => call("refreshMyOrderDelivery", { id });
export const confirmReceipt = (values) =>
  call("confirmMyOrderReceived", values);
export const requestCancellation = (values) =>
  call("requestMyOrderCancellation", values);
export const agreements = (orderId) =>
  call("myOrderCancellationAgreements", { orderId });
export const decideCancellation = (values) =>
  call("decideMyOrderCancellation", values);
export const participants = (orderId) =>
  call("myOrderParticipants", { orderId });
export const openComplaint = (values) => call("openMyOrderComplaint", values);
export const sellerProgress = (orderId) =>
  call("myOrderSellerProgress", { orderId });

export const sellerDelivery = orderId => call("myOrderSellerDelivery",{orderId});

export const shopPurchases = orderId => call("myOrderShopPurchases",{orderId});
export const confirmShopReceipt = values => call("confirmMyOrderShopReceipt",values);
