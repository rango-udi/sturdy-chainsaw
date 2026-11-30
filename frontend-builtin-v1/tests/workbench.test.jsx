// Copyright (C) 2026 cxtra contributors.
// SPDX-License-Identifier: AGPL-3.0-only
import React from "react";
import { beforeAll, beforeEach, afterEach, test, expect, vi } from "vitest";
import {
  render,
  screen,
  waitFor,
  cleanup,
  fireEvent,
  act,
} from "@testing-library/react";
import { parse } from "graphql";
import App from "../src/App";
import Admin from "../src/marketplace/Admin";
import { AdminOrders } from "../src/marketplace/AdminOrders";
import { SellerOrders } from "../src/marketplace/SellerOrders";
import { Seller } from "../src/marketplace/Seller";
import { Checkout } from "../src/marketplace/Cart";
import { graphql } from "../src/api/client";
vi.mock("../src/api/client", () => ({ graphql: vi.fn(), csrfToken: vi.fn(async()=>"test-csrf") }));
const product = {
  id: "product-1",
  name: "Forest Dragon Collector Card",
  category: { id: "cat-1", name: "Trading cards" },
  priceFrom: { amount: "125000", currency: "VND" },
  priceTo: { amount: "125000", currency: "VND" },
  variants: [{ id: "variant-1", name: "English edition" }],
  media: [],
};
let user, handlers, calls;
beforeAll(() => {
  window.matchMedia = () => ({
    matches: false,
    addListener() {},
    removeListener() {},
    addEventListener() {},
    removeEventListener() {},
  });
  globalThis.ResizeObserver = class {
    observe() {}
    unobserve() {}
    disconnect() {}
  };
  window.scrollTo = () => {};
  window.getComputedStyle = (
    (original) => (element) =>
      original(element)
  )(window.getComputedStyle);
});
beforeEach(() => {
  window.location.hash = "#/";
  sessionStorage.clear();
  user = null;
  calls = [];
  handlers = {
    products: { edges: [{ node: product }], hasNextPage: false },
    product,
    me: () => user,
    myCart: { ok: true, cart: { lines: [] } },
    setCartLine: { ok: true, cart: { lines: [] } },
  };
  graphql.mockImplementation(async (document, variables = {}) => {
    const field =
      parse(document).definitions[0].selectionSet.selections[0].name.value;
    calls.push({ field, variables });
    const response =
      typeof handlers[field] === "function"
        ? await handlers[field](variables)
        : handlers[field];
    return { data: { [field]: response ?? null } };
  });
});
afterEach(() => {
  cleanup();
  vi.clearAllMocks();
});
test("marketplace starts with real catalog cards and shopping navigation, without an API console", async () => {
  render(<App />);
  expect(screen.getByText(/Your next/)).toBeTruthy();
  expect(
    await screen.findByRole("heading", { name: product.name }),
  ).toBeTruthy();
  expect(screen.getAllByRole("link", { name: "Shop" }).length).toBeGreaterThan(0);
  expect(screen.queryByText("All operations")).toBeNull();
  expect(screen.queryByLabelText("GraphQL document")).toBeNull();
});
test("signed-in customer adds selected variant to existing cart quantity", async () => {
  user = { id: "customer-1", displayName: "Alex", role: "CUSTOMER" };
  window.location.hash = "#/product/product-1";
  handlers.myCart = {
    ok: true,
    cart: { lines: [{ variantId: "variant-1", quantity: 2 }] },
  };
  render(<App />);
  const add = await screen.findByRole("button", { name: /Add to bag/ });
  await waitFor(() =>
    expect(screen.queryByRole("button", { name: "Sign in" })).toBeNull(),
  );
  fireEvent.click(add);
  await waitFor(() =>
    expect(
      calls.some(
        (c) =>
          c.field === "setCartLine" &&
          c.variables.variantId === "variant-1" &&
          c.variables.quantity === 3,
      ),
    ).toBe(true),
  );
  expect(await screen.findByText("Added to your bag.")).toBeTruthy();
});
test("backend rejection is shown and is never presented as a successful add", async () => {
  user = { id: "customer-1", role: "CUSTOMER" };
  window.location.hash = "#/product/product-1";
  handlers.setCartLine = {
    ok: false,
    errors: [{ message: "This item is no longer available." }],
  };
  render(<App />);
  const add = await screen.findByRole("button", { name: /Add to bag/ });
  await waitFor(() =>
    expect(screen.queryByRole("button", { name: "Sign in" })).toBeNull(),
  );
  fireEvent.click(add);
  expect(
    await screen.findByText("This item is no longer available."),
  ).toBeTruthy();
  expect(screen.queryByText("Added to your bag.")).toBeNull();
});
test("guest bag opens a sign-in form rather than an operation editor", async () => {
  window.location.hash = "#/cart";
  render(<App />);
  const button = await screen.findByRole("button", {
    name: "Sign in to continue",
  });
  await waitFor(() => expect(button.disabled).toBe(false));
  fireEvent.click(button);
  expect(await screen.findByLabelText("Username or email")).toBeTruthy();
  expect(screen.getByLabelText("Password")).toBeTruthy();
  expect(calls.some((c) => c.field === "myCart")).toBe(false);
});
test("customer sees seller onboarding instead of another seller inventory", async () => {
  user = { id: "customer-1", role: "CUSTOMER" };
  window.location.hash = "#/seller";
  handlers.mySellerApplication = null;
  render(<App />);
  expect(
    await screen.findByRole("heading", { name: "Open your shop" }),
  ).toBeTruthy();
  expect(await screen.findByLabelText("Shop name")).toBeTruthy();
  expect(calls.some((c) => c.field === "myManagedProducts")).toBe(false);
});
test("an uncertain placement blocks another submission and offers reconciliation", async () => {
  const who = { id: "customer-1", email: "alex@example.test" };
  sessionStorage.setItem("cxtra-placement:customer-1", "client-reference-1");
  handlers.myCheckout = {
    ok: true,
    checkout: {
      cart: {
        lines: [{ variantId: "v1" }],
        totalPrice: { gross: { amount: "125000", currency: "VND" } },
        subtotalPrice: { gross: { amount: "125000", currency: "VND" } },
        shippingPrice: { gross: { amount: "0", currency: "VND" } },
        updatedAt: "2026-11-05T00:00:00Z",
      },
      shippingRequired: false,
      detailsComplete: true,
      missingFields: [],
      preparationIssues: [],
    },
  };
  handlers.addresses = [];
  handlers.publicConfig = { orders: { codEnabled: true, termsVersion: "v1" } };
  handlers.orderGovernancePolicy = { heldTransferEnabled: false };
  render(<Checkout user={who} cartChanged={() => {}} />);
  expect(
    await screen.findByText("An order request needs your attention"),
  ).toBeTruthy();
  expect(screen.getByRole("button", { name: /Place order/ }).disabled).toBe(
    true,
  );
  expect(calls.some((c) => c.field === "placeMyCodOrder")).toBe(false);
});

test("unknown order outcomes never clear the placement retry guard", async () => {
  const { unpack } = await import("../src/api/marketplace/request");
  try {
    unpack(
      {
        data: {
          placeMyCodOrder: {
            ok: false,
            placement: { status: "UNKNOWN" },
            errors: [
              {
                code: "ORDER_OUTCOME_UNKNOWN",
                message: "Check the order outcome.",
              },
            ],
          },
        },
      },
      "placeMyCodOrder",
    );
    throw Error("Expected the outcome guard");
  } catch (e) {
    expect(e.definitive).toBe(false);
  }
});

test("grading packages expose a real registration form and keep server rejection visible", async () => {
  user = { id: "customer-1", role: "CUSTOMER" };
  window.location.hash = "#/grading";
  handlers.gradingPackages = {
    items: [
      {
        code: "standard",
        name: "Standard grading",
        organization: "Partner",
        currency: "VND",
        feePerCard: "100000",
        handlingFee: "10000",
        minimumCards: 1,
        businessDaysMin: 10,
        businessDaysMax: 20,
        revision: 7,
      },
    ],
    hasNextPage: false,
  };
  handlers.publicConfig = {
    gradingSubmissions: {
      enabled: true,
      termsVersion: "terms-3",
      maxCards: 5,
      intakeInstructions: "Check physical references.",
      responsibilityNotice: "Declared values are your responsibility.",
    },
  };
  handlers.submitMyGradingSubmission = {
    ok: false,
    errors: [{ message: "This package is no longer available." }],
  };
  render(<App />);
  await waitFor(() =>
    expect(screen.queryByRole("button", { name: "Sign in" })).toBeNull(),
  );
  fireEvent.click(
    await screen.findByRole("button", { name: /Register cards/ }),
  );
  fireEvent.change(await screen.findByLabelText("Your card reference"), {
    target: { value: "CARD-001" },
  });
  fireEvent.change(screen.getByLabelText("Card name"), {
    target: { value: "Collector card" },
  });
  fireEvent.click(
    screen.getByRole("checkbox", {
      name: "I have reviewed and agree to these terms.",
    }),
  );
  fireEvent.click(screen.getByRole("button", { name: "Submit registration" }));
  expect(
    await screen.findByText("This package is no longer available."),
  ).toBeTruthy();
  const sent = calls.find(
    (c) => c.field === "submitMyGradingSubmission",
  ).variables;
  expect(sent.expectedPackageRevision).toBe(7);
  expect(sent.termsVersion).toBe("terms-3");
  expect(sent.cards[0].reference).toBe("CARD-001");
  expect(sent.acceptedTerms).toBe(true);
});

