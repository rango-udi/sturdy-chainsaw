// Copyright (C) 2026 cxtra contributors.
import { CheckoutSellerDelivery } from "./SellerDelivery";
import MaterialIcon from "../MaterialIcon";
// SPDX-License-Identifier: AGPL-3.0-only
import React, { useState, useEffect, useRef } from "react";
import {
  Alert,
  Button,
  Card,
  Checkbox,
  Empty,
  Form,
  Input,
  InputNumber,
  Radio,
  Select,
  Steps,
} from "antd";

import { paymentAvailable, placementBlockers } from "./placementReadiness";
import { addressNames, initializeCheckout } from "./checkoutDefaults";
import * as api from "../api/marketplace/cart";
import {myFuzcakeWallet} from "../api/platform";
import { listAddresses } from "../api/marketplace/account";
import {
  useResource,
  Resource,
  Feedback,
  ProductImage,
  SectionTitle,
  money,
  navigate,
  Status,
} from "./shared";
function addressText(address) {
  if (!address) return "No address selected";
  return [`${address.firstName || ""} ${address.lastName || ""}`.trim(), address.streetAddress1,
    address.streetAddress2, address.cityArea, address.city, address.countryArea,
    address.postalCode, address.country, address.phone].filter(Boolean).join(" · ");
}
export function Cart({ cartChanged }) {
  const r = useResource(api.getCart);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState();
  const [warning, setWarning] = useState("");
  async function change(line, quantity) {
    setBusy(true);
    setError();
    try {
      const response = await api.setQuantity(line.variantId, quantity);
      setWarning(
        response.warnings?.map((w) => w.message || w.code).join(" · ") || "",
      );
      if (response.cart) r.update(response);
      else r.reload();
      cartChanged();
    } catch (e) {
      setError(e);
    } finally {
      setBusy(false);
    }
  }
  return (
    <section className="market-section">
      <SectionTitle eyebrow="YOUR NEXT FINDS" title="Shopping bag">
        <a href="#/browse">
          Continue exploring <MaterialIcon name="search" />
        </a>
      </SectionTitle>
      <Feedback error={error} />
      {warning && <Alert type="warning" message={warning} />}
      <Resource resource={r}>
        {(response) => {
          const c = response.cart;
          return c?.lines?.length ? (
            <div className="checkout-layout">
              <div className="bag-lines">
                {c.lines.map((l) => (
                  <article className="bag-line" key={l.variantId}>
                    <a href={`#/product/${encodeURIComponent(l.productId)}`}>
                      <ProductImage
                        product={{
                          name: l.productName,
                          thumbnailUrl: l.thumbnailUrl,
                        }}
                      />
                    </a>
                    <div>
                      <h3>{l.productName || l.name}</h3>
                      <p>{l.name}</p>
                      <strong>{money(l.unitPrice.gross)}</strong>
                      {l.localPurchaseAllowed === false && (
                        <Alert
                          type="warning"
                          message="This item is currently unavailable for purchase."
                        />
                      )}
                    </div>
                    <div className="bag-quantity">
                      <InputNumber
                        autoComplete="off"
                        aria-label={`Quantity for ${l.productName}`}
                        min={1}
                        max={999}
                        value={l.quantity}
                        disabled={busy}
                        onChange={(v) => v && v !== l.quantity && change(l, v)}
                      />
                      <Button
                        aria-label={`Remove ${l.productName}`}
                        icon={<MaterialIcon name="delete" />}
                        onClick={() => change(l, 0)}
                        disabled={busy}
                      />
                    </div>
                    <strong>{money(l.totalPrice.gross)}</strong>
                  </article>
                ))}
              </div>
              <Summary cart={c}>
                <Button
                  type="primary"
                  size="large"
                  block
                  icon={<MaterialIcon name="shopping_bag" />}
                  onClick={() => navigate("/checkout")}
                  disabled={c.lines.some(
                    (l) => l.localPurchaseAllowed === false,
                  )}
                >
                  Continue to checkout
                </Button>
              </Summary>
            </div>
          ) : (
            <Empty description="Your next great find is still out there.">
              <Button type="primary" onClick={() => navigate("/browse")}>
                Explore the marketplace
              </Button>
            </Empty>
          );
        }}
      </Resource>
    </section>
  );
}
export function Summary({ cart, children }) {
  return (
    <Card className="order-summary" title="Order summary">
      <div>
        <span>Items</span>
        <b>{money(cart?.subtotalPrice?.gross)}</b>
      </div>
      <div>
        <span>Checkout delivery charge</span>
        <b>{money(cart?.shippingPrice?.gross)}</b>
      </div>
      <div className="summary-total">
        <span>Total</span>
        <b>{money(cart?.totalPrice?.gross)}</b>
      </div>
      <p className="muted">
        The current quote is checked again when you place the order.
      </p>
      {children}
    </Card>
  );
}
export function Checkout({ user, cartChanged }) {
  const initialization = useRef(null);
  const automaticDefaultsAttempted = useRef(null);
  const r = useResource(() => {
    if (initialization.current) return initialization.current;
    initialization.current = (async () => {
    const [checkout, addresses, policy, pending, sellerDelivery] =
      await Promise.all([
        api.getCheckout().catch(checkoutError => ({checkout: null, checkoutError})),
        listAddresses(),
        api.checkoutPolicy(),
        api.pendingPlacement(),
        api.sellerDeliveryChoices().catch(loadError => ({enabled:true, complete:false, groups:[], loadError})),
      ]);
    const unresolved = pending?.clientReference || sessionStorage.getItem(`cxtra-placement:${user.id}`);
    if (!unresolved && (checkout.checkoutError || sellerDelivery?.loadError)) throw checkout.checkoutError || sellerDelivery?.loadError;
    let current = checkout.checkout;
    let defaultsError;
    if (!pending?.clientReference && !sessionStorage.getItem(`cxtra-placement:${user.id}`) && automaticDefaultsAttempted.current !== user.id) {
      automaticDefaultsAttempted.current = user.id;
      try { current = await initializeCheckout(current, addresses, user.email, api); }
      catch (error) {
        defaultsError = error;
        // Read after a partial/uncertain write; leave the manual forms usable.
        try { current = (await api.getCheckout()).checkout; } catch { /* retain last snapshot */ }
      }
    }
    return {
      checkout: current,
      defaultsError: defaultsError || checkout.checkoutError || sellerDelivery?.loadError,
      addresses,
      policy,
      pending,
      sellerDelivery,
    };
    })().finally(() => { initialization.current = null; });
    return initialization.current;
  }, [user.id]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState();
  const [success, setSuccess] = useState("");
  const [options, setOptions] = useState([]);
  const [method, setMethod] = useState(null);
  useEffect(() => {
    if (!r.data?.policy) return;
    setMethod(previous => paymentAvailable(previous, r.data.policy) ? previous :
      ["COD", "HELD_TRANSFER", "FUZCAKE_WALLET"].find(value => paymentAvailable(value, r.data.policy)) || null);
  }, [r.data?.policy]);
  const [review, setReview] = useState(false);
  const [shopQuote, setShopQuote] = useState(null);
  const [shopAccepted, setShopAccepted] = useState(false);
  const [wallet, setWallet] = useState(null);
  useEffect(() => {
    let active=true;
    setShopQuote(null); setShopAccepted(false);
    if (review && r.data?.policy?.multiShop?.enabled && r.data?.sellerDelivery?.groups?.length > 1) {
      api.shopQuote(method).then(value=>{if(active)setShopQuote(value);}).catch(e=>{if(active)setError(e);});
    }
    return ()=>{active=false;};
  }, [review, method, r.data?.checkout?.cart?.updatedAt, r.data?.sellerDelivery]);
  useEffect(() => {
    let active=true;
    if (r.data?.policy?.walletPayments?.enabled) myFuzcakeWallet().then(value=>{if(active)setWallet(value);}).catch(()=>{if(active)setWallet(null);});
    return ()=>{active=false;};
  }, [r.data?.policy]);
  const [agreed, setAgreed] = useState(false);
  const [addressForm] = Form.useForm();
  useEffect(() => {
    const address = r.data?.addresses?.find(a => a.isDefault);
    if (address && !addressForm.getFieldValue("addressId")) {
      addressForm.setFieldsValue({addressId: address.id, ...addressNames(address)});
    }
  }, [r.data?.addresses, addressForm]);
  useEffect(() => {
    setAgreed(false);
    if (review) window.scrollTo?.(0, 0);
  }, [review, method]);
  useEffect(() => {
    setReview(false);
    setAgreed(false);
  }, [r.data?.checkout?.cart?.updatedAt]);
  const nonceKey = `cxtra-placement:${user.id}`;
  const [nonce, setNonce] = useState(() => sessionStorage.getItem(nonceKey));
  async function action(work) {
    setReview(false);
    setAgreed(false);
    setBusy(true);
    setError();
    setSuccess("");
    try {
      await work();
      r.reload();
    } catch (e) {
      setError(e);
    } finally {
      setBusy(false);
    }
  }
  function completed(placement) {
    if (placement?.order?.id) {
      sessionStorage.removeItem(nonceKey);
      setNonce(null);
      cartChanged();
      navigate(`/order/${encodeURIComponent(placement.order.id)}`);
    } else {
      setSuccess(
        "Your order request is being processed. Check its status before trying again.",
      );
      r.reload();
    }
  }
  async function reconcile(reference) {
    try {
      const result = await api.reconcilePlacement(reference);
      completed(result.placement);
    } catch (error) {
      if (error.placement?.status === "REJECTED" || error.issues?.some(issue => issue.code === "ORDER_REQUEST_NOT_SUBMITTED")) {
        sessionStorage.removeItem(nonceKey);
        setNonce(null);
        r.reload();
      }
      throw error;
    }
  }
  async function place(c, policy) {
    const blockers = placementBlockers({checkout: c, policy, method, review, agreed, busy,
      reference: r.data?.pending?.clientReference || nonce, sellerDelivery: r.data?.sellerDelivery, shopQuote, shopAccepted, walletReady: !!wallet});
    if (blockers.length) { setError(Error(blockers[0].message)); return; }
    if (!review) {
      setError(Error("Review your order before placing it."));
      return;
    }
    const clientReference = crypto.randomUUID();
    setBusy(true);
    setError();
    sessionStorage.setItem(nonceKey, clientReference);
    setNonce(clientReference);
    try {
      const result = await api.placeOrder(method, {
        acceptedTerms: true,
        clientReference,
        currency: c.cart.totalPrice.gross.currency,
        expectedTotal: String(c.cart.totalPrice.gross.amount),
        expectedUpdatedAt: c.cart.updatedAt,
        termsVersion: method === "FUZCAKE_WALLET" ? policy.walletPayments.termsVersion : policy.orders.termsVersion,
        ...(method === "FUZCAKE_WALLET" ? {walletScope:wallet?.ownerScope,walletTermsDigest:policy.walletPayments.termsDigest} : {}),
        ...(shopQuote ? {multiShopDigest:shopQuote.quoteDigest,multiShopAccepted:shopAccepted} : {}),
      });
      completed(result.placement);
    } catch (e) {
      setError(e);
      if (e.definitive) {
        sessionStorage.removeItem(nonceKey);
        setNonce(null);
      } else {
        r.reload();
      }
    } finally {
      setBusy(false);
    }
  }
  return (
    <section className="market-section">
      <SectionTitle eyebrow="ONE STEP CLOSER" title="Checkout" />
      <Feedback error={error} success={success} />
      <Resource resource={r}>
        {({ checkout: c, addresses, policy, pending, sellerDelivery, defaultsError }) => {
          const reference = pending?.clientReference || nonce;
          const blockers = placementBlockers({checkout: c, policy, method, review, agreed, busy,
            reference, sellerDelivery, shopQuote, shopAccepted, walletReady: !!wallet});
          const visibleBlockers = blockers.filter(reason => !["REVIEW", "TERMS", "BUSY"].includes(reason.code));
          const recovery = (reference && (
                <Alert
                  className="feedback"
                  type="warning"
                  message="An order request needs your attention"
                  description={
                    <>
                      <p>
                        Keep reference {reference}. A lost response may still
                        have created the order. Check it before placing another
                        order.
                      </p>
                      <Button
                        loading={busy}
                        onClick={() =>
                          action(() => reconcile(reference))
                        }
                      >
                        Check order status
                      </Button>
                    </>
                  }
                />
              ));
          if (!c?.cart) return <>
            <Feedback error={defaultsError} />
            {recovery}
            {!reference && <Empty description="Your checkout is not available. Add items to your bag first."><a href="#/browse">Explore the marketplace</a></Empty>}
          </>;
          return (
            <>
              <Feedback error={defaultsError} />
              {recovery}
              <Steps
                className="checkout-steps"
                current={review ? 2 : 1}
                onChange={(step) => {
                  if (step === 0) navigate("/cart");
                  else if (step === 1) setReview(false);
                  else if (
                    c.detailsComplete &&
                    sellerDelivery?.complete !== false &&
                    !reference
                  )
                    setReview(true);
                }}
                items={[
                  {
                    title: "Shopping bag",
                    icon: <MaterialIcon name="shopping_bag" />,
                  },
                  {
                    title: "Delivery & payment",
                    icon: <MaterialIcon name="local_shipping" />,
                  },
                  {
                    title: "Review your order",
                    icon: <MaterialIcon name="fact_check" />,
                    disabled:
                      !c.detailsComplete ||
                      sellerDelivery?.complete === false ||
                      !!reference,
                  },
                ]}
              />
              <div className="checkout-layout">
                <div className="checkout-forms" hidden={review}>
                  <Card title="1. Contact email">
                    <p className="muted">Your registered email is used automatically. You can change it for this order.</p>
                    <Form
                      autoComplete="off"
                      layout="vertical"
                      onFinish={(v) =>
                        action(() =>
                          api.setEmail({
                            email: v.email,
                            expectedUpdatedAt: c.cart.updatedAt,
                          }),
                        )
                      }
                      initialValues={{ email: c.email || user.email }}
                    >
                      <Form.Item
                        name="email"
                        label="Email for this order"
                        rules={[{ required: true, type: "email" }]}
                      >
                        <Input autoComplete="off" />
                      </Form.Item>
                      <Button htmlType="submit" loading={busy}>
                        Update contact email
                      </Button>
                    </Form>
                  </Card>
                  <Card title="2. Delivery & billing address">
                    <p>
                      {c.shippingAddress
                        ? `${c.shippingAddress.firstName} ${c.shippingAddress.lastName} · ${c.shippingAddress.streetAddress1}, ${c.shippingAddress.city}`
                        : "Choose your delivery address."}
                    </p>
                    {!addresses.length && (
                      <Alert
                        type="info"
                        message={
                          <a href="#/account">
                            Add an address in your account first{" "}
                            <MaterialIcon name="search" />
                          </a>
                        }
                      />
                    )}
                    <Form
                      form={addressForm}
                      autoComplete="off"
                      layout="vertical"
                      onFinish={(v) =>
                        action(async () => {
                          await api.setAddress({
                            ...v,
                            kind: "BILLING",
                            expectedUpdatedAt: c.cart.updatedAt,
                          });
                          if (c.shippingRequired) {
                            const fresh = (await api.getCheckout()).checkout;
                            await api.setAddress({
                              ...v,
                              kind: "SHIPPING",
                              expectedUpdatedAt: fresh.cart.updatedAt,
                            });
                          }
                        })
                      }
                    >
                      <Form.Item
                        name="addressId"
                        label="Saved address"
                        rules={[{ required: true }]}
                      >
                        <Select
                          onChange={(id) => {
                            const address = addresses.find((a) => a.id === id);
                            const names = (address?.recipient || "")
                              .trim()
                              .split(/\s+/);
                            addressForm.setFieldsValue({
                              firstName: names[0] || "",
                              lastName: names.slice(1).join(" "),
                            });
                          }}
                          options={addresses.map((a) => ({
                            value: a.id,
                            label: `${a.label || a.recipient} · ${a.streetLine1}, ${a.city}${a.isDefault ? " (Default)" : ""}`,
                          }))}
                        />
                      </Form.Item>
                      <div className="form-row">
                        <Form.Item
                          name="firstName"
                          label="First name"
                          rules={[{ required: true }]}
                        >
                          <Input autoComplete="off" />
                        </Form.Item>
                        <Form.Item
                          name="lastName"
                          label="Last name"
                        >
                          <Input autoComplete="off" />
                        </Form.Item>
                      </div>
                      <p className="muted">
                        This address is used for billing and, when required,
                        delivery.
                      </p>
                      <Button htmlType="submit" loading={busy}>
                        Use this address
                      </Button>
                    </Form>
                  </Card>
                  {c.shippingRequired && (
                    <Card title="3. Delivery arrangements">
                      <CheckoutSellerDelivery
                        data={sellerDelivery}
                        disabled={busy}
                        onSelect={(option) =>
                          action(() => api.selectSellerDelivery(option))
                        }
                      />
                      <h4>Platform checkout delivery method</h4>
                      <p>
                        {c.selectedOptionName ||
                          "Save your delivery address, confirm each seller’s published arrangement, then load the platform checkout method."}
                      </p>
                      <Button
                        loading={busy}
                        onClick={() =>
                          action(async () =>
                            setOptions(
                              (await api.deliveryOptions()).options || [],
                            ),
                          )
                        }
                      >
                        Load checkout delivery methods
                      </Button>
                      {options.length > 0 && (
                        <Radio.Group
                          className="delivery-options"
                          value={c.selectedOptionId}
                          onChange={(e) =>
                            action(() =>
                              api.selectDelivery({
                                optionId: e.target.value,
                                expectedUpdatedAt: c.cart.updatedAt,
                              }),
                            )
                          }
                        >
                          {options.map((o) => (
                            <Radio key={o.optionId} value={o.optionId}>
                              {o.name} · {money(o.quotedPrice)}
                            </Radio>
                          ))}
                        </Radio.Group>
                      )}
                    </Card>
                  )}
                  <Card title="Payment">
                    <Radio.Group
                      value={method}
                      onChange={(e) => setMethod(e.target.value)}
                    >
                      {policy.walletPayments?.enabled && wallet && <Radio value="FUZCAKE_WALLET">fuzcake test credit · Available {money({amount:wallet.availableBalance,currency:wallet.currency})}</Radio>}
                      <Radio value="COD" disabled={!paymentAvailable("COD", policy)}>
                        Cash on delivery
                      </Radio>
                      <Radio
                        value="HELD_TRANSFER"
                        disabled={!paymentAvailable("HELD_TRANSFER", policy)}
                      >
                        Held bank transfer
                      </Radio>
                    </Radio.Group>
                    <p className="muted">
                      {method === "COD" ? policy.orders.codInstructions
                        : method === "HELD_TRANSFER" ? policy.orderGovernance?.transferInstructions
                        : method === "FUZCAKE_WALLET" ? policy.walletPayments?.instructions : "No payment method is available for placing an order."}
                    </p>
                    <p>
                      {method === "FUZCAKE_WALLET" ? "The full test-credit total is reserved at submission. Each shop settles separately." : "Payment is not marked as collected when you place the order."}
                    </p>
                  </Card>
                </div>
                {review && (
                  <Card className="checkout-review" title="Review your order">
                    <div className="review-items" aria-label="Order items">
                      {c.cart.lines.map(line => <article className="review-item" key={line.variantId}>
                        <a href={`#/product/${encodeURIComponent(line.productId)}`}>
                          <ProductImage product={{name: line.productName || line.name, thumbnailUrl: line.thumbnailUrl}} />
                        </a>
                        <div><h3>{line.productName || line.name}</h3><p>{line.name}</p>
                          <p>Quantity: {line.quantity} · {money(line.unitPrice?.gross)}</p></div>
                        <strong>{money(line.totalPrice?.gross)}</strong>
                      </article>)}
                    </div>
                    <h3>Delivery & payment</h3>
                    <p>Email: {c.email}</p>
                    <p>
                      Delivery:{" "}
                      {c.shippingRequired ? addressText(c.shippingAddress) : "Delivery is not required for these items."}
                    </p>
                    <p>Billing: {addressText(c.billingAddress)}</p>
                    {c.shippingRequired && <p>Checkout method: {c.selectedOptionName}</p>}
                    <p>
                      Payment:{" "}
                      {method === "COD" ? "Cash on delivery"
                        : method === "HELD_TRANSFER" ? "Held bank transfer" : method === "FUZCAKE_WALLET" ? "fuzcake test credit" : "No payment method available"}
                    </p>
                    {method === "FUZCAKE_WALLET" && <p>{policy.walletPayments.instructions}</p>}
                    {sellerDelivery?.groups?.map((g) => {
                      const o = g.options.find((o) => o.id === g.selected_id);
                      return (
                        <p key={g.store_id}>
                          {g.store_name}: {o?.name} · {o?.fee_notice}
                        </p>
                      );
                    })}
                    {shopQuote && <section aria-label="Shop payment allocations"><h3>Payment by shop</h3>{shopQuote.shops.map(shop=><p key={shop.storeId}>{shop.storeName}: {money(shop.amount)} · Checkout shipping share {money(shop.nativeShipping)}</p>)}<p>{shopQuote.instructions}</p><Checkbox checked={shopAccepted} onChange={event=>setShopAccepted(event.target.checked)}>I accept these shop allocations and terms.</Checkbox></section>}
                    <Button
                      icon={<MaterialIcon name="chevron_left" />}
                      onClick={() => setReview(false)}
                    >
                      Back to delivery & payment
                    </Button>
                  </Card>
                )}
                <Summary cart={c.cart}>
                  {sellerDelivery?.enabled && (
                    <Alert
                      className="feedback"
                      type="info"
                      message="Carrier charges are outside the checkout total"
                      description="Check the accepted seller arrangements: recipient-paid carrier charges will be paid directly to the carrier."
                    />
                  )}
                  {!review && <Button block icon={<MaterialIcon name="chevron_left" />} onClick={()=>navigate("/cart")}>Back to bag</Button>}
                  {!review && (
                    <Button
                      type="primary"
                      block
                      icon={<MaterialIcon name="chevron_right" />}
                      disabled={
                        !c.detailsComplete ||
                        sellerDelivery?.complete === false ||
                        !!reference ||
                        busy
                      }
                      onClick={() => setReview(true)}
                    >
                      Continue to review
                    </Button>
                  )}
                  {!c.detailsComplete && (
                    <Alert
                      className="feedback"
                      type="info"
                      message="Complete your order details"
                      description={[
                        ...(c.missingFields || []),
                        ...(c.preparationIssues || []),
                      ].join(" · ")}
                    />
                  )}
                  {visibleBlockers.length > 0 && <Alert className="feedback" type="warning"
                    message="Order placement is not ready"
                    description={<ul>{visibleBlockers.map(reason => <li key={reason.code}>{reason.message}</li>)}</ul>} />}
                  {review && <Checkbox
                    checked={agreed}
                    onChange={(e) => setAgreed(e.target.checked)}
                  >
                    I agree to the order terms ({method === "FUZCAKE_WALLET" ? policy.walletPayments.termsVersion : policy.orders.termsVersion})
                    and the displayed total.
                  </Checkbox>}
                  <Button
                    className="place-order"
                    type="primary"
                    size="large"
                    block
                    loading={busy}
                    disabled={blockers.length > 0}
                    onClick={() => place(c, policy)}
                  >
                    Place order · {money(c.cart.totalPrice.gross)}
                  </Button>
                </Summary>
              </div>
            </>
          );
        }}
      </Resource>
    </section>
  );
}
