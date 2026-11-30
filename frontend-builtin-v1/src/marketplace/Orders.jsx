import { PurchaseReviews } from "./ProductReviews";
// Copyright (C) 2026 cxtra contributors.
import MaterialIcon from "../MaterialIcon";
// SPDX-License-Identifier: AGPL-3.0-only
import React, { useState } from "react";
import {
  Alert,
  Button,
  Card,
  Checkbox,
  Empty,
  Form,
  Input,
  Modal,
  Select,
  Table,
  Timeline,
} from "antd";
import * as api from "../api/marketplace/orders";
import {
  useResource,
  Resource,
  Feedback,
  SectionTitle,
  Status,
  money,
  date,
  navigate,
} from "./shared";
export function Orders() {
  const [before, setBefore] = useState();
  const r = useResource(() => api.listOrders(before), [before]);
  return (
    <section className="market-section">
      <SectionTitle eyebrow="FROM FOUND TO YOURS" title="Your orders" />
      <Resource resource={r}>
        {(page) => (
          <>
            <Table
              rowKey="id"
              dataSource={page.items}
              pagination={false}
              columns={[
                {
                  title: "Order",
                  dataIndex: "number",
                  render: (v, o) => (
                    <a href={`#/order/${encodeURIComponent(o.id)}`}>#{v}</a>
                  ),
                },
                { title: "Placed", dataIndex: "createdAt", render: date },
                {
                  title: "Status",
                  dataIndex: "status",
                  render: (v) => <Status value={v} />,
                },
                { title: "Payment", dataIndex: "paymentMethod" },
                {
                  title: "Total",
                  dataIndex: "total",
                  render: (v) => money(v?.gross),
                },
              ]}
            />
            <div className="pagination">
              {before && (
                <Button onClick={() => setBefore()}>First page</Button>
              )}
              {page.hasNextPage && (
                <Button onClick={() => setBefore(page.endId)}>
                  Older orders
                </Button>
              )}
            </div>
          </>
        )}
      </Resource>
    </section>
  );
}
export function OrderDetail({ id }) {
  const r = useResource(() => api.getOrder(id), [id]);
  const delivery = useResource(() => api.getDelivery(id), [id]);
  const agreements = useResource(() => api.agreements(id), [id]);
  const parties = useResource(() => api.participants(id), [id]);
  const sellerDelivery = useResource(() => api.sellerDelivery(id), [id]);
  const shops = useResource(() => api.shopPurchases(id), [id]);
  const [receiptShop,setReceiptShop] = useState(null);
  const progress = useResource(() => api.sellerProgress(id), [id]);
  const [dialog, setDialog] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState();
  const [success, setSuccess] = useState("");
  async function action(work) {
    setBusy(true);
    setError();
    try {
      await work();
      setSuccess("Your request was saved.");
      setDialog("");
      r.reload();
      delivery.reload();
      agreements.reload();
      progress.reload();
      shops.reload();
      setReceiptShop(null);
    } catch (e) {
      setError(e);
    } finally {
      setBusy(false);
    }
  }
  return (
    <section className="market-section">
      <a href="#/orders">
        <MaterialIcon name="home" /> Your orders
      </a>
      <Feedback error={error} success={success} />
      <Resource resource={r}>
        {(o) => (
          <>
            <SectionTitle
              eyebrow={`PLACED ${date(o.created)}`}
              title={`Order #${o.number}`}
            >
              <Status value={o.status} />
              <Button
                loading={busy}
                onClick={() => action(() => api.refreshOrder(id))}
              >
                Update status
              </Button>
            </SectionTitle>
            <PurchaseReviews orderId={id} />
            <div className="checkout-layout">
              <div className="checkout-forms">
                <Card title="Your items">
                  <Table
                    rowKey={(_, i) => String(i)}
                    pagination={false}
                    dataSource={o.lines}
                    columns={[
                      { title: "Item", dataIndex: "productName" },
                      { title: "Edition", dataIndex: "variantName" },
                      { title: "Quantity", dataIndex: "quantity" },
                      {
                        title: "Total",
                        dataIndex: "totalPrice",
                        render: (v) => money(v?.gross),
                      },
                    ]}
                  />
                </Card>
                <Card title="Progress and payment by shop"><Resource resource={shops}>{items=>items.map(shop=><article key={shop.storeId}><h4>{shop.storeName}</h4><p>{shop.amount ? money(shop.amount) : "Legacy order: no shop allocation recorded"}</p><p>Preparation: {shop.preparationStatus || "Awaiting seller"} · Delivery: {shop.deliveryStatus || "Awaiting handover"}</p><p>Payment: {shop.walletPayment?.status || shop.heldFunds?.status || shop.paymentMethod}</p>{shop.receipt?.confirmed ? <p>Receipt confirmed {date(shop.receipt.confirmedAt)}</p> : shop.allocationId && shop.deliveryStatus === "DELIVERED" && <Button disabled={busy} onClick={()=>{setReceiptShop(shop);setDialog("shop-receipt");}}>Confirm received from {shop.storeName}</Button>}</article>)}</Resource></Card>
                <Card title="Seller preparation">
                  <Resource
                    resource={progress}
                    empty="No preparation updates yet."
                  >
                    {(items) =>
                      items.length ? (
                        items.map((p) => (
                          <div key={p.storeId}>
                            <h4>{p.storeName}</h4>
                            <Status value={p.displayStatus || p.status} />
                            <p>
                              {p.carrier} · Tracking reference:{" "}
                              {p.trackingNumber}
                              {p.trackingUrl && (
                                <a
                                  href={p.trackingUrl}
                                  target="_blank"
                                  rel="noreferrer"
                                >
                                  {" "}
                                  Open official carrier tracking
                                </a>
                              )}
                              {p.carrierFeeExternal && (
                                <small>
                                  {" "}
                                  · Carrier fee paid by recipient outside
                                  checkout;{" "}
                                  {p.shippingFee == null
                                    ? "amount not recorded"
                                    : `${p.shippingFee} ${p.shippingCurrency}`}
                                </small>
                              )}
                            </p>
                            <Timeline
                              items={p.events?.map((e) => ({
                                children: (
                                  <>
                                    <b>
                                      {date(e.createdAt)} ·{" "}
                                      {e.status.replaceAll("_", " ")}
                                    </b>
                                    <p>{e.message}</p>
                                  </>
                                ),
                              }))}
                            />
                          </div>
                        ))
                      ) : (
                        <Empty description="Awaiting seller updates." />
                      )
                    }
                  </Resource>
                </Card>
                <Card title="Delivery">
                  <Resource resource={sellerDelivery}>
                    {(items) =>
                      items.map((o) => (
                        <div key={o.store_id}>
                          <strong>
                            {o.store_name}: {o.name}
                          </strong>
                          <p>{o.fee_notice}</p>
                          <p>{o.instructions}</p>
                          {o.carrier.tracking_url ? (
                          <a
                            href={o.carrier.tracking_url}
                            target="_blank"
                            rel="noreferrer"
                          >
                            Official {o.carrier.name} tracking
                          </a>
                          ) : <p>No tracking page is available for this delivery service.</p>}
                        </div>
                      ))
                    }
                  </Resource>
                  <Resource
                    resource={delivery}
                    empty="No delivery information yet."
                  >
                    {(d) => (
                      <>
                        <p>
                          {d.shippingMethod ||
                            "Delivery details will appear here."}
                        </p>
                        {d.shipments?.map((s) => (
                          <p key={s.reference}>
                            <Status value={s.status} /> {s.trackingNumber}
                          </p>
                        ))}
                        <Button
                          loading={busy}
                          onClick={() => action(() => api.refreshDelivery(id))}
                        >
                          Refresh delivery
                        </Button>
                        {d.canConfirmReceipt && (
                          <Button
                            type="primary"
                            onClick={() => setDialog("receipt")}
                          >
                            Confirm items received
                          </Button>
                        )}
                        {d.confirmationIssues?.length > 0 && (
                          <p className="muted">
                            {d.confirmationIssues.join(" · ")}
                          </p>
                        )}
                      </>
                    )}
                  </Resource>
                </Card>
                <Card title="Cancellation requests">
                  <Resource
                    resource={agreements}
                    empty="No cancellation requests."
                  >
                    {(items) =>
                      items.length ? (
                        items.map((a) => (
                          <div className="agreement" key={a.id}>
                            <Status value={a.status} />
                            <p>
                              {a.reason} · {a.message}
                            </p>
                            <p>
                              {a.acceptedCount}/{a.requiredCount} confirmations.
                              Agreement is not an automatic refund.
                            </p>
                            {a.myDecision === "PENDING" && (
                              <>
                                <Button
                                  disabled={busy}
                                  onClick={() =>
                                    action(() =>
                                      api.decideCancellation({
                                        id: a.id,
                                        expectedRevision: a.revision,
                                        accepted: true,
                                        clientReference: crypto.randomUUID(),
                                      }),
                                    )
                                  }
                                >
                                  Accept cancellation
                                </Button>
                                <Button
                                  disabled={busy}
                                  onClick={() =>
                                    action(() =>
                                      api.decideCancellation({
                                        id: a.id,
                                        expectedRevision: a.revision,
                                        accepted: false,
                                        clientReference: crypto.randomUUID(),
                                      }),
                                    )
                                  }
                                >
                                  Decline
                                </Button>
                              </>
                            )}
                          </div>
                        ))
                      ) : (
                        <p>No cancellation requests.</p>
                      )
                    }
                  </Resource>
                </Card>
              </div>
              <Card className="order-summary" title="Order details">
                <div>
                  <span>Total</span>
                  <b>{money(o.total.gross)}</b>
                </div>
                <div>
                  <span>Payment</span>
                  <Status value={o.paymentMethod} />
                </div>
                <div>
                  <span>Collected</span>
                  <b>{money(o.totalCharged)}</b>
                </div>
                <p>
                  {o.shippingAddress
                    ? `${o.shippingAddress.firstName} ${o.shippingAddress.lastName} · ${o.shippingAddress.streetAddress1}, ${o.shippingAddress.city}`
                    : "No shipping address required."}
                </p>
                <Button block onClick={() => setDialog("cancel")}>
                  Request cancellation
                </Button>
                <Button block onClick={() => setDialog("complaint")}>
                  Get help with this order
                </Button>
                <p className="muted">
                  Cancellation needs both parties’ agreement. Payment and
                  refunds follow the platform’s process.
                </p>
              </Card>
            </div>
            <Modal
              title={
                dialog === "cancel"
                  ? "Request cancellation"
                  : dialog === "receipt" || dialog === "shop-receipt"
                    ? "Confirm receipt" + (dialog === "shop-receipt" ? " from " + receiptShop.storeName : "")
                    : "Get help with your order"
              }
              open={!!dialog}
              onCancel={() => setDialog("")}
              footer={null}
              destroyOnHidden
            >
              <Feedback error={error} />
              <Form
                autoComplete="off"
                key={dialog}
                layout="vertical"
                onFinish={(v) =>
                  action(() =>
                    dialog === "receipt"
                      ? api.confirmReceipt({
                          id,
                          expectedDeliveryRevision: delivery.data.revision,
                          received: true,
                          clientReference: crypto.randomUUID(),
                        })
                      : dialog === "shop-receipt"
                        ? api.confirmShopReceipt({entitlementId:receiptShop.entitlementId,expectedShipmentRevision:receiptShop.shipmentRevision,received:true,clientReference:crypto.randomUUID()})
                      : dialog === "cancel"
                        ? api.requestCancellation({
                            orderId: id,
                            expectedOrderUpdatedAt: o.updatedAt,
                            reason: v.reason,
                            message: v.details,
                            counterpartyMessage: v.details,
                            shareWithCounterparties: v.share === true,
                            clientReference: crypto.randomUUID(),
                          })
                        : api.openComplaint({
                            entitlementId: v.entitlementId,
                            category: v.reason,
                            details: v.details,
                            shareWithCounterparty: v.share === true,
                            clientReference: crypto.randomUUID(),
                          }),
                  )
                }
              >
                {dialog === "receipt" || dialog === "shop-receipt" ? (
                  <Form.Item
                    name="received"
                    valuePropName="checked"
                    rules={[
                      {
                        validator: (_, v) =>
                          v
                            ? Promise.resolve()
                            : Promise.reject(
                                Error("Confirm actual receipt first."),
                              ),
                      },
                    ]}
                  >
                    <Checkbox>
                      I have actually received and checked these items.
                    </Checkbox>
                  </Form.Item>
                ) : (
                  <>
                    {dialog === "complaint" && (
                      <Form.Item
                        name="entitlementId"
                        label="Shop concerned"
                        rules={[{ required: true }]}
                      >
                        <Select
                          options={(parties.data || []).map((p) => ({
                            value: p.id,
                            label: p.storeName,
                          }))}
                        />
                      </Form.Item>
                    )}
                    <Form.Item
                      name="reason"
                      label="Reason"
                      rules={[{ required: true }]}
                    >
                      {dialog === "complaint" ? (
                        <Select
                          options={[
                            "NOT_RECEIVED",
                            "DAMAGED",
                            "WRONG_ITEM",
                            "PAYMENT",
                            "OTHER",
                          ].map((v) => ({
                            value: v,
                            label: v.replaceAll("_", " "),
                          }))}
                        />
                      ) : (
                        <Input autoComplete="off" />
                      )}
                    </Form.Item>
                    <Form.Item
                      name="details"
                      label="Explain what happened"
                      rules={[{ required: true }]}
                    >
                      <Input.TextArea autoComplete="off" rows={4} />
                    </Form.Item>
                    <Form.Item name="share" valuePropName="checked">
                      <Checkbox>
                        Share these details with the other party.
                      </Checkbox>
                    </Form.Item>
                  </>
                )}
                <Button type="primary" htmlType="submit" loading={busy}>
                  Confirm request
                </Button>
              </Form>
            </Modal>
          </>
        )}
      </Resource>
    </section>
  );
}