test("storage and grading details require a session before private queries", async () => {
  window.location.hash = "#/warehouse";
  render(<App />);
  expect(
    await screen.findByRole("button", { name: "Sign in to continue" }),
  ).toBeTruthy();
  expect(calls.some((c) => c.field === "myStorageHoldings")).toBe(false);
});

test("auction previews never expose live bidding or report a failed follow as saved", async () => {
  user = { id: "customer-1", role: "CUSTOMER" };
  window.location.hash = "#/auction-preview/preview-1";
  handlers.auctionPreview = {
    id: "preview-1",
    title: "Collection preview",
    store: { name: "Card shop" },
    product: { name: "Card" },
    source: "MANUAL",
    currency: "VND",
    configuration: {
      startingPrice: "500000",
      bidIncrement: "10000",
      participationTerms: "Read the terms.",
    },
  };
  handlers.followAuctionPreview = {
    ok: false,
    errors: [{ message: "Following is currently disabled." }],
  };
  render(<App />);
  await waitFor(() =>
    expect(screen.queryByRole("button", { name: "Sign in" })).toBeNull(),
  );
  fireEvent.click(
    await screen.findByRole("button", { name: "Follow this preview" }),
  );
  expect(
    await screen.findByText("Following is currently disabled."),
  ).toBeTruthy();
  expect(screen.queryByRole("button", { name: /Place bid/ })).toBeNull();
  expect(screen.queryByText("Your changes have been saved.")).toBeNull();
});

test("community publishing sends a stable reference and never retries an uncertain write", async () => {
  user={id:"customer-1",role:"CUSTOMER",displayName:"Alex"};
  window.location.hash="#/buying";
  const sent=[];
  const fetchMock=vi.spyOn(globalThis,"fetch").mockImplementation(async(url,options={})=>{
    if(options.method==="POST") {sent.push(JSON.parse(options.body)); throw new Error("Lost response");}
    return {ok:true,json:async()=>({items:[],total:0,page:1,pageSize:10})};
  });
  try {
    render(<App />);
    await waitFor(()=>expect(screen.queryByRole("button",{name:"Sign in"})).toBeNull());
    fireEvent.click(screen.getByRole("button",{name:"Create a post"}));
    fireEvent.change(await screen.findByRole("textbox",{name:"Post title"}),{target:{value:"Looking for a first edition"}});
    fireEvent.change(screen.getByRole("textbox",{name:"Post body"}),{target:{value:"English edition in good condition."}});
    fireEvent.click(screen.getByRole("button",{name:"Publish",exact:true}));
    await screen.findAllByText("We could not confirm your update. Refresh the conversation before trying again.");
    expect(sent.length).toBe(1);
    expect(sent[0].title).toBe("Looking for a first edition");
    expect(sent[0].clientReference).toMatch(/^[0-9a-f-]{36}$/);
    expect(screen.getByRole("textbox",{name:"Post title"}).value).toBe("Looking for a first edition");
  } finally {fetchMock.mockRestore();}
});

test("storage extension quotations preserve decimal precision and reject invalid duration", async () => {
  const { extensionFee } = await import(
    "../src/marketplace/WarehouseExtension"
  );
  expect(extensionFee("0.10", 3)).toBe("0.30");
  expect(extensionFee("10000000000000001", 7)).toBe("70000000000000007");
  expect(() => extensionFee("1.0", 1.5)).toThrow();
});

test("favorite reads server state, fills the heart and can be removed without leaving the page", async () => {
  user = { id: "customer-1", role: "CUSTOMER" };
  window.location.hash = "#/product/product-1";
  handlers.isFavorite = true;
  handlers.setFavorite = { ok: true };
  render(<App />);
  const button = await screen.findByRole("button", {
    name: "Saved to favorites",
  });
  await waitFor(() => expect(button.disabled).toBe(false));
  expect(button.getAttribute("aria-pressed")).toBe("true");
  expect(button.className).toContain("is-saved");
  fireEvent.click(button);
  await waitFor(() =>
    expect(calls.some((c) => c.field === "setFavorite")).toBe(true),
  );
  expect(calls.find((c) => c.field === "setFavorite").variables.saved).toBe(
    false,
  );
  await waitFor(() =>
    expect(button.getAttribute("aria-pressed")).toBe("false"),
  );
  expect(button.className).toContain("is-pulsing");
  expect(window.location.hash).toBe("#/product/product-1");
});

test("cart quantity uses the mutation result in place and keeps the row mounted", async () => {
  const { Cart } = await import("../src/marketplace/Cart");
  const line = {
    variantId: "v1",
    productId: "product-1",
    productName: "Collector Card",
    name: "Edition",
    quantity: 1,
    unitPrice: { gross: { amount: "100", currency: "VND" } },
    totalPrice: { gross: { amount: "100", currency: "VND" } },
  };
  const totals = {
    subtotalPrice: { gross: { amount: "100", currency: "VND" } },
    shippingPrice: { gross: { amount: "0", currency: "VND" } },
    totalPrice: { gross: { amount: "100", currency: "VND" } },
  };
  handlers.myCart = { ok: true, cart: { ...totals, lines: [line] } };
  let finish;
  handlers.setCartLine = () =>
    new Promise((resolve) => {
      finish = resolve;
    });
  render(<Cart cartChanged={() => {}} />);
  const row = (
    await screen.findByRole("heading", { name: "Collector Card" })
  ).closest("article");
  const input = screen.getByRole("spinbutton", {
    name: "Quantity for Collector Card",
  });
  fireEvent.change(input, { target: { value: "2" } });
  await waitFor(() => expect(finish).toBeTruthy());
  expect(
    screen.getByRole("heading", { name: "Collector Card" }).closest("article"),
  ).toBe(row);
  finish({ ok: true, cart: { ...totals, lines: [{ ...line, quantity: 2 }] } });
  await waitFor(() => expect(input.value).toBe("2"));
  expect(
    screen.getByRole("heading", { name: "Collector Card" }).closest("article"),
  ).toBe(row);
  expect(calls.filter((c) => c.field === "myCart").length).toBe(1);
});

test("image routing covers Saleor relative media, internal thumbnails and fallback originals", async () => {
  const { imageUrl, ProductImage } = await import("../src/marketplace/shared");
  expect(imageUrl("/media/card.jpg")).toBe("/saleor-media/card.jpg");
  expect(imageUrl("http://saleor:18472/thumbnail/abc/256/")).toBe(
    "/saleor-thumbnail/abc/256/",
  );
  expect(imageUrl("javascript:alert(1)")).toBe(null);
  const { rerender } = render(
    <ProductImage
      product={{
        name: "Card",
        thumbnailUrl: "/thumbnail/abc/256/",
        media: [{ url: "/media/card.jpg" }],
      }}
    />,
  );
  fireEvent.error(screen.getByRole("img"));
  expect(screen.getByRole("img").getAttribute("src")).toBe(
    "/saleor-media/card.jpg",
  );
  fireEvent.error(screen.getByRole("img"));
  expect(screen.getByText("Image unavailable")).toBeTruthy();
  rerender(
    <ProductImage
      product={{ name: "New card", thumbnailUrl: "/media/new.jpg" }}
    />,
  );
  expect(await screen.findByRole("img", { name: "New card" })).toBeTruthy();
});

test("all navigation categories have current indicators and input history is opted out", async () => {
  window.location.hash = "#/grading";
  handlers.gradingPackages = { items: [], hasNextPage: false };
  render(<App />);
  expect(
    screen
      .getByRole("navigation", { name: "Marketplace" })
      .querySelector('[aria-current="page"]').textContent,
  ).toContain("Grading");
  expect(
    screen.queryByRole("textbox", { name: "Search marketplace" }),
  ).toBeNull();
  fireEvent.click(screen.getByRole("tab", { name: "My submissions" }));
  expect(
    await screen.findByRole("heading", {
      name: "Sign in to continue.",
    }),
  ).toBeTruthy();
});

const auctionFixture = {
  id: "a1",
  title: "First edition auction",
  product: { name: "First edition", storeName: "Card shop" },
  currency: "VND",
  terms: "Published terms.",
  status: "AWAITING_PAYMENT",
  revision: 3,
  startingPrice: "100",
  bidIncrement: "10",
  buyerFee: "5",
  guaranteeAmount: "20",
  currentAmount: "120",
  nextMinimum: "130",
  bidCount: 2,
  startsAt: "2026-11-05T00:00:00Z",
  endsAt: "2026-11-05T02:00:00Z",
  paymentHours: 24,
  isOwner: false,
  offers: [],
  biddingOpen: false,
  myOffer: {
    id: "offer-1",
    kind: "WINNER",
    status: "PAYMENT_DUE",
    amount: "120",
    fee: "5",
    total: "125",
    expiresAt: "2099-01-01T00:00:00Z",
    paymentExpired: false,
  },
};

test("winner explicitly confirms simulated payment and backend failure remains visible", async () => {
  user = { id: "customer-1", role: "CUSTOMER" };
  window.location.hash = "#/auction/a1";
  handlers.marketplaceAuction = auctionFixture;
  handlers.actOnMarketplaceAuction = {
    ok: false,
    errors: [{ message: "Payment deadline has passed." }],
  };
  render(<App />);
  fireEvent.click(
    await screen.findByRole("button", { name: "Simulate payment and confirm" }),
  );
  expect(
    (await screen.findAllByText("Confirm simulated payment?")).length,
  ).toBeGreaterThan(0);
  fireEvent.click(screen.getByRole("button", { name: "OK" }));
  expect(await screen.findByText("Payment deadline has passed.")).toBeTruthy();
  const sent = calls.find(
    (c) => c.field === "actOnMarketplaceAuction",
  ).variables;
  expect(sent.action).toBe("PAY_SIMULATED");
  expect(sent.offerId).toBe("offer-1");
  expect(sent.simulationAccepted).toBe(true);
  expect(sent.expectedRevision).toBe(3);
});

test("SCO requires renewed consent and a lost response preserves the exact retry payload", async () => {
  user = { id: "customer-1", role: "CUSTOMER" };
  window.location.hash = "#/auction/a1";
  handlers.marketplaceAuction = {
    ...auctionFixture,
    status: "SCO_OFFERED",
    myOffer: { ...auctionFixture.myOffer, kind: "SCO", status: "OFFERED" },
  };
  handlers.actOnMarketplaceAuction = () => {
    throw Error("Lost response");
  };
  render(<App />);
  const accept = await screen.findByRole("button", { name: "Accept SCO" });
  expect(accept.disabled).toBe(true);
  fireEvent.click(
    screen.getByRole("checkbox", {
      name: "I accept these terms and reconfirm the simulated guarantee.",
    }),
  );
  fireEvent.click(accept);
  fireEvent.click(await screen.findByRole("button", { name: "OK" }));
  await screen.findByText("The action outcome needs checking");
  expect(accept.disabled).toBe(true);
  fireEvent.click(
    screen.getByRole("button", { name: "Check / replay request" }),
  );
  await waitFor(() =>
    expect(
      calls.filter((c) => c.field === "actOnMarketplaceAuction").length,
    ).toBe(2),
  );
  const requests = calls.filter((c) => c.field === "actOnMarketplaceAuction");
  expect(requests[0].variables).toEqual(requests[1].variables);
  expect(requests[0].variables.guaranteeAccepted).toBe(true);
});

const notificationCategories = [
  {
    id: "ORDERS",
    label: "Orders",
    description: "Order status",
    totalCount: 1,
    unreadCount: 1,
    enabled: true,
  },
  {
    id: "AUCTIONS",
    label: "Auctions",
    description: "Bids and second chances",
    totalCount: 1,
    unreadCount: 1,
    enabled: true,
  },
  {
    id: "SELLER_NEWS",
    label: "Shop news",
    description: "Followed shops",
    totalCount: 0,
    unreadCount: 0,
    enabled: true,
  },
];
function notificationHandlers() {
  handlers.myNotificationSummary = {
    unreadCount: 2,
    latestId: "11",
    categories: notificationCategories,
  };
  handlers.myNotifications = {
    items: [
      {
        id: "11",
        category: "AUCTIONS",
        kind: "AUCTION_OFFER_OFFERED",
        title: "You received a second chance offer",
        body: "Review your own offer and deadline.",
        target: "/auction/a1",
        createdAt: "2026-11-06T00:00:00Z",
        readAt: null,
      },
    ],
    hasNextPage: false,
    latestId: "11",
  };
  handlers.myNotificationSubscriptions = { items: [], hasNextPage: false };
}

test("notification center has a shared guest gate and makes no private inbox requests", async () => {
  window.location.hash = "#/notifications";
  render(<App />);
  expect(
    await screen.findByRole("heading", {
      name: "Stay up to date.",
    }),
  ).toBeTruthy();
  expect(
    calls.some(
      (c) =>
        c.field === "myNotifications" || c.field === "myNotificationSummary",
    ),
  ).toBe(false);
});

test("customer notification inbox displays categories, unread badge and read/unread toggles", async () => {
  user = { id: "customer-1", role: "CUSTOMER" };
  window.location.hash = "#/notifications";
  notificationHandlers();
  handlers.markNotificationRead = (values) => {
    handlers.myNotifications = {
      ...handlers.myNotifications,
      items: handlers.myNotifications.items.map((n) => ({
        ...n,
        readAt: values.read ? "2026-11-06T01:00:00Z" : null,
      })),
    };
    return { ok: true };
  };
  render(<App />);
  expect(
    await screen.findByRole("heading", { name: "Notification center" }),
  ).toBeTruthy();
  expect(
    await screen.findByRole("link", { name: "Notifications (2 unread)" }),
  ).toBeTruthy();
  expect(screen.queryByRole("tab", { name: "Publish shop news" })).toBeNull();
  fireEvent.click(await screen.findByRole("button", { name: "Mark read" }));
  fireEvent.click(await screen.findByRole("button", { name: "Mark unread" }));
  await waitFor(() =>
    expect(calls.filter((c) => c.field === "markNotificationRead").length).toBe(
      2,
    ),
  );
  expect(
    calls
      .filter((c) => c.field === "markNotificationRead")
      .map((c) => c.variables.read),
  ).toEqual([true, false]);
});

test("notification filters and bulk read send the selected category and snapshot bound", async () => {
  user = { id: "customer-1", role: "CUSTOMER" };
  window.location.hash = "#/notifications";
  notificationHandlers();
  handlers.markNotificationsRead = { ok: true };
  render(<App />);
  await screen.findByRole("heading", { name: "Notification center" });
  fireEvent.mouseDown(
    await screen.findByRole("combobox", { name: "Notification category" }),
  );
  fireEvent.click(await screen.findByText("Auctions (1 unread)"));
  await waitFor(() =>
    expect(
      calls.some(
        (c) =>
          c.field === "myNotifications" && c.variables.category === "AUCTIONS",
      ),
    ).toBe(true),
  );
  fireEvent.click(screen.getByRole("checkbox", { name: "Unread only" }));
  await waitFor(() =>
    expect(
      calls.some(
        (c) => c.field === "myNotifications" && c.variables.unreadOnly,
      ),
    ).toBe(true),
  );
  fireEvent.click(
    screen.getByRole("button", { name: "Mark category as read" }),
  );
  await waitFor(() =>
    expect(calls.some((c) => c.field === "markNotificationsRead")).toBe(true),
  );
  expect(
    calls.find((c) => c.field === "markNotificationsRead").variables,
  ).toEqual({ upToId: "11", category: "AUCTIONS" });
});

test("notification following and preferences call owner scoped mutations", async () => {
  user = { id: "seller-1", role: "SELLER" };
  window.location.hash = "#/notifications";
  notificationHandlers();
  handlers.myNotificationSubscriptions = {
    items: [
      {
        id: "3",
        kind: "STORE",
        objectId: "shop-1",
        label: "Followed shop",
        target: "/shop/cards",
      },
    ],
    hasNextPage: false,
  };
  handlers.setNotificationSubscription = { ok: true };
  handlers.setNotificationPreference = { ok: true };
  render(<App />);
  fireEvent.click(await screen.findByRole("tab", { name: "Following" }));
  fireEvent.click(await screen.findByRole("button", { name: "Unfollow" }));
  await waitFor(() =>
    expect(calls.some((c) => c.field === "setNotificationSubscription")).toBe(
      true,
    ),
  );
  expect(
    calls.find((c) => c.field === "setNotificationSubscription").variables,
  ).toEqual({ kind: "STORE", objectId: "shop-1", followed: false });
  fireEvent.click(screen.getByRole("tab", { name: "Preferences" }));
  fireEvent.click(
    await screen.findByRole("switch", { name: "Receive Auctions" }),
  );
  await waitFor(() =>
    expect(calls.some((c) => c.field === "setNotificationPreference")).toBe(
      true,
    ),
  );
  expect(
    calls.find((c) => c.field === "setNotificationPreference").variables,
  ).toEqual({ category: "AUCTIONS", enabled: false });
});

test("seller shop news retains the exact publishing request after a lost response", async () => {
  user = { id: "seller-1", role: "SELLER" };
  window.location.hash = "#/notifications";
  notificationHandlers();
  handlers.myStore = {
    id: "store-1",
    name: "My shop",
    isActive: true,
    isSuspended: false,
  };
  handlers.storeNews = { items: [], hasNextPage: false };
  handlers.publishMyStoreNews = () => {
    throw Error("Response lost");
  };
  render(<App />);
  fireEvent.click(
    await screen.findByRole("tab", { name: "Publish shop news" }),
  );
  fireEvent.change(await screen.findByLabelText("Update title"), {
    target: { value: "A new collection" },
  });
  fireEvent.change(screen.getByLabelText("Shop update"), {
    target: { value: "New collectibles arrive this week." },
  });
  fireEvent.click(screen.getByRole("button", { name: "Publish shop update" }));
  fireEvent.click(
    await screen.findByRole("button", { name: "Check / replay publish" }),
  );
  await waitFor(() =>
    expect(calls.filter((c) => c.field === "publishMyStoreNews").length).toBe(
      2,
    ),
  );
  const sent = calls.filter((c) => c.field === "publishMyStoreNews");
  expect(sent[0].variables).toEqual(sent[1].variables);
  expect(sent[0].variables.clientReference).toMatch(/^[0-9a-f-]{36}$/);
});

test("product update follow toggles without changing favorite state", async () => {
  user = { id: "customer-1", role: "CUSTOMER" };
  window.location.hash = "#/product/product-1";
  handlers.isFavorite = false;
  handlers.isNotificationFollowed = false;
  handlers.setNotificationSubscription = { ok: true };
  render(<App />);
  const button = await screen.findByRole("button", {
    name: "Follow product updates",
  });
  await waitFor(() => expect(button.disabled).toBe(false));
  fireEvent.click(button);
  expect(
    await screen.findByRole("button", { name: "Following product updates" }),
  ).toBeTruthy();
  expect(
    calls.find((c) => c.field === "setNotificationSubscription").variables,
  ).toEqual({ kind: "PRODUCT", objectId: "product-1", followed: true });
  expect(calls.some((c) => c.field === "setFavorite")).toBe(false);
});

test("replaying an already withdrawn shop announcement never reports it as newly published", async () => {
  user = { id: "seller-1", role: "SELLER" };
  window.location.hash = "#/notifications";
  notificationHandlers();
  handlers.myStore = {
    id: "store-1",
    name: "My shop",
    isActive: true,
    isSuspended: false,
  };
  handlers.storeNews = { items: [], hasNextPage: false };
  handlers.publishMyStoreNews = {
    ok: true,
    changed: false,
    news: { id: "old-1", published: false },
  };
  render(<App />);
  fireEvent.click(
    await screen.findByRole("tab", { name: "Publish shop news" }),
  );
  fireEvent.change(await screen.findByLabelText("Update title"), {
    target: { value: "Existing update" },
  });
  fireEvent.change(screen.getByLabelText("Shop update"), {
    target: { value: "Previously submitted body" },
  });
  fireEvent.click(screen.getByRole("button", { name: "Publish shop update" }));
  expect(
    await screen.findByText(
      "This update was withdrawn. It has not been republished.",
    ),
  ).toBeTruthy();
  expect(
    screen.queryByText(
      "Shop update published. Notification delivery to followers is queued.",
    ),
  ).toBeNull();
});

test("guest can browse public auctions without seller creation or workspace tabs", async () => {
  window.location.hash = "#/auctions";
  handlers.marketplaceAuctions = { items: [], hasNextPage: false };
  render(<App />);
  expect(await screen.findByText("No auctions published yet.")).toBeTruthy();
  expect(screen.queryByText("Create an auction")).toBeNull();
  expect(screen.queryByRole("complementary", {name: "Switch workspace"})).toBeNull();
  expect(calls.some(c => c.field === "marketplaceAuctions")).toBe(true);
});

test("seller sees auction creation, persistent Bag and two workspace choices", async () => {
  user = { id: "seller-1", role: "SELLER" };
  window.location.hash = "#/auctions";
  handlers.marketplaceAuctions = { items: [], hasNextPage: false };
  render(<App />);
  expect(
    await screen.findByRole("link", { name: /Create an auction/ }),
  ).toBeTruthy();
  const nav = screen.getByRole("navigation", { name: "Marketplace" });
  expect(nav.querySelector('a[href="#/cart"]')).toBeNull();
  expect(document.querySelector('header a[href="#/cart"]')).toBeTruthy();
  expect(screen.getByRole("complementary", {name:"Switch workspace"}).querySelectorAll("a").length).toBe(2);
  expect(document.querySelector("header form")).toBeNull();
});

test("catalog search is local and floating bag stays visible on browse and product detail", async () => {
  window.location.hash = "#/browse";
  render(<App />);
  const search = await screen.findByRole("textbox", {
    name: "Search products",
  });
  expect(search.getAttribute("autocomplete")).toBe("off");
  fireEvent.change(search, { target: { value: "Forest" } });
  fireEvent.click(screen.getByRole("button", { name: "Search" }));
  await waitFor(() =>
    expect(
      calls.some(
        (c) => c.field === "products" && c.variables.search === "Forest",
      ),
    ).toBe(true),
  );
  expect(screen.getByRole("link", { name: "Open shopping bag" })).toBeTruthy();
  fireEvent.click(await screen.findByRole("heading", { name: product.name }));
  await screen.findByRole("button", { name: "Add to bag" });
  expect(screen.getByRole("link", { name: "Open shopping bag" })).toBeTruthy();
});

test("product pagination is duplicated above and below and jumps through opaque cursors", async () => {
  window.location.hash = "#/browse";
  handlers.products = (v) => {
    const n = v.after ? Number(v.after.split("-")[1]) + 1 : 1;
    return {
      edges: [
        { node: { ...product, id: `p-${n}`, name: `Collection page ${n}` } },
      ],
      hasNextPage: n < 3,
      endCursor: `cursor-${n}`,
      totalCount: 72,
    };
  };
  render(<App />);
  await screen.findByRole("heading", { name: "Collection page 1" });
  expect(screen.getAllByText("Page 1 of 3").length).toBe(2);
  const top = document.querySelector('[aria-label="Product pagination top"]');
  fireEvent.click(top.querySelector('[title="3"]'));
  expect(
    await screen.findByRole("heading", { name: "Collection page 3" }),
  ).toBeTruthy();
  expect(
    calls.filter((c) => c.field === "products").map((c) => c.variables.after),
  ).toEqual([undefined, "cursor-1", "cursor-2"]);
  fireEvent.click(document.querySelector('[aria-label="Product pagination top"]').querySelector('[title="Previous Page"]'));
  expect(
    await screen.findByRole("heading", { name: "Collection page 2" }),
  ).toBeTruthy();
  expect(screen.getAllByText("Page 2 of 3").length).toBe(2);
});

function readyCheckout() {
  handlers.myCheckout = {
    ok: true,
    checkout: {
      cart: {
        lines: [{ variantId: "v1", productName: "Card", quantity: 1 }],
        totalPrice: { gross: { amount: "100", currency: "VND" } },
        subtotalPrice: { gross: { amount: "100", currency: "VND" } },
        shippingPrice: { gross: { amount: "0", currency: "VND" } },
        updatedAt: "2026-11-06T00:00:00Z",
      },
      email: "customer@example.test",
      shippingRequired: true,
      shippingAddress: {
        firstName: "Amber",
        lastName: "Collector",
        streetAddress1: "1 Sample Street",
        city: "Ho Chi Minh City",
      },
      selectedOptionName: "Seller arranged shipping",
      detailsComplete: true,
      missingFields: [],
      preparationIssues: [],
    },
  };
  handlers.addresses = [];
  handlers.publicConfig = { orders: { codEnabled: true, termsVersion: "v1" } };
  handlers.orderGovernancePolicy = { heldTransferEnabled: false };
  handlers.myCheckoutSellerDelivery = {
    enabled: true,
    complete: true,
    groups: [
      {
        store_id: 1,
        store_name: "Card shop",
        selected_id: 1,
        options: [
          {
            id: 1,
            name: "GHN recipient pays",
            carrier: {
              name: "GHN",
              tracking_url: "https://ghn.vn/blogs/trang-thai-don-hang",
            },
            fee_notice: "Recipient pays actual carrier fees separately.",
            instructions: "Vietnam delivery",
            revision: 1,
          },
        ],
      },
    ],
  };
}

test("checkout only reaches review when delivery details are complete and returns to editing", async () => {
  readyCheckout();
  render(
    <Checkout
      user={{ id: "customer-1", email: "customer@example.test" }}
      cartChanged={() => {}}
    />,
  );
  const button = await screen.findByRole("button", {
    name: "Continue to review",
  });
  fireEvent.click(button);
  expect(
    await screen.findByRole("button", { name: "Back to delivery & payment" }),
  ).toBeTruthy();
  expect(document.querySelector(".checkout-forms").hidden).toBe(true);
  expect(
    screen.getByText("Recipient pays actual carrier fees separately."),
  ).toBeTruthy();
  fireEvent.click(
    screen.getByRole("button", { name: "Back to delivery & payment" }),
  );
  expect(document.querySelector(".checkout-forms").hidden).toBe(false);
});

test("checkout requires published seller choice before review and sends the server revision", async () => {
  readyCheckout();
  handlers.myCheckoutSellerDelivery = {
    ...handlers.myCheckoutSellerDelivery,
    complete: false,
    groups: handlers.myCheckoutSellerDelivery.groups.map((g) => ({
      ...g,
      selected_id: null,
    })),
  };
  handlers.selectMySellerDelivery = { ok: true };
  render(
    <Checkout
      user={{ id: "customer-1", email: "customer@example.test" }}
      cartChanged={() => {}}
    />,
  );
  expect(
    (await screen.findByRole("button", { name: "Continue to review" })).disabled,
  ).toBe(true);
  fireEvent.mouseDown(
    screen.getByRole("combobox", {
      name: "Delivery arrangement for Card shop",
    }),
  );
  fireEvent.click(await screen.findByText("GHN recipient pays"));
  await waitFor(() =>
    expect(calls.some((c) => c.field === "selectMySellerDelivery")).toBe(true),
  );
  expect(
    calls.find((c) => c.field === "selectMySellerDelivery").variables,
  ).toEqual({ optionId: 1, expectedRevision: 1 });
  expect(calls.some((c) => c.field === "placeMyCodOrder")).toBe(false);
});


test("guest reads the public community and is invited to sign in before posting", async () => {
  window.location.hash = "#/buying";
  const fetchMock=vi.spyOn(globalThis,"fetch").mockResolvedValue({ok:true,json:async()=>({items:[],total:0,page:1,pageSize:10})});
  try {
    render(<App />);
    expect(await screen.findByRole("heading",{name:"What are you looking for?"})).toBeTruthy();
    expect(await screen.findByText("No conversations match your search.")).toBeTruthy();
    expect(fetchMock.mock.calls.some(([url])=>String(url).startsWith("/api/community/"))).toBe(true);
    fireEvent.click(screen.getByRole("button",{name:"Create a post"}));
    expect(await screen.findByRole("button",{name:"Sign in to continue"})).toBeTruthy();
    expect(screen.queryByRole("textbox",{name:"Post title"})).toBeNull();
  } finally {fetchMock.mockRestore();}
});

test("account can mark an owned address as default", async () => {
  user = {id: "customer-1", role: "CUSTOMER", displayName: "Amber", email: "account@example.test"};
  window.location.hash = "#/account";
  handlers.addresses = [{id: "1", recipient: "Amber", streetLine1: "1 Street", city: "HCM", country: "VN", isDefault: false}];
  handlers.saveAddress = () => {handlers.addresses[0].isDefault = true; return {ok: true};};
  render(<App />);
  fireEvent.click(await screen.findByRole("button", {name: "Set as default"}));
  expect(await screen.findByText("Default address")).toBeTruthy();
  expect(calls.find(c => c.field === "saveAddress").variables).toEqual({id: 1, input: {isDefault: true}});
});

test("review shows thumbnails and places the exact reviewed order once", async () => {
  readyCheckout();
  handlers.myCheckout.checkout.cart.lines[0] = {variantId: "v1", productId: "p1", productName: "Amber Card", name: "First edition", quantity: 2,
    thumbnailUrl: "https://example.test/card.jpg", unitPrice: {gross: {amount: "50", currency: "VND"}}, totalPrice: {gross: {amount: "100", currency: "VND"}}};
  handlers.placeMyCodOrder = {ok: true, placement: {order: {id: "order-1"}}};
  const changed = vi.fn();
  render(<Checkout user={{id: "customer-1", email: "customer@example.test"}} cartChanged={changed} />);
  fireEvent.click(await screen.findByRole("button", {name: "Continue to review"}));
  expect(await screen.findByText("Amber Card")).toBeTruthy();
  expect(screen.getByAltText("Amber Card").getAttribute("src")).toBe("https://example.test/card.jpg");
  expect(screen.getByText(/Quantity: 2/)).toBeTruthy();
  const place = screen.getByRole("button", {name: /Place order/});
  expect(place.disabled).toBe(true);
  fireEvent.click(screen.getByRole("checkbox", {name: /I agree to the order terms/}));
  fireEvent.click(place);
  await waitFor(() => expect(window.location.hash).toBe("#/order/order-1"));
  const submitted = calls.filter(c => c.field === "placeMyCodOrder");
  expect(submitted.length).toBe(1);
  expect(submitted[0].variables).toMatchObject({acceptedTerms: true, currency: "VND", expectedTotal: "100", expectedUpdatedAt: "2026-11-06T00:00:00Z", termsVersion: "v1"});
  expect(sessionStorage.getItem("cxtra-placement:customer-1")).toBeNull();
  expect(changed).toHaveBeenCalledOnce();
});

test("product detail links the authoritative shop and public seller", async () => {
  window.location.hash = "#/product/product-1";
  handlers.product = {...product, store: {id:"1", slug:"amber-cards", name:"Amber Cards", description:"Independent card shop", seller:{displayName:"Amber Seller", username:"amber_seller"}}};
  render(<App />);
  expect(await screen.findByText("Sold by Amber Seller")).toBeTruthy();
  expect(screen.getByRole("link", {name: "Visit shop"}).getAttribute("href")).toBe("#/shop/amber-cards");
});

test("checkout automatically persists registered email and selects the default saved address", async () => {
  readyCheckout();
  const checkout = handlers.myCheckout.checkout;
  checkout.email = null;
  checkout.shippingAddress = null;
  checkout.billingAddress = null;
  checkout.cart.updatedAt = "revision-0";
  handlers.addresses = [{id: "7", isDefault: true, label: "Home", recipient: "Amber Collector", streetLine1: "7 Street", city: "HCM"}];
  handlers.setMyCheckoutEmail = ({email, expectedUpdatedAt}) => {
    expect(expectedUpdatedAt).toBe("revision-0");
    checkout.email = email; checkout.cart.updatedAt = "revision-1";
    return {ok: true};
  };
  handlers.setMyCheckoutAddress = ({kind, expectedUpdatedAt}) => {
    expect(expectedUpdatedAt).toBe(kind === "BILLING" ? "revision-1" : "revision-2");
    checkout[kind === "BILLING" ? "billingAddress" : "shippingAddress"] = {firstName:"Amber", lastName:"Collector", streetAddress1:"7 Street", city:"HCM"};
    checkout.cart.updatedAt = kind === "BILLING" ? "revision-2" : "revision-3";
    return {ok: true};
  };
  render(<React.StrictMode><Checkout user={{id:"customer-1", email:"account@example.test"}} cartChanged={() => {}} /></React.StrictMode>);
  expect(await screen.findByDisplayValue("account@example.test")).toBeTruthy();
  expect(screen.getByText("Home · 7 Street, HCM (Default)")).toBeTruthy();
  expect(calls.filter(c => c.field === "setMyCheckoutEmail").length).toBe(1);
  const addresses = calls.filter(c => c.field === "setMyCheckoutAddress");
  expect(addresses.length).toBe(2);
  expect(addresses[0].variables).toMatchObject({addressId: "7", firstName:"Amber", lastName:"Collector", kind:"BILLING"});
});

test("default-address rejection keeps manual checkout forms available", async () => {
  readyCheckout();
  handlers.myCheckout.checkout.billingAddress = null;
  handlers.addresses = [{id:"7", isDefault:true, recipient:"Amber Collector", label:"Home", streetLine1:"7 Street", city:"HCM"}];
  handlers.setMyCheckoutAddress = {ok:false, errors:[{code:"CHECKOUT_ADDRESS_INVALID", message:"Please check the postal code."}]};
  render(<Checkout user={{id:"customer-1", email:"customer@example.test"}} cartChanged={() => {}} />);
  expect(await screen.findByText("Please check the postal code.")).toBeTruthy();
  expect(screen.getByRole("button", {name:"Use this address"})).toBeTruthy();
  expect(screen.getByRole("button", {name:"Update contact email"})).toBeTruthy();
  expect(calls.filter(c=>c.field === "setMyCheckoutAddress").length).toBe(1);
});

test("complete reviewed order explains disabled ordering when all payment methods are off", async () => {
  readyCheckout();
  handlers.publicConfig.orders.codEnabled = false;
  render(<Checkout user={{id:"customer-1", email:"customer@example.test"}} cartChanged={()=>{}} />);
  fireEvent.click(await screen.findByRole("button", {name:"Continue to review"}));
  fireEvent.click(await screen.findByRole("checkbox", {name:/I agree to the order terms/}));
  expect(screen.getByText("Ordering is currently unavailable because no payment method is enabled. Contact the platform operator.")).toBeTruthy();
  expect(screen.getByText(/Payment: No payment method available/)).toBeTruthy();
  expect(screen.getByRole("button", {name:/Place order/}).disabled).toBe(true);
  expect(calls.some(c=>c.field === "placeMyCodOrder")).toBe(false);
});

test("checkout chooses enabled held transfer instead of disabled COD", async () => {
  readyCheckout();
  handlers.publicConfig.orders.codEnabled = false;
  handlers.orderGovernancePolicy = {enabled:true, heldTransferEnabled:true, transferInstructions:"Operator transfer terms"};
  handlers.placeMyHeldTransferOrder = {ok:true, placement:{order:{id:"held-order-1"}}};
  render(<Checkout user={{id:"customer-1", email:"customer@example.test"}} cartChanged={()=>{}} />);
  expect(await screen.findByText("Operator transfer terms")).toBeTruthy();
  fireEvent.click(screen.getByRole("button", {name:"Continue to review"}));
  fireEvent.click(screen.getByRole("checkbox", {name:/I agree to the order terms/}));
  fireEvent.click(screen.getByRole("button", {name:/Place order/}));
  await waitFor(()=>expect(window.location.hash).toBe("#/order/held-order-1"));
  expect(calls.filter(c=>c.field === "placeMyHeldTransferOrder").length).toBe(1);
  expect(calls.some(c=>c.field === "placeMyCodOrder")).toBe(false);
});

test("pending order can be reconciled after native checkout has already been consumed", async () => {
  readyCheckout();
  handlers.myCheckout = {ok:true, checkout:null};
  handlers.myPendingOrderPlacement = {clientReference:"pending-reference", status:"UNKNOWN"};
  handlers.reconcileMyOrderPlacement = {ok:true, placement:{status:"CREATED", order:{id:"recovered-order"}}};
  sessionStorage.setItem("cxtra-placement:customer-1", "pending-reference");
  const changed=vi.fn();
  render(<Checkout user={{id:"customer-1", email:"customer@example.test"}} cartChanged={changed} />);
  fireEvent.click(await screen.findByRole("button", {name:"Check order status"}));
  await waitFor(()=>expect(window.location.hash).toBe("#/order/recovered-order"));
  expect(sessionStorage.getItem("cxtra-placement:customer-1")).toBeNull();
  expect(changed).toHaveBeenCalledOnce();
  expect(calls.some(c=>c.field === "placeMyCodOrder")).toBe(false);
});

test("pending order recovery stays accessible during a Saleor checkout read outage", async () => {
  readyCheckout();
  handlers.myCheckout = {ok:false, errors:[{code:"PROVIDER_UNAVAILABLE",message:"The external service is temporarily unavailable."}]};
  handlers.myCheckoutSellerDelivery = ()=>{throw Error("Delivery lookup unavailable");};
  handlers.myPendingOrderPlacement = {clientReference:"pending-reference", status:"UNKNOWN"};
  handlers.reconcileMyOrderPlacement = {ok:false, errors:[{code:"PROVIDER_UNAVAILABLE",message:"The external service is temporarily unavailable."}]};
  sessionStorage.setItem("cxtra-placement:customer-1", "pending-reference");
  render(<Checkout user={{id:"customer-1", email:"customer@example.test"}} cartChanged={()=>{}} />);
  fireEvent.click(await screen.findByRole("button", {name:"Check order status"}));
  await waitFor(()=>expect(calls.some(c=>c.field === "reconcileMyOrderPlacement")).toBe(true));
  expect(sessionStorage.getItem("cxtra-placement:customer-1")).toBe("pending-reference");
  expect(calls.some(c=>c.field === "placeMyCodOrder")).toBe(false);
});

test("reconciliation clears a browser reference only after a proven rejection", async () => {
  readyCheckout();
  handlers.myPendingOrderPlacement = {clientReference:"pending-reference", status:"UNKNOWN"};
  handlers.reconcileMyOrderPlacement = ()=>{
    handlers.myPendingOrderPlacement = null;
    return {ok:false, placement:{status:"REJECTED", failureCode:"CHECKOUT_REJECTED"}, errors:[{code:"CHECKOUT_REJECTED", message:"Review your checkout details."}]};
  };
  sessionStorage.setItem("cxtra-placement:customer-1", "pending-reference");
  render(<Checkout user={{id:"customer-1", email:"customer@example.test"}} cartChanged={()=>{}} />);
  fireEvent.click(await screen.findByRole("button", {name:"Check order status"}));
  await waitFor(()=>expect(sessionStorage.getItem("cxtra-placement:customer-1")).toBeNull());
  expect(await screen.findByText("Review your checkout details.")).toBeTruthy();
  expect(calls.some(c=>c.field === "placeMyCodOrder")).toBe(false);
});

test("server-confirmed unsubmitted reference unlocks checkout without creating an order", async () => {
  readyCheckout();
  handlers.myPendingOrderPlacement = null;
  handlers.reconcileMyOrderPlacement = {ok:false, placement:null, errors:[{code:"ORDER_REQUEST_NOT_SUBMITTED", message:"No order request was recorded. Review the checkout details and place your order again."}]};
  sessionStorage.setItem("cxtra-placement:customer-1", "orphaned-browser-reference");
  render(<Checkout user={{id:"customer-1", email:"customer@example.test"}} cartChanged={()=>{}} />);
  fireEvent.click(await screen.findByRole("button", {name:"Check order status"}));
  await waitFor(()=>expect(sessionStorage.getItem("cxtra-placement:customer-1")).toBeNull());
  await waitFor(()=>expect(screen.getByRole("button", {name:"Continue to review"}).disabled).toBe(false));
  expect(calls.some(c=>c.field === "placeMyCodOrder")).toBe(false);
});

function sellerInboxFixture() {
  const row={id:"31",orderId:"1",number:"101",createdAt:"2026-11-06T00:00:00Z",itemCount:2,
    status:"NEW",displayStatus:"AWAITING_SELLER_CONFIRMATION",hasSnapshot:false,
    lines:[{productName:"Amber Card",variantName:"Edition",sku:"AMBER-1",quantity:2,totalPrice:{gross:{amount:"100",currency:"VND"}}}],
    revision:0,snapshotRevision:0,holdReasons:["REFRESH_REQUIRED"],canAdvance:false};
  handlers.mySellerOrders={items:[row],hasNextPage:false,endId:"31"};
  handlers.mySellerOrderSummary={total:25,new:3,preparing:4,ready:2,handedOver:16,reviewRequired:0};
  handlers.myStore={id:"shop-1",name:"Amber Shop",isActive:true};
  handlers.myManagedProducts=[];handlers.managementProductTypes=[];handlers.officialDeliveryCarriers=[];
  return row;
}
const inboxSummary=()=>({data:handlers.mySellerOrderSummary,reload:vi.fn()});

test("seller studio opens the order inbox with global awaiting-confirmation counts", async()=>{
  sellerInboxFixture();
  render(<Seller />);
  expect(await screen.findByRole("heading",{name:"Order inbox"})).toBeTruthy();
  expect(await screen.findByRole("button",{name:/Manage order #101/})).toBeTruthy();
  expect(screen.getByText("3 orders awaiting confirmation")).toBeTruthy();
  expect(screen.getAllByText("Amber Card").length).toBeGreaterThan(0);
  expect(calls.find(c=>c.field === "mySellerOrders").variables.beforeId).toBeUndefined();
});

test("seller order pagination and filters use their own cursor",async()=>{
  const row=sellerInboxFixture();
  handlers.mySellerOrders=({beforeId})=>({items:[beforeId ? {...row,id:"30",number:"100"} : row],hasNextPage:!beforeId,endId:beforeId ? "30":"31"});
  render(<SellerOrders summary={inboxSummary()} />);
  fireEvent.click(await screen.findByRole("button",{name:/Next/}));
  expect(await screen.findByRole("button",{name:/Manage order #100/})).toBeTruthy();
  fireEvent.click(screen.getByRole("button",{name:/Previous/}));
  expect(await screen.findByRole("button",{name:/Manage order #101/})).toBeTruthy();
  fireEvent.click(screen.getByRole("button",{name:/Awaiting confirmation\s*3/}));
  await waitFor(()=>expect(calls.some(c=>c.field === "mySellerOrders" && c.variables.status === "NEW" && !c.variables.beforeId)).toBe(true));
  fireEvent.change(screen.getByRole("textbox",{name:"Search seller orders"}),{target:{value:"AMBER-1"}});
  await waitFor(()=>expect(calls.some(c=>c.field === "mySellerOrders" && c.variables.search === "AMBER-1")).toBe(true));
  expect(calls.some(c=>c.field === "myManagedProducts")).toBe(false);
});

test("seller manages cached own items and advances only a freshly verified order",async()=>{
  const row=sellerInboxFixture();
  const fresh={...row,hasSnapshot:true,holdReasons:[],revision:1,snapshotRevision:1,canAdvance:true};
  handlers.refreshMySellerOrderRecord={ok:true,order:fresh};
  handlers.recordMySellerOrderPreparation={ok:true,order:{...fresh,status:"ACCEPTED",revision:2}};
  render(<SellerOrders summary={inboxSummary()} />);
  fireEvent.click(await screen.findByRole("button",{name:/Manage order #101/}));
  await screen.findByRole("button",{name:"Accept order"});
  await waitFor(()=>expect(screen.getByRole("button",{name:"Accept order"}).disabled).toBe(false));
  fireEvent.click(screen.getByRole("checkbox",{name:/I confirm this update reflects/}));
  fireEvent.click(screen.getByRole("button",{name:"Accept order"}));
  expect(await screen.findByText("Order updated. The customer can see the preparation progress.")).toBeTruthy();
  expect(calls.find(c=>c.field === "recordMySellerOrderPreparation").variables).toMatchObject({id:"31",status:"ACCEPTED",expectedRevision:1,expectedSnapshotRevision:1,operationsConfirmed:true});
});

test("seller order refresh error preserves the inbox and blocks unsafe processing",async()=>{
  sellerInboxFixture();
  handlers.refreshMySellerOrderRecord={ok:false,errors:[{code:"SELLER_ORDER_MAPPING_CHANGED",message:"This order needs a mapping review."}]};
  render(<SellerOrders summary={inboxSummary()} />);
  fireEvent.click(await screen.findByRole("button",{name:/Manage order #101/}));
  expect(await screen.findByText("This order needs a mapping review.")).toBeTruthy();
  expect(screen.getByRole("button",{name:"Accept order"}).disabled).toBe(true);
  expect(screen.getByRole("button",{name:"Refresh order details"})).toBeTruthy();
  expect(screen.getByRole("heading",{name:"Order inbox"})).toBeTruthy();
  expect(calls.some(c=>c.field === "recordMySellerOrderPreparation")).toBe(false);
});

test("seller order inbox refreshes in the background and pauses while managing an order",async()=>{
  const row=sellerInboxFixture();
  handlers.refreshMySellerOrderRecord={ok:true,order:{...row,revision:1,snapshotRevision:1,canAdvance:true,holdReasons:[]}};
  const timers=[];
  const interval=vi.spyOn(globalThis,"setInterval").mockImplementation((callback,delay)=>{if(delay === 30000)timers.push(callback);return 0;});
  try {
    render(<SellerOrders summary={inboxSummary()} />);
    await screen.findByRole("button",{name:/Manage order #101/});
    expect(timers.length).toBeGreaterThan(0);
    const initial=calls.filter(c=>c.field === "mySellerOrders").length;
    await act(async()=>timers.at(-1)());
    await waitFor(()=>expect(calls.filter(c=>c.field === "mySellerOrders").length).toBeGreaterThan(initial));
    fireEvent.click(screen.getByRole("button",{name:/Manage order #101/}));
    await screen.findByRole("button",{name:"Accept order"});
    await waitFor(()=>expect(screen.getByRole("button",{name:"Accept order"}).disabled).toBe(false));
    const afterOpen=calls.filter(c=>c.field === "mySellerOrders").length;
    await act(async()=>timers.at(-1)());
    expect(calls.filter(c=>c.field === "mySellerOrders").length).toBe(afterOpen);
  } finally {interval.mockRestore();}
});

test("handover uses the checkout carrier, string waybill/reference and real line prices",async()=>{
  const row=sellerInboxFixture();
  row.lines[0].unitPrice={gross:{amount:"50",currency:"VND"}};
  const ready={...row,status:"READY_FOR_HANDOVER",hasSnapshot:true,revision:4,snapshotRevision:1,canAdvance:true,holdReasons:[],carrierFeeExternal:true,
    selectedCarrierCode:"VIETTEL_POST",selectedCarrierName:"Viettel Post",deliveryOptionName:"Viettel recipient paid",deliveryInstructions:"Seller arranges delivery",deliveryFeeNotice:"Recipient pays carrier separately"};
  handlers.refreshMySellerOrderRecord={ok:true,order:ready};
  handlers.recordMySellerOrderPreparation={ok:true,order:{...ready,status:"HANDED_OVER",trackingNumber:"425636",handoverReference:"3456"}};
  render(<SellerOrders summary={inboxSummary()} carriers={[{code:"GHN",name:"GHN"},{code:"VIETTEL_POST",name:"Viettel Post"}]} />);
  fireEvent.click(await screen.findByRole("button",{name:/Manage order #101/}));
  const carrier=await screen.findByRole("textbox",{name:"Agreed shipping company"});
  expect(carrier.readOnly).toBe(true);expect(carrier.value).toBe("Viettel Post");
  expect(screen.queryByRole("combobox",{name:"Shipping company"})).toBeNull();
  expect(screen.queryByText("Price unavailable")).toBeNull();
  fireEvent.change(screen.getByLabelText("Tracking number (waybill code)"),{target:{value:"425636"}});
  fireEvent.change(screen.getByLabelText("Carrier receipt / handover reference"),{target:{value:"3456"}});
  fireEvent.click(screen.getByRole("checkbox",{name:/I confirm this update reflects/}));
  fireEvent.click(screen.getByRole("button",{name:"Record handover"}));
  await screen.findByText("Order updated. The customer can see the preparation progress.");
  const request=calls.find(c=>c.field === "recordMySellerOrderPreparation").variables;
  expect(request).toMatchObject({carrier:"VIETTEL_POST",trackingNumber:"425636",handoverReference:"3456",status:"HANDED_OVER",operationsConfirmed:true});
  expect(request.evidenceReference).toBeUndefined();
});

function adminOrderFixture() {
  const row={id:"1",number:"101",state:"CREATED",nativeStatus:"UNCONFIRMED",paymentMethod:"COD",isPaid:false,total:{amount:"100",currency:"VND"},buyerName:"Amber",buyerUsername:"customer_001",createdAt:"2026-11-06T00:00:00Z",attentionReasons:[]};
  handlers.adminPlatformOrders={items:[row],hasNextPage:false,endId:"1"};
  handlers.adminPlatformOrderSummary={total:1,pending:0,reviewRequired:0,unconfirmed:1,canceled:0};
  handlers.adminPlatformOrder={...row,clientReference:"reference-1",failureCode:"",sellers:[],canManageCancellations:true,canManageShipments:false,
    order:{lines:[{productName:"Admin Card",variantName:"Edition",quantity:1,totalPrice:{gross:{amount:"100",currency:"VND"}},unitPrice:{gross:{amount:"100",currency:"VND"}}}],email:"contact@example.test",shippingAddress:null,billingAddress:null,totalCharged:{amount:"0",currency:"VND"}}};
  handlers.adminStores=[];handlers.adminAccounts={accounts:[],hasNextPage:false};handlers.sellerApplicationQueue={items:[],hasNextPage:false};
  handlers.adminOrderCancellations={items:[],hasNextPage:false};
  return row;
}

test("administration opens platform order management by default",async()=>{
  adminOrderFixture();render(<Admin />);
  expect(await screen.findByRole("heading",{name:"Platform orders"})).toBeTruthy();
  fireEvent.click(await screen.findByRole("button",{name:"Manage request 101"}));
  expect(await screen.findByText("Admin Card")).toBeTruthy();
  expect(screen.getByText("Email: contact@example.test")).toBeTruthy();
  expect(screen.queryByText("Price unavailable")).toBeNull();
});

test("admin order refresh reconciles the existing request without placing a new one",async()=>{
  const row=adminOrderFixture();
  handlers.adminRefreshPlatformOrder={ok:true,order:{...handlers.adminPlatformOrder,state:"UNKNOWN",order:null}};
  render(<AdminOrders />);
  fireEvent.click(await screen.findByRole("button",{name:"Manage request 101"}));
  fireEvent.click(await screen.findByRole("button",{name:"Refresh or reconcile order"}));
  expect(await screen.findByText("The outcome is still unresolved. Keep this request; do not create another order.")).toBeTruthy();
  expect(calls.find(c=>c.field === "adminRefreshPlatformOrder").variables).toEqual({id:row.id});
  expect(calls.some(c=>c.field === "placeMyCodOrder")).toBe(false);
});

test("admin search filters and order pagination preserve separate cursors",async()=>{
  const row=adminOrderFixture();
  handlers.adminPlatformOrders=({beforeId})=>({items:[{...row,id:beforeId ? "2":"3",number:beforeId ? "102":"103"}],hasNextPage:!beforeId,endId:"3"});
  render(<AdminOrders />);
  fireEvent.click(await screen.findByRole("button",{name:"Next"}));
  expect(await screen.findByRole("button",{name:"Manage request 102"})).toBeTruthy();
  fireEvent.change(screen.getByRole("textbox",{name:"Search platform orders"}),{target:{value:"Atlas"}});
  await waitFor(()=>expect(calls.some(c=>c.field === "adminPlatformOrders" && c.variables.search === "Atlas" && !c.variables.beforeId)).toBe(true));
});

test("cancellation queue follows the server page limit and supports review",async()=>{
  adminOrderFixture();
  const value={id:"9",orderId:"1",reason:"CHANGED_MIND",status:"OPEN",revision:2,message:"Please cancel",updatedAt:"2026-11-06T00:00:00Z"};
  handlers.adminOrderCancellations=variables=>{
    if(variables.first > 20) throw Error("Invalid page size");
    return {items:[value],hasNextPage:false,endId:"9"};
  };
  handlers.adminReviewOrderCancellation={ok:true,request:{...value,status:"IN_REVIEW",revision:3}};
  render(<Admin />);
  fireEvent.click(screen.getByRole("tab",{name:"Cancellation queue"}));
  fireEvent.click(await screen.findByRole("button",{name:"Review request"}));
  expect(calls.find(c=>c.field === "adminOrderCancellations").variables.first).toBeUndefined();
  fireEvent.mouseDown(screen.getByRole("combobox",{name:"Review decision"}));
  fireEvent.click(await screen.findByText("Start review"));
  fireEvent.change(screen.getByLabelText("Message about this decision"),{target:{value:"Reviewing the request"}});
  fireEvent.click(screen.getByRole("button",{name:"Save review"}));
  await waitFor(()=>expect(calls.some(c=>c.field === "adminReviewOrderCancellation")).toBe(true));
  expect(calls.find(c=>c.field === "adminReviewOrderCancellation").variables).toMatchObject({id:"9",status:"IN_REVIEW",expectedRevision:2,message:"Reviewing the request"});
  expect(calls.some(c=>c.field === "adminExecuteOrderCancellation")).toBe(false);
});


test("seller cannot edit or publish a product while its source import is pending",async()=>{
  sellerInboxFixture();
  handlers.myManagedProducts=[{id:"import-1",name:"Wizard Cookie",sku:"FUZCAKE-CARD-56345",desiredPrice:"563450",expectedCurrency:"VND",syncStatus:"IMPORTING",revision:1}];
  render(<Seller />);
  fireEvent.click(await screen.findByRole("tab",{name:"Inventory"}));
  expect(await screen.findByText("Preparing product")).toBeTruthy();
  expect(screen.getByRole("button",{name:"Edit",exact:true}).disabled).toBe(true);
  expect(screen.getByRole("button",{name:"Publish / sync",exact:true}).disabled).toBe(true);
  expect(calls.some(c=>c.field === "syncManagedProduct")).toBe(false);
});

test("fuzcake auctions show their provenance and days hours minutes seconds", async () => {
  window.location.hash = "#/auctions";
  const now = Date.now();
  handlers.marketplaceAuctions = { items: [{ ...auctionFixture, status: "OPEN", isFuzcakeData: true,
    startsAt: new Date(now - 60000).toISOString(), endsAt: new Date(now + 90065000).toISOString(), myOffer: null }], hasNextPage: false };
  render(<App />);
  expect(await screen.findByText("Fuzcake data")).toBeTruthy();
  expect(screen.getByRole("timer", { name: "Auction time remaining" }).textContent)
    .toMatch(/Ends in .*days? .*hours? .*minutes? .*seconds?/);
});

test("expired auctions hide the bid form even before the next server refresh", async () => {
  user = { id: "customer-1", role: "CUSTOMER" };
  window.location.hash = "#/auction/a1";
  handlers.marketplaceAuction = { ...auctionFixture, status: "OPEN", biddingOpen: true, myOffer: null,
    endsAt: new Date(Date.now() - 1000).toISOString() };
  render(<App />);
  expect(await screen.findByText("Bidding has ended.")).toBeTruthy();
  expect(screen.queryByRole("button", { name: "Place bid" })).toBeNull();
});

test('multi-shop checkout submits the displayed allocation only after separate consent', async()=>{
 readyCheckout();
 handlers.multiShopPolicy={enabled:true};
 handlers.myCheckoutSellerDelivery.groups.push({...handlers.myCheckoutSellerDelivery.groups[0],store_id:2,store_name:'Second shop'});
 handlers.myMultiShopQuote={quoteDigest:'signed-shop-quote',instructions:'Each shop settles separately.',shops:[{storeId:'1',storeName:'First allocation',amount:{amount:25,currency:'VND'},nativeShipping:{amount:0,currency:'VND'}},{storeId:'2',storeName:'Second allocation',amount:{amount:75,currency:'VND'},nativeShipping:{amount:0,currency:'VND'}}]};
 handlers.placeMyCodOrder={ok:true,placement:{order:{id:'multi-order'}}};
 render(<Checkout user={{id:'customer-1',email:'customer@example.test'}} cartChanged={()=>{}}/>);
 fireEvent.click(await screen.findByRole('button',{name:'Continue to review'}));
 expect(await screen.findByText(/Each shop settles separately/)).toBeTruthy();
 const submit=screen.getByRole('button',{name:/Place order/});
 fireEvent.click(screen.getByRole('checkbox',{name:/I agree to the order terms/}));
 expect(submit.disabled).toBe(true);
 fireEvent.click(screen.getByRole('checkbox',{name:'I accept these shop allocations and terms.'}));
 await waitFor(()=>expect(submit.disabled).toBe(false));
 fireEvent.click(submit);
 await waitFor(()=>expect(window.location.hash).toBe('#/order/multi-order'));
 const writes=calls.filter(c=>c.field==='placeMyCodOrder');expect(writes.length).toBe(1);
 expect(writes[0].variables).toMatchObject({multiShopDigest:'signed-shop-quote',multiShopAccepted:true});
});

test('changing multi-shop payment clears quote acceptance before a new quote is loaded',async()=>{
 readyCheckout();handlers.multiShopPolicy={enabled:true};
 handlers.orderGovernancePolicy={enabled:true,heldTransferEnabled:true};
 handlers.myCheckoutSellerDelivery.groups.push({...handlers.myCheckoutSellerDelivery.groups[0],store_id:2,store_name:'Second shop'});
 handlers.myMultiShopQuote=({paymentMethod})=>({quoteDigest:'signed-'+paymentMethod,instructions:'Shop allocation conditions',shops:[]});
 render(<Checkout user={{id:'customer-1',email:'customer@example.test'}} cartChanged={()=>{}}/>);
 fireEvent.click(await screen.findByRole('button',{name:'Continue to review'}));
 const consent=await screen.findByRole('checkbox',{name:'I accept these shop allocations and terms.'});fireEvent.click(consent);
 fireEvent.click(screen.getByRole('button',{name:'Back to delivery & payment'}));
 fireEvent.click(screen.getByRole('radio',{name:/Held bank transfer/}));
 fireEvent.click(screen.getByRole('button',{name:'Continue to review'}));
 await waitFor(()=>expect(screen.getByRole('checkbox',{name:'I accept these shop allocations and terms.'}).checked).toBe(false));
 expect(calls.filter(c=>c.field==='placeMyHeldTransferOrder').length).toBe(0);
});
