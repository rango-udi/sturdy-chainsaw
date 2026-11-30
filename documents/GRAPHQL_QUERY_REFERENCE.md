[🧭 Navigation](../NAVIGATION.md)

# GraphQL query reference

Generated from the Python schema by `scripts/export_contracts.py`. A `!` type rejects null; req has no default, opt may be omitted, and def applies only when omitted, never when null is supplied. Domain authorization, revision and policy checks remain mandatory; see [MODULE_REFERENCE](MODULE_REFERENCE.md). Selection examples may be reduced. No mutation is executed by this exporter. Response fields do not grant write access.

## accountStatusHistory

`query` → `AccountStatusPage!` · resolver: `apps.accounts.administration`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `userId` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AccountStatusHistory($userId: ID!, $first: Int, $beforeId: ID) {
  accountStatusHistory(userId: $userId, first: $first, beforeId: $beforeId) {
    events {
      id
      actorId
      targetId
      previousActive
      active
      revision
      reason
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## addressBook

`query` → `AddressBookPage!` · resolver: `apps.accounts.address_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `after` | `String` | opt | `—` |  |
| `search` | `String` | opt | `—` |  |
| `country` | `String` | opt | `—` |  |
| `isDefault` | `Boolean` | opt | `—` |  |
| `order` | `AddressBookOrder` | def | `DEFAULT_FIRST` |  |

```graphql
query AddressBook($first: Int, $after: String, $search: String, $country: String, $isDefault: Boolean, $order: AddressBookOrder) {
  addressBook(
    first: $first
    after: $after
    search: $search
    country: $country
    isDefault: $isDefault
    order: $order
  ) {
    addresses {
      id
      label
      recipient
      phoneNumber
      company
      streetLine1
      streetLine2
      city
      district
      region
      postalCode
      country
      deliveryNote
      isDefault
      createdAt
      updatedAt
    }
    defaultAddress {
      id
      label
      recipient
      phoneNumber
      company
      streetLine1
      streetLine2
      city
      district
      region
      postalCode
      country
      deliveryNote
      isDefault
      createdAt
      updatedAt
    }
    totalCount
    hasNextPage
    endCursor
  }
}
```

## addresses

`query` → `[AddressType!]!` · resolver: `apps.accounts.address_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |

```graphql
query Addresses($first: Int) {
  addresses(first: $first) {
    id
    label
    recipient
    phoneNumber
    company
    streetLine1
    streetLine2
    city
    district
    region
    postalCode
    country
    deliveryNote
    isDefault
    createdAt
    updatedAt
  }
}
```

## adminAccount

`query` → `AdminAccount!` · resolver: `apps.accounts.administration`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminAccount($id: ID!) {
  adminAccount(id: $id) {
    id
    username
    displayName
    role
    isActive
    revision
    emailVerified
    phoneVerified
    dateJoined
    updatedAt
    contactsVisible
    email
    phoneNumber
  }
}
```

## adminAccounts

`query` → `AdminAccountPage!` · resolver: `apps.accounts.administration`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `afterId` | `ID` | opt | `—` |  |
| `search` | `String` | opt | `—` |  |
| `active` | `Boolean` | opt | `—` |  |
| `role` | `String` | opt | `—` |  |

```graphql
query AdminAccounts($first: Int, $afterId: ID, $search: String, $active: Boolean, $role: String) {
  adminAccounts(
    first: $first
    afterId: $afterId
    search: $search
    active: $active
    role: $role
  ) {
    accounts {
      id
      username
      displayName
      role
      isActive
      revision
      emailVerified
      phoneVerified
      dateJoined
      updatedAt
      contactsVisible
      email
      phoneNumber
    }
    hasNextPage
    endId
  }
}
```

## adminAuctionPlan

`query` → `AuctionPlan!` · resolver: `apps.auctions.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminAuctionPlan($id: ID!) {
  adminAuctionPlan(id: $id) {
    id
    status
    revision
    title
    currency
    startsAt
    endsAt
    productId
    productName
    ownerId
    source
    isDemo
    biddingEnabled
    publiclyListed
    inventoryReserved
    approvalScope
    previewReference
    configuration {
      title
      participationTerms
      feeNotice
      cancellationRules
      withdrawalRules
      compensationRules
      scoRules
      currency
      startingPrice
      bidIncrement
      buyerFee
      depositMinimum
      depositPercent
      settlementMode
      maxBids
      paymentHours
      startsAt
      endsAt
    }
    productSnapshot
    events {
      action
      status
      revision
      configuration {
        title
        participationTerms
        feeNotice
        cancellationRules
        withdrawalRules
        compensationRules
        scoRules
        currency
        startingPrice
        bidIncrement
        buyerFee
        depositMinimum
        depositPercent
        settlementMode
        maxBids
        paymentHours
        startsAt
        endsAt
      }
      productSnapshot
      message
      actorId
      createdAt
    }
    createdAt
    closedAt
    expiresAt
  }
}
```

## adminAuctionPlans

`query` → `PlanPage!` · resolver: `apps.auctions.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query AdminAuctionPlans($beforeId: ID, $status: String) {
  adminAuctionPlans(beforeId: $beforeId, status: $status) {
    items {
      id
      status
      revision
      title
      currency
      startsAt
      endsAt
      productId
      productName
      ownerId
      source
      isDemo
      biddingEnabled
      publiclyListed
      inventoryReserved
      approvalScope
      previewReference
      configuration {
        title
        participationTerms
        feeNotice
        cancellationRules
        withdrawalRules
        compensationRules
        scoRules
        currency
        startingPrice
        bidIncrement
        buyerFee
        depositMinimum
        depositPercent
        settlementMode
        maxBids
        paymentHours
        startsAt
        endsAt
      }
      productSnapshot
      events {
        action
        status
        revision
        configuration {
          title
          participationTerms
          feeNotice
          cancellationRules
          withdrawalRules
          compensationRules
          scoRules
          currency
          startingPrice
          bidIncrement
          buyerFee
          depositMinimum
          depositPercent
          settlementMode
          maxBids
          paymentHours
          startsAt
          endsAt
        }
        productSnapshot
        message
        actorId
        createdAt
      }
      createdAt
      closedAt
      expiresAt
    }
    hasNextPage
    endId
  }
}
```

## adminAuctionPreviewPublication

`query` → `PrivateAuctionPreview!` · resolver: `apps.auctions.preview_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query AdminAuctionPreviewPublication($id: UUID!) {
  adminAuctionPreviewPublication(id: $id) {
    id
    planId
    planRevision
    ownerId
    status
    revision
    configuration {
      title
      participationTerms
      feeNotice
      cancellationRules
      withdrawalRules
      compensationRules
      scoRules
      currency
      startingPrice
      bidIncrement
      buyerFee
      depositMinimum
      depositPercent
      settlementMode
      maxBids
      paymentHours
      startsAt
      endsAt
    }
    productSnapshot
    events {
      status
      reason
      revision
      actorId
      createdAt
    }
    isDemo
    biddingEnabled
    createdAt
  }
}
```

## adminBuyingRequestModeration

`query` → `BuyingModerationHistoryPage!` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminBuyingRequestModeration($id: ID!, $first: Int, $beforeId: ID) {
  adminBuyingRequestModeration(id: $id, first: $first, beforeId: $beforeId) {
    target {
      isHidden
      moderationRevision
      moderationReason
      id
      kind
      status
    }
    items {
      id
      actorId
      previousHidden
      hidden
      reason
      revision
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## adminBuyingRequests

`query` → `BuyingPostPage!` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `hidden` | `Boolean` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminBuyingRequests($hidden: Boolean, $first: Int, $beforeId: ID) {
  adminBuyingRequests(hidden: $hidden, first: $first, beforeId: $beforeId) {
    items {
      isHidden
      moderationRevision
      moderationReason
      id
      title
      body
      status
      revision
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## adminCodCollections

`query` → `AdminCodCashPage!` · resolver: `apps.commerce.cod_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `status` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminCodCollections($status: String, $first: Int, $beforeId: ID) {
  adminCodCollections(status: $status, first: $first, beforeId: $beforeId) {
    items {
      id
      orderId
      status
      revision
      amount {
        amount
        currency
      }
      collectedAt
      message
      voidedAt
      createdAt
      updatedAt
      source
      isDemo
      nativePaymentUpdated
      recordedById
      evidenceReference
      receiptId
      nativeUpdatedAt
    }
    hasNextPage
    endId
  }
}
```

## adminDemoAuctionParticipants

`query` → `[AdminDemoAuctionParticipant!]!` · resolver: `apps.auctions.simulation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query AdminDemoAuctionParticipants($id: UUID!) {
  adminDemoAuctionParticipants(id: $id) {
    id
    sessionId
    guaranteeRevision
    guaranteeStatus
    confirmedDemoAmount
    guaranteeExpiresAt
    requiredForNextBid
    sufficientForNextBid
    localWindowOpen
    bidCount
    acceptedTermsDigest
    source
    pspVerified
    realFundsHeld
    guaranteeEvents {
      status
      amount
      revision
      createdAt
    }
    userId
  }
}
```

## adminDemoGradingReturn

`query` → `GradingReturn!` · resolver: `apps.grading.return_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminDemoGradingReturn($id: ID!) {
  adminDemoGradingReturn(id: $id) {
    id
    submissionId
    resultId
    decisionId
    ownerId
    status
    revision
    source
    isDemo
    realShipmentCreated
    physicalReceiptConfirmed
    ownerConfirmedDemo
    cardCount
    cardReferences
    address {
      recipient
      phoneNumber
      company
      streetLine1
      streetLine2
      city
      district
      region
      postalCode
      country
      deliveryNote
    }
    carrier
    trackingNumber
    events {
      evidenceReference
      status
      revision
      observedAt
      location
      message
      createdAt
      actorId
    }
    createdAt
    lastObservedAt
    closedAt
    privateExpiresAt
  }
}
```

## adminDemoGradingReturns

`query` → `ReturnPage!` · resolver: `apps.grading.return_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query AdminDemoGradingReturns($beforeId: ID, $status: String) {
  adminDemoGradingReturns(beforeId: $beforeId, status: $status) {
    items {
      id
      submissionId
      resultId
      decisionId
      ownerId
      status
      revision
      source
      isDemo
      realShipmentCreated
      physicalReceiptConfirmed
      ownerConfirmedDemo
      cardCount
      cardReferences
      address {
        recipient
        phoneNumber
        company
        streetLine1
        streetLine2
        city
        district
        region
        postalCode
        country
        deliveryNote
      }
      carrier
      trackingNumber
      events {
        evidenceReference
        status
        revision
        observedAt
        location
        message
        createdAt
        actorId
      }
      createdAt
      lastObservedAt
      closedAt
      privateExpiresAt
    }
    hasNextPage
    endId
  }
}
```

## adminDemoOrders

`query` → `DemoOrderPage!` · resolver: `apps.commerce.demo_shipping_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminDemoOrders($first: Int, $beforeId: ID) {
  adminDemoOrders(first: $first, beforeId: $beforeId) {
    items {
      id
      number
      status
      total {
        amount
        currency
      }
    }
    hasNextPage
    endId
  }
}
```

## adminDemoShipments

`query` → `[DemoShipmentType!]!` · resolver: `apps.commerce.demo_shipping_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query AdminDemoShipments($orderId: ID!) {
  adminDemoShipments(orderId: $orderId) {
    carrierVerified
    nativeFulfillmentCreated
    storeId
    id
    orderId
    source
    isDemo
    carrier
    trackingNumber
    status
    revision
    createdAt
    updatedAt
    events {
      evidenceReference
      id
      revision
      status
      location
      message
      occurredAt
      recordedAt
      actorId
    }
  }
}
```

## adminFuzcakeDeliveries

`query` → `OperatorFuzcakeDeliveryPage!` · resolver: `apps.commerce.fuzcake_delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `orderId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |
| `search` | `String` | opt | `—` |  |

```graphql
query AdminFuzcakeDeliveries($first: Int, $beforeId: ID, $orderId: ID, $status: String, $search: String) {
  adminFuzcakeDeliveries(
    first: $first
    beforeId: $beforeId
    orderId: $orderId
    status: $status
    search: $search
  ) {
    items {
      id
      orderId
      entitlementId
      storeName
      trackingNumber
      status
      revision
      deliveryRevision
      fee {
        amount
        currency
      }
      feeFinalized
      feePayer
      feeNotice
      source
      isFuzcake
      carrierVerified
      nativeFulfillmentCreated
      shipmentId
      createdAt
      updatedAt
      events {
        status
        kind
        revision
        displayName
        fee {
          amount
          currency
        }
        feeFinalized
        location
        message
        occurredAt
        recordedAt
      }
      pickupAddress
      destination
      tariff
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## adminFuzcakeDelivery

`query` → `OperatorFuzcakeDelivery!` · resolver: `apps.commerce.fuzcake_delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminFuzcakeDelivery($id: ID!) {
  adminFuzcakeDelivery(id: $id) {
    id
    orderId
    entitlementId
    storeName
    trackingNumber
    status
    revision
    deliveryRevision
    fee {
      amount
      currency
    }
    feeFinalized
    feePayer
    feeNotice
    source
    isFuzcake
    carrierVerified
    nativeFulfillmentCreated
    shipmentId
    createdAt
    updatedAt
    events {
      status
      kind
      revision
      displayName
      fee {
        amount
        currency
      }
      feeFinalized
      location
      message
      occurredAt
      recordedAt
    }
    pickupAddress
    destination
    tariff
  }
}
```

## adminFuzcakeDeliverySummary

`query` → `FuzcakeDeliverySummary!` · resolver: `apps.commerce.fuzcake_delivery_schema`.



No arguments.

```graphql
query AdminFuzcakeDeliverySummary {
  adminFuzcakeDeliverySummary {
    total
    requested
    active
    exceptions
    delivered
    returned
    canceled
  }
}
```

## adminGradeSubmitCommand

`query` → `GradeSubmitCommandProof!` · resolver: `apps.grading.journey_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |

```graphql
query AdminGradeSubmitCommand($clientReference: UUID!) {
  adminGradeSubmitCommand(clientReference: $clientReference) {
    commandId
    operation
    capacity
    affected
    createdAt
  }
}
```

## adminGradeSubmitHistory

`query` → `AdminGradeSubmitHistory!` · resolver: `apps.grading.journey_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `submissionId` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminGradeSubmitHistory($submissionId: ID!, $first: Int, $beforeId: ID) {
  adminGradeSubmitHistory(
    submissionId: $submissionId
    first: $first
    beforeId: $beforeId
  ) {
    items {
      id
      kind
      milestone
      revision
      cardReferences
      occurredAt
      recordedAt
      publicMessage
      isRedacted
      privateExpiresAt
      sourceKind
      sourceId
      capacity
      actorId
      internalNote
      reason
      evidenceReference
      before
      after
      source
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## adminGradeSubmitJourney

`query` → `GradeSubmitJourney!` · resolver: `apps.grading.journey_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `submissionId` | `ID!` | req | `—` |  |

```graphql
query AdminGradeSubmitJourney($submissionId: ID!) {
  adminGradeSubmitJourney(submissionId: $submissionId) {
    submissionId
    submissionStatus
    submissionRevision
    revision
    status
    cards {
      reference
      milestone
      currentMilestone
      checkRequired
      listingState
      publicationObservedAt
    }
    completedAt
    hasOpenCase
    source
    providerVerified
  }
}
```

## adminGradeSubmitJourneys

`query` → `GradeSubmitPage!` · resolver: `apps.grading.journey_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `cursor` | `String` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |
| `packageCode` | `String` | opt | `—` |  |
| `cardQuery` | `String` | opt | `—` |  |
| `milestone` | `String` | opt | `—` |  |
| `checkRequired` | `Boolean` | opt | `—` |  |
| `outboundBatchId` | `ID` | opt | `—` |  |
| `internationalReturnId` | `ID` | opt | `—` |  |
| `ownerReturnId` | `ID` | opt | `—` |  |

```graphql
query AdminGradeSubmitJourneys($first: Int, $cursor: String, $status: String, $packageCode: String, $cardQuery: String, $milestone: String, $checkRequired: Boolean, $outboundBatchId: ID, $internationalReturnId: ID, $ownerReturnId: ID) {
  adminGradeSubmitJourneys(
    first: $first
    cursor: $cursor
    status: $status
    packageCode: $packageCode
    cardQuery: $cardQuery
    milestone: $milestone
    checkRequired: $checkRequired
    outboundBatchId: $outboundBatchId
    internationalReturnId: $internationalReturnId
    ownerReturnId: $ownerReturnId
  ) {
    items {
      submissionId
      submissionStatus
      submissionRevision
      revision
      status
      cards {
        reference
        milestone
        currentMilestone
        checkRequired
        listingState
        publicationObservedAt
      }
      completedAt
      hasOpenCase
      source
      providerVerified
    }
    totalCount
    hasNextPage
    nextCursor
  }
}
```

## adminGradeSubmitOwnerOffer

`query` → `GenericScalar!` · resolver: `apps.grading.journey_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `submissionId` | `ID!` | req | `—` |  |
| `kind` | `String!` | req | `—` |  |

```graphql
query AdminGradeSubmitOwnerOffer($submissionId: ID!, $kind: String!) {
  adminGradeSubmitOwnerOffer(submissionId: $submissionId, kind: $kind)
}
```

## adminGradeSubmitPreview

`query` → `GradeSubmitPreview!` · resolver: `apps.grading.journey_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `scopeKind` | `String!` | req | `—` |  |
| `scopeId` | `ID!` | req | `—` |  |
| `milestone` | `String!` | req | `—` |  |
| `kind` | `String` | def | `"MILESTONE"` |  |
| `cardReferences` | `[String!]` | opt | `—` |  |

```graphql
query AdminGradeSubmitPreview($scopeKind: String!, $scopeId: ID!, $milestone: String!, $kind: String, $cardReferences: [String!]) {
  adminGradeSubmitPreview(
    scopeKind: $scopeKind
    scopeId: $scopeId
    milestone: $milestone
    kind: $kind
    cardReferences: $cardReferences
  ) {
    canRecord
    previewDigest
    scopeKind
    scopeId
    milestone
    affected {
      canRecord
      blockers {
        code
        severity
        field
        message
        params
      }
      submissionId
      submissionRevision
      journeyRevision
      cardReferences
    }
  }
}
```

## adminGradingBatch

`query` → `AdminGradingBatch!` · resolver: `apps.grading.batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminGradingBatch($id: ID!) {
  adminGradingBatch(id: $id) {
    id
    code
    organization
    serviceName
    status
    revision
    createdAt
    updatedAt
    packageCode
    packageRevision
    members {
      submissionId
      receiptId
      cards
      active
      ownerId
    }
    carrier
    trackingNumber
    dispatchedAt
    lastObservedAt
    source
    proofUrl
    cardCount
    destination
    handoverNote
    packageSnapshot
  }
}
```

## adminGradingBatchHistory

`query` → `AdminBatchHistoryPage!` · resolver: `apps.grading.batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminGradingBatchHistory($id: ID!, $first: Int, $beforeId: ID) {
  adminGradingBatchHistory(id: $id, first: $first, beforeId: $beforeId) {
    items {
      id
      status
      observedAt
      publicMessage
      revision
      source
      createdAt
      actorId
      internalNote
    }
    hasNextPage
    endId
  }
}
```

## adminGradingBatches

`query` → `GradingBatchPage!` · resolver: `apps.grading.batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `status` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminGradingBatches($status: String, $first: Int, $beforeId: ID) {
  adminGradingBatches(status: $status, first: $first, beforeId: $beforeId) {
    items {
      id
      code
      organization
      serviceName
      status
      revision
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## adminGradingCase

`query` → `AdminGradingCase!` · resolver: `apps.grading.case_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminGradingCase($id: ID!) {
  adminGradingCase(id: $id) {
    id
    submissionId
    kind
    shipmentLeg
    status
    revision
    nextUpdateAt
    closedAt
    createdAt
    updatedAt
    details
    context
    ownerId
  }
}
```

## adminGradingCaseHistory

`query` → `AdminGradingCaseHistoryPage!` · resolver: `apps.grading.case_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminGradingCaseHistory($id: ID!, $first: Int, $beforeId: ID) {
  adminGradingCaseHistory(id: $id, first: $first, beforeId: $beforeId) {
    items {
      id
      status
      reason
      message
      nextUpdateAt
      revision
      createdAt
      actorId
      internalNote
    }
    hasNextPage
    endId
  }
}
```

## adminGradingCases

`query` → `AdminGradingCasePage!` · resolver: `apps.grading.case_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `status` | `String` | opt | `—` |  |
| `kind` | `String` | opt | `—` |  |
| `shipmentLeg` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminGradingCases($status: String, $kind: String, $shipmentLeg: String, $first: Int, $beforeId: ID) {
  adminGradingCases(
    status: $status
    kind: $kind
    shipmentLeg: $shipmentLeg
    first: $first
    beforeId: $beforeId
  ) {
    items {
      id
      submissionId
      kind
      shipmentLeg
      status
      revision
      nextUpdateAt
      closedAt
      createdAt
      updatedAt
      ownerId
    }
    hasNextPage
    endId
  }
}
```

## adminGradingListingRequest

`query` → `AdminGradingListingRequest!` · resolver: `apps.grading.listing_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query AdminGradingListingRequest($id: UUID!) {
  adminGradingListingRequest(id: $id) {
    id
    submissionId
    resultId
    sourceRevision
    storeId
    status
    revision
    title
    price
    currency
    condition
    language
    productId
    draftCreated
    source
    isDemo
    nativeWritePerformed
    publicationPerformed
    inventoryReserved
    certificateVerified
    card {
      reference
      name
      outcome
      grade
      certificateNumber
      organization
      certificateVerified
    }
    terms {
      version
      notice
    }
    sellerNote
    events {
      status
      revision
      message
      createdAt
      actorId
      internalNote
      evidenceReference
    }
    createdAt
    closedAt
    privateExpiresAt
    ownerId
  }
}
```

## adminGradingListingRequests

`query` → `AdminListingPage!` · resolver: `apps.grading.listing_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `UUID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query AdminGradingListingRequests($beforeId: UUID, $status: String) {
  adminGradingListingRequests(beforeId: $beforeId, status: $status) {
    items {
      id
      submissionId
      resultId
      sourceRevision
      storeId
      status
      revision
      title
      price
      currency
      condition
      language
      productId
      draftCreated
      source
      isDemo
      nativeWritePerformed
      publicationPerformed
      inventoryReserved
      certificateVerified
      card {
        reference
        name
        outcome
        grade
        certificateNumber
        organization
        certificateVerified
      }
      terms {
        version
        notice
      }
      sellerNote
      events {
        status
        revision
        message
        createdAt
        actorId
        internalNote
        evidenceReference
      }
      createdAt
      closedAt
      privateExpiresAt
      ownerId
    }
    hasNextPage
    endId
  }
}
```

## adminGradingPackages

`query` → `GradingPackagePage!` · resolver: `apps.grading.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminGradingPackages($first: Int, $beforeId: ID) {
  adminGradingPackages(first: $first, beforeId: $beforeId) {
    items {
      code
      organization
      name
      description
      currency
      feePerCard
      handlingFee
      minimumCards
      maximumDeclaredValue
      businessDaysMin
      businessDaysMax
      timelineNote
      delayNotice
      includedFees
      excludedFees
      sourceNote
      validFrom
      validUntil
      published
      revision
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## adminGradingReceipt

`query` → `IntakeReceipt` · resolver: `apps.grading.receipt_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminGradingReceipt($id: ID!) {
  adminGradingReceipt(id: $id) {
    id
    submissionId
    payload
    observedIssues
    unresolvedIssues
    images {
      id
      kind
      cardReference
      url
      size
      createdAt
    }
    recordedRevision
    submissionRevision
    submissionStatus
    createdAt
  }
}
```

## adminGradingReceiptHistory

`query` → `IntakeReceiptPage!` · resolver: `apps.grading.receipt_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminGradingReceiptHistory($id: ID!, $first: Int, $beforeId: ID) {
  adminGradingReceiptHistory(id: $id, first: $first, beforeId: $beforeId) {
    items {
      id
      submissionId
      payload
      observedIssues
      unresolvedIssues
      images {
        id
        kind
        cardReference
        url
        size
        createdAt
      }
      recordedRevision
      submissionRevision
      submissionStatus
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## adminGradingResults

`query` → `[AdminGradingResult!]!` · resolver: `apps.grading.result_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `submissionId` | `ID!` | req | `—` |  |

```graphql
query AdminGradingResults($submissionId: ID!) {
  adminGradingResults(submissionId: $submissionId) {
    id
    submissionId
    batchId
    version
    recordedSubmissionRevision
    submissionRevision
    submissionStatus
    isLatest
    source
    isDemo
    certificateVerified
    recordsChecked
    organization
    receivedAt
    carrier
    trackingNumber
    publicMessage
    cards {
      reference
      name
      outcome
      grade
      certificateNumber
      identityMatches
      reason
      notes
      received
      certificateVerified
    }
    unresolvedIssues {
      reference
      code
    }
    createdAt
    canConfirm
    ownerDecision {
      id
      resultId
      submissionId
      decision
      requestedAction
      actionExecuted
      isDemo
      message
      submissionRevision
      createdAt
    }
    evidenceReference
    internalNote
    recordedById
  }
}
```

## adminGradingReturn

`query` → `GradingReturn!` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminGradingReturn($id: ID!) {
  adminGradingReturn(id: $id) {
    id
    submissionId
    resultId
    decisionId
    ownerId
    status
    revision
    source
    isDemo
    realShipmentCreated
    physicalReceiptConfirmed
    ownerConfirmedDemo
    cardCount
    cardReferences
    address {
      recipient
      phoneNumber
      company
      streetLine1
      streetLine2
      city
      district
      region
      postalCode
      country
      deliveryNote
    }
    carrier
    trackingNumber
    events {
      evidenceReference
      status
      revision
      observedAt
      location
      message
      createdAt
      actorId
    }
    createdAt
    lastObservedAt
    closedAt
    privateExpiresAt
  }
}
```

## adminGradingReturnBatch

`query` → `GradingReturnBatch!` · resolver: `apps.grading.return_batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminGradingReturnBatch($id: ID!) {
  adminGradingReturnBatch(id: $id) {
    id
    outboundBatchId
    status
    revision
    source
    isDemo
    carrier
    trackingNumber
    dispatchedAt
    lastObservedAt
    privateExpiresAt
    cardCount
    submissionCount
    members
    createdAt
    updatedAt
  }
}
```

## adminGradingReturnBatchHistory

`query` → `AdminGradingReturnBatchHistory!` · resolver: `apps.grading.return_batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminGradingReturnBatchHistory($id: ID!, $first: Int, $beforeId: ID) {
  adminGradingReturnBatchHistory(id: $id, first: $first, beforeId: $beforeId) {
    items {
      id
      status
      revision
      observedAt
      location
      publicMessage
      createdAt
      actorId
      internalNote
      evidenceReference
    }
    hasNextPage
    endId
  }
}
```

## adminGradingReturnBatches

`query` → `GradingReturnBatchPage!` · resolver: `apps.grading.return_batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `status` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminGradingReturnBatches($status: String, $first: Int, $beforeId: ID) {
  adminGradingReturnBatches(status: $status, first: $first, beforeId: $beforeId) {
    items {
      id
      outboundBatchId
      status
      revision
      source
      isDemo
      carrier
      trackingNumber
      dispatchedAt
      lastObservedAt
      privateExpiresAt
      cardCount
      submissionCount
      members
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## adminGradingReturns

`query` → `ReturnPage!` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query AdminGradingReturns($beforeId: ID, $status: String) {
  adminGradingReturns(beforeId: $beforeId, status: $status) {
    items {
      id
      submissionId
      resultId
      decisionId
      ownerId
      status
      revision
      source
      isDemo
      realShipmentCreated
      physicalReceiptConfirmed
      ownerConfirmedDemo
      cardCount
      cardReferences
      address {
        recipient
        phoneNumber
        company
        streetLine1
        streetLine2
        city
        district
        region
        postalCode
        country
        deliveryNote
      }
      carrier
      trackingNumber
      events {
        evidenceReference
        status
        revision
        observedAt
        location
        message
        createdAt
        actorId
      }
      createdAt
      lastObservedAt
      closedAt
      privateExpiresAt
    }
    hasNextPage
    endId
  }
}
```

## adminGradingSubmission

`query` → `AdminGradingSubmission!` · resolver: `apps.grading.submission_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminGradingSubmission($id: ID!) {
  adminGradingSubmission(id: $id) {
    resultIsDemo
    id
    cards {
      reference
      name
      declaredValue
      setName
      number
      language
      notes
    }
    packageSnapshot
    policySnapshot
    feeTotal {
      amount
      currency
    }
    status
    revision
    canCancel
    createdAt
    updatedAt
    ownerId
  }
}
```

## adminGradingSubmissionHistory

`query` → `GradingSubmissionHistoryPage!` · resolver: `apps.grading.submission_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminGradingSubmissionHistory($id: ID!, $first: Int, $beforeId: ID) {
  adminGradingSubmissionHistory(id: $id, first: $first, beforeId: $beforeId) {
    items {
      resultIsDemo
      resultId
      receiptId
      batchId
      id
      status
      reason
      message
      revision
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## adminGradingSubmissions

`query` → `AdminGradingSubmissionPage!` · resolver: `apps.grading.submission_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query AdminGradingSubmissions($first: Int, $beforeId: ID, $status: String) {
  adminGradingSubmissions(first: $first, beforeId: $beforeId, status: $status) {
    items {
      resultIsDemo
      id
      packageCode
      cardCount
      status
      revision
      createdAt
      updatedAt
      ownerId
    }
    hasNextPage
    endId
  }
}
```

## adminHeldOrderFundAllocations

`query` → `[HeldOrderFunds!]!` · resolver: `apps.commerce.multi_shop_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query AdminHeldOrderFundAllocations($orderId: ID!) {
  adminHeldOrderFundAllocations(orderId: $orderId) {
    id
    allocationId
    storeId
    orderId
    status
    revision
    amount
    currency
    buyerCompleted
    sellersCompleted
    sellersRequired
    source
    bankTransferPerformed
    pspHoldVerified
    instructions
  }
}
```

## adminHeldOrderFunds

`query` → `HeldOrderFunds` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |
| `allocationId` | `ID` | opt | `—` |  |

```graphql
query AdminHeldOrderFunds($orderId: ID!, $allocationId: ID) {
  adminHeldOrderFunds(orderId: $orderId, allocationId: $allocationId) {
    id
    allocationId
    storeId
    orderId
    status
    revision
    amount
    currency
    buyerCompleted
    sellersCompleted
    sellersRequired
    source
    bankTransferPerformed
    pspHoldVerified
    instructions
  }
}
```

## adminHeldOrderFundsHistory

`query` → `[GovernanceEvent!]!` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |
| `allocationId` | `ID` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminHeldOrderFundsHistory($orderId: ID!, $allocationId: ID, $beforeId: ID) {
  adminHeldOrderFundsHistory(
    orderId: $orderId
    allocationId: $allocationId
    beforeId: $beforeId
  ) {
    id
    kind
    actorKind
    message
    createdAt
    evidenceReference
  }
}
```

## adminIdentitySubmission

`query` → `IdentitySubmission!` · resolver: `apps.accounts.identity_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query AdminIdentitySubmission($id: UUID!) {
  adminIdentitySubmission(id: $id) {
    id
    ownerId
    status
    revision
    createdAt
    expiresAt
    source
    officialIdentityVerified
    legalName
    country
    evidenceReference
    events {
      revision
      action
      status
      legalName
      country
      evidenceReference
      message
      createdAt
      actorId
      evidenceImages {
        id
        evidenceReference
        kind
        size
        createdRevision
        createdAt
        url
      }
    }
    evidenceImages {
      id
      evidenceReference
      kind
      size
      createdRevision
      createdAt
      url
    }
  }
}
```

## adminIdentitySubmissions

`query` → `IdentityPage!` · resolver: `apps.accounts.identity_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `UUID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query AdminIdentitySubmissions($beforeId: UUID, $status: String) {
  adminIdentitySubmissions(beforeId: $beforeId, status: $status) {
    submissions {
      id
      ownerId
      status
      revision
      createdAt
      expiresAt
      source
      officialIdentityVerified
      legalName
      country
      evidenceReference
      events {
        revision
        action
        status
        legalName
        country
        evidenceReference
        message
        createdAt
        actorId
        evidenceImages {
          id
          evidenceReference
          kind
          size
          createdRevision
          createdAt
          url
        }
      }
      evidenceImages {
        id
        evidenceReference
        kind
        size
        createdRevision
        createdAt
        url
      }
    }
    hasNextPage
    endId
  }
}
```

## adminOrderCancellationHistory

`query` → `AdminCancellationHistory!` · resolver: `apps.commerce.cancellation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminOrderCancellationHistory($id: ID!, $first: Int, $beforeId: ID) {
  adminOrderCancellationHistory(id: $id, first: $first, beforeId: $beforeId) {
    items {
      id
      status
      reason
      source
      message
      revision
      createdAt
      actorId
      internalNote
    }
    hasNextPage
    endId
  }
}
```

## adminOrderCancellations

`query` → `AdminCancellationPage!` · resolver: `apps.commerce.cancellation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `status` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminOrderCancellations($status: String, $first: Int, $beforeId: ID) {
  adminOrderCancellations(status: $status, first: $first, beforeId: $beforeId) {
    items {
      id
      orderId
      requesterKind
      storeId
      status
      revision
      reason
      message
      context
      nativeStatus
      nativeUpdatedAt
      observedAt
      attentionReasons
      source
      nativeWritePerformed
      executionState
      closedAt
      createdAt
      updatedAt
      requesterId
    }
    hasNextPage
    endId
  }
}
```

## adminOrderCodCollection

`query` → `AdminCodCashRecord` · resolver: `apps.commerce.cod_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query AdminOrderCodCollection($orderId: ID!) {
  adminOrderCodCollection(orderId: $orderId) {
    id
    orderId
    status
    revision
    amount {
      amount
      currency
    }
    collectedAt
    message
    voidedAt
    createdAt
    updatedAt
    source
    isDemo
    nativePaymentUpdated
    recordedById
    evidenceReference
    receiptId
    nativeUpdatedAt
  }
}
```

## adminOrderCodCollectionHistory

`query` → `AdminCodCashHistory!` · resolver: `apps.commerce.cod_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminOrderCodCollectionHistory($orderId: ID!, $first: Int, $beforeId: ID) {
  adminOrderCodCollectionHistory(
    orderId: $orderId
    first: $first
    beforeId: $beforeId
  ) {
    items {
      id
      status
      revision
      amount {
        amount
        currency
      }
      collectedAt
      message
      createdAt
      source
      actorId
      evidenceReference
      internalNote
      nativeUpdatedAt
    }
    hasNextPage
    endId
  }
}
```

## adminOrderCodNativePosting

`query` → `AdminCodPosting` · resolver: `apps.commerce.cod_posting_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query AdminOrderCodNativePosting($orderId: ID!) {
  adminOrderCodNativePosting(orderId: $orderId) {
    id
    orderId
    state
    revision
    source
    confirmationSource
    confirmedAt
    lastObservedAt
    createdAt
    updatedAt
    actorId
    collectionId
    collectionRevision
    evidenceReference
    internalNote
    transactionReference
  }
}
```

## adminOrderComplaints

`query` → `[Complaint!]!` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminOrderComplaints($orderId: ID!, $beforeId: ID) {
  adminOrderComplaints(orderId: $orderId, beforeId: $beforeId) {
    id
    orderId
    entitlementId
    status
    revision
    category
    details
    resolution
    createdAt
    closedAt
  }
}
```

## adminOrderOverview

`query` → `OrderOverview!` · resolver: `apps.reporting.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `dateFrom` | `Date!` | req | `—` |  |
| `dateTo` | `Date!` | req | `—` |  |

```graphql
query AdminOrderOverview($dateFrom: Date!, $dateTo: Date!) {
  adminOrderOverview(dateFrom: $dateFrom, dateTo: $dateTo) {
    scope
    storeId
    dateFrom
    dateTo
    timeZone
    timeBasis
    source
    grossValueBasis
    generatedAt
    observedFrom
    observedTo
    orderCount
    intentCount
    unresolvedIntentCount
    rejectedIntentCount
    demoHandoverCount
    sandboxSucceededAttemptCount
    ordersOnCancellationHold
    coverageComplete
    warnings
    currencyGroups {
      currency
      orderCount
      fullyPaidOrderCount
      partiallyChargedOrderCount
      returnedOrderCount
      paymentReviewOrderCount
      missingLineSnapshotCount
      missingPaidLineSnapshotCount
      staleOrderCount
      observedGrossValue
      fullyPaidOrderGrossValue
      observedNativeChargedAmount
      lineQuantity
      statusCounts {
        status
        count
      }
    }
    daily {
      date
      currencyGroups {
        currency
        orderCount
        fullyPaidOrderCount
        partiallyChargedOrderCount
        returnedOrderCount
        paymentReviewOrderCount
        missingLineSnapshotCount
        missingPaidLineSnapshotCount
        staleOrderCount
        observedGrossValue
        fullyPaidOrderGrossValue
        observedNativeChargedAmount
        lineQuantity
        statusCounts {
          status
          count
        }
      }
    }
    settlementVerified
  }
}
```

## adminOrderShopPurchases

`query` → `[OrderShopPurchase!]!` · resolver: `apps.commerce.multi_shop_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query AdminOrderShopPurchases($orderId: ID!) {
  adminOrderShopPurchases(orderId: $orderId) {
    orderId
    allocationId
    entitlementId
    storeId
    storeName
    currency
    amount {
      amount
      currency
    }
    allocationSource
    paymentMethod
    placementState
    preparationStatus
    deliveryStatus
    shipmentRevision
    receipt {
      orderId
      entitlementId
      storeId
      confirmed
      confirmedAt
      shipmentRevision
      reviewWindowDays
      source
    }
    walletPayment {
      platformFeeCollected
      platformFee {
        amount
        currency
      }
      sellerAmount {
        amount
        currency
      }
      id
      orderId
      storeName
      amount {
        amount
        currency
      }
      status
      revision
      releaseDays
      releaseAt
      hasOpenCase
      releaseReviewRequired
      terms
      source
      testCredit
      nativePaymentCreated
      createdAt
      updatedAt
      completedAt
      events {
        revision
        status
        kind
        displayName
        createdAt
      }
    }
    heldFunds {
      id
      allocationId
      storeId
      orderId
      status
      revision
      amount
      currency
      buyerCompleted
      sellersCompleted
      sellersRequired
      source
      bankTransferPerformed
      pspHoldVerified
      instructions
    }
  }
}
```

## adminPlatformOrder

`query` → `PlatformOrder!` · resolver: `apps.commerce.admin_order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminPlatformOrder($id: ID!) {
  adminPlatformOrder(id: $id) {
    id
    number
    state
    nativeStatus
    paymentMethod
    isPaid
    total {
      amount
      currency
    }
    buyerName
    buyerUsername
    createdAt
    observedAt
    attentionReasons
    clientReference
    failureCode
    order {
      paymentMethod
      id
      number
      status
      created
      updatedAt
      observedAt
      isPaid
      chargeStatus
      totalCharged {
        amount
        currency
      }
      email
      shippingRequired
      shippingMethod
      shippingAddress {
        firstName
        lastName
        companyName
        streetAddress1
        streetAddress2
        city
        cityArea
        postalCode
        country
        countryArea
        phone
      }
      billingAddress {
        firstName
        lastName
        companyName
        streetAddress1
        streetAddress2
        city
        cityArea
        postalCode
        country
        countryArea
        phone
      }
      subtotal {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      shippingPrice {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      total {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      lines {
        productName
        variantName
        sku
        quantity
        unitPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
        totalPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
      }
      attentionReasons
    }
    sellers {
      isDemo
      source
      id
      storeName
      sellerName
      status
      quantity
      carrier
      trackingNumber
      lines {
        productName
        variantName
        sku
        quantity
        unitPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
        totalPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
      }
    }
    canManageCancellations
    canManageShipments
  }
}
```

## adminPlatformOrderSummary

`query` → `PlatformOrderCounts!` · resolver: `apps.commerce.admin_order_schema`.



No arguments.

```graphql
query AdminPlatformOrderSummary {
  adminPlatformOrderSummary {
    total
    pending
    reviewRequired
    unconfirmed
    canceled
  }
}
```

## adminPlatformOrders

`query` → `PlatformOrderPage!` · resolver: `apps.commerce.admin_order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `state` | `String` | opt | `—` |  |
| `nativeStatus` | `String` | opt | `—` |  |
| `search` | `String` | opt | `—` |  |

```graphql
query AdminPlatformOrders($first: Int, $beforeId: ID, $state: String, $nativeStatus: String, $search: String) {
  adminPlatformOrders(
    first: $first
    beforeId: $beforeId
    state: $state
    nativeStatus: $nativeStatus
    search: $search
  ) {
    items {
      id
      number
      state
      nativeStatus
      paymentMethod
      isPaid
      total {
        amount
        currency
      }
      buyerName
      buyerUsername
      createdAt
      observedAt
      attentionReasons
    }
    hasNextPage
    endId
  }
}
```

## adminProductComments

`query` → `ProductCommentPage!` · resolver: `apps.conversations.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |
| `productId` | `ID` | opt | `—` |  |

```graphql
query AdminProductComments($first: Int, $beforeId: ID, $status: String, $productId: ID) {
  adminProductComments(
    first: $first
    beforeId: $beforeId
    status: $status
    productId: $productId
  ) {
    comments {
      id
      productId
      parentId
      body
      authorLabel
      sellerReply
      status
      revision
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## adminProductReview

`query` → `PurchaseProductReview!` · resolver: `apps.catalog.product_review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminProductReview($id: ID!) {
  adminProductReview(id: $id) {
    id
    productId
    displayName
    stars
    body
    verifiedPurchase
    source
    status
    revision
    createdAt
    updatedAt
    reply {
      id
      displayName
      body
      status
      createdAt
    }
  }
}
```

## adminProductReviewHistory

`query` → `[ProductReviewAudit!]!` · resolver: `apps.catalog.product_review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminProductReviewHistory($id: ID!) {
  adminProductReviewHistory(id: $id) {
    revision
    kind
    reason
    displayName
    createdAt
  }
}
```

## adminProductReviews

`query` → `PrivateProductReviewPage!` · resolver: `apps.catalog.product_review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `product` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query AdminProductReviews($first: Int, $beforeId: ID, $product: ID, $status: String) {
  adminProductReviews(
    first: $first
    beforeId: $beforeId
    product: $product
    status: $status
  ) {
    items {
      id
      productId
      displayName
      stars
      body
      verifiedPurchase
      source
      status
      revision
      createdAt
      updatedAt
      reply {
        id
        displayName
        body
        status
        createdAt
      }
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## adminProducts

`query` → `AdminProductPage` · resolver: `apps.catalog.management_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `after` | `String` | opt | `—` |  |
| `search` | `String` | opt | `—` |  |

```graphql
query AdminProducts($first: Int, $after: String, $search: String) {
  adminProducts(first: $first, after: $after, search: $search) {
    products {
      id
      name
      slug
      description
    }
    endCursor
    hasNextPage
  }
}
```

## adminReportedProposalModeration

`query` → `BuyingModerationHistoryPage!` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `reportId` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminReportedProposalModeration($reportId: ID!, $first: Int, $beforeId: ID) {
  adminReportedProposalModeration(
    reportId: $reportId
    first: $first
    beforeId: $beforeId
  ) {
    target {
      isHidden
      moderationRevision
      moderationReason
      id
      kind
      status
    }
    items {
      id
      actorId
      previousHidden
      hidden
      reason
      revision
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## adminSellerApplicationHistory

`query` → `AdminSellerApplicationHistory!` · resolver: `apps.stores.onboarding_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `applicationId` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminSellerApplicationHistory($applicationId: ID!, $first: Int, $beforeId: ID) {
  adminSellerApplicationHistory(
    applicationId: $applicationId
    first: $first
    beforeId: $beforeId
  ) {
    application {
      id
      status
      revision
      submissionVersion
      updatedAt
    }
    events {
      id
      action
      previousStatus
      status
      message
      revision
      submissionVersion
      createdAt
      actorId
    }
    hasNextPage
    endId
  }
}
```

## adminSellerReviews

`query` → `SellerReviewPage!` · resolver: `apps.catalog.review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `status` | `String` | def | `"PENDING"` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminSellerReviews($status: String, $first: Int, $beforeId: ID) {
  adminSellerReviews(status: $status, first: $first, beforeId: $beforeId) {
    items {
      id
      storeId
      orderId
      buyerLabel
      verifiedPurchase
      source
      stars
      body
      status
      revision
      reply {
        id
        body
        status
        createdAt
      }
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## adminShipmentOrders

`query` → `ShipmentOrderPage!` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminShipmentOrders($first: Int, $beforeId: ID) {
  adminShipmentOrders(first: $first, beforeId: $beforeId) {
    items {
      id
      number
      status
      total {
        amount
        currency
      }
    }
    hasNextPage
    endId
  }
}
```

## adminShipmentRecords

`query` → `[ShipmentRecord!]!` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query AdminShipmentRecords($orderId: ID!) {
  adminShipmentRecords(orderId: $orderId) {
    carrierVerified
    nativeFulfillmentCreated
    storeId
    id
    orderId
    source
    isDemo
    carrier
    trackingNumber
    status
    revision
    createdAt
    updatedAt
    events {
      evidenceReference
      id
      revision
      status
      location
      message
      occurredAt
      recordedAt
      actorId
    }
    handoverReference
  }
}
```

## adminSimulatedBidWithdrawalRequests

`query` → `[AdminBidWithdrawal!]!` · resolver: `apps.auctions.withdrawal_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `sessionId` | `UUID!` | req | `—` |  |

```graphql
query AdminSimulatedBidWithdrawalRequests($sessionId: UUID!) {
  adminSimulatedBidWithdrawalRequests(sessionId: $sessionId) {
    id
    sessionId
    bidId
    status
    revision
    reason
    details
    evidenceReference
    context
    decisionMessage
    createdAt
    closedAt
    source
    isDemo
    realBidWithdrawn
    realGuaranteeReleased
    demoBidWithdrawn
    events {
      status
      revision
      sessionRevision
      demoLeaderAlias
      demoAmount
      createdAt
      actorId
    }
    requesterUserId
  }
}
```

## adminStorageHolding

`query` → `AdminStorageHolding!` · resolver: `apps.warehouse.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminStorageHolding($id: ID!) {
  adminStorageHolding(id: $id) {
    id
    submissionId
    resultId
    status
    revision
    currency
    agreedFeeTotal
    totalDays
    storedAt
    endsAt
    lastObservedAt
    overdue
    closedAt
    privateExpiresAt
    createdAt
    source
    isDemo
    paymentCollected
    automaticOverdueFee
    contract {
      feeBasis
      termsVersion
      terms
      currency
      dailyFee
      initialDays
      freeDays
      initialFee
      maxExtensionDays
      maxTotalDays
      maxExtensions
      maxEvents
    }
    cards {
      reference
      name
      outcome
      grade
      certificateNumber
      certificateVerified
    }
    extensions {
      id
      days
      fee
      status
      revision
      originalEndsAt
      proposedEndsAt
      message
      createdAt
      closedAt
    }
    events {
      action
      status
      revision
      extensionId
      endsAt
      agreedFeeTotal
      occurredAt
      createdAt
      message
      actorId
      internalNote
      evidenceReference
    }
    ownerId
    internalLocation
  }
}
```

## adminStorageHoldings

`query` → `AdminStoragePage!` · resolver: `apps.warehouse.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query AdminStorageHoldings($beforeId: ID, $status: String) {
  adminStorageHoldings(beforeId: $beforeId, status: $status) {
    items {
      id
      submissionId
      resultId
      status
      revision
      currency
      agreedFeeTotal
      totalDays
      storedAt
      endsAt
      lastObservedAt
      overdue
      closedAt
      privateExpiresAt
      createdAt
      source
      isDemo
      paymentCollected
      automaticOverdueFee
      contract {
        feeBasis
        termsVersion
        terms
        currency
        dailyFee
        initialDays
        freeDays
        initialFee
        maxExtensionDays
        maxTotalDays
        maxExtensions
        maxEvents
      }
      cards {
        reference
        name
        outcome
        grade
        certificateNumber
        certificateVerified
      }
      extensions {
        id
        days
        fee
        status
        revision
        originalEndsAt
        proposedEndsAt
        message
        createdAt
        closedAt
      }
      events {
        action
        status
        revision
        extensionId
        endsAt
        agreedFeeTotal
        occurredAt
        createdAt
        message
        actorId
        internalNote
        evidenceReference
      }
      ownerId
      internalLocation
    }
    hasNextPage
    endId
  }
}
```

## adminStoreStatusHistory

`query` → `AdminStoreStatusHistory!` · resolver: `apps.stores.status_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `storeId` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query AdminStoreStatusHistory($storeId: ID!, $first: Int, $beforeId: ID) {
  adminStoreStatusHistory(storeId: $storeId, first: $first, beforeId: $beforeId) {
    status {
      id
      active
      suspended
      revision
      locallyAvailable
    }
    events {
      id
      source
      reason
      previousActive
      previousSuspended
      active
      suspended
      revision
      createdAt
      actorId
    }
    hasNextPage
    endId
  }
}
```

## adminStores

`query` → `[StoreType!]!` · resolver: `apps.stores.browsing`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `afterId` | `Int` | opt | `—` |  |

```graphql
query AdminStores($first: Int, $afterId: Int) {
  adminStores(first: $first, afterId: $afterId) {
    id
    name
    slug
    description
    shippingPolicy
    returnPolicy
    country
    isActive
    isSuspended
    statusRevision
    logoRevision
    logoAlt
    createdAt
    updatedAt
    logoUrl
    sellerDisplayName
  }
}
```

## adminViolationReport

`query` → `AdminViolationReportType!` · resolver: `apps.moderation.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminViolationReport($id: ID!) {
  adminViolationReport(id: $id) {
    id
    sourceContext
    privateExpiresAt
    targetKind
    targetReference
    reason
    details
    status
    revision
    decisionReason
    createdAt
    updatedAt
    sourceActorId
    reporterId
    subjectId
  }
}
```

## adminViolationReports

`query` → `AdminViolationReportPage!` · resolver: `apps.moderation.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |
| `targetKind` | `String` | opt | `—` |  |

```graphql
query AdminViolationReports($first: Int, $beforeId: ID, $status: String, $targetKind: String) {
  adminViolationReports(
    first: $first
    beforeId: $beforeId
    status: $status
    targetKind: $targetKind
  ) {
    reports {
      id
      sourceContext
      privateExpiresAt
      targetKind
      targetReference
      reason
      details
      status
      revision
      decisionReason
      createdAt
      updatedAt
      sourceActorId
      reporterId
      subjectId
    }
    hasNextPage
    endId
  }
}
```

## adminWalletPayment

`query` → `WalletOrderPaymentView!` · resolver: `apps.commerce.wallet_payment_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query AdminWalletPayment($id: ID!) {
  adminWalletPayment(id: $id) {
    platformFeeCollected
    platformFee {
      amount
      currency
    }
    sellerAmount {
      amount
      currency
    }
    id
    orderId
    storeName
    amount {
      amount
      currency
    }
    status
    revision
    releaseDays
    releaseAt
    hasOpenCase
    releaseReviewRequired
    terms
    source
    testCredit
    nativePaymentCreated
    createdAt
    updatedAt
    completedAt
    events {
      revision
      status
      kind
      displayName
      createdAt
    }
  }
}
```

## adminWalletPayments

`query` → `WalletPaymentPage!` · resolver: `apps.commerce.wallet_payment_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |
| `releaseReviewRequired` | `Boolean` | opt | `—` |  |

```graphql
query AdminWalletPayments($first: Int, $beforeId: ID, $status: String, $releaseReviewRequired: Boolean) {
  adminWalletPayments(
    first: $first
    beforeId: $beforeId
    status: $status
    releaseReviewRequired: $releaseReviewRequired
  ) {
    items {
      platformFeeCollected
      platformFee {
        amount
        currency
      }
      sellerAmount {
        amount
        currency
      }
      id
      orderId
      storeName
      amount {
        amount
        currency
      }
      status
      revision
      releaseDays
      releaseAt
      hasOpenCase
      releaseReviewRequired
      terms
      source
      testCredit
      nativePaymentCreated
      createdAt
      updatedAt
      completedAt
      events {
        revision
        status
        kind
        displayName
        createdAt
      }
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## auctionPreview

`query` → `PublicAuctionPreview!` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query AuctionPreview($id: UUID!) {
  auctionPreview(id: $id) {
    id
    title
    currency
    startsAt
    endsAt
    store {
      id
      name
      slug
    }
    product {
      id
      name
      slug
      thumbnailUrl
    }
    source
    isDemo
    biddingEnabled
    inventoryReserved
    guaranteeVerified
    approvalScope
    createdAt
    configuration {
      title
      participationTerms
      feeNotice
      cancellationRules
      withdrawalRules
      compensationRules
      scoRules
      currency
      startingPrice
      bidIncrement
      buyerFee
      depositMinimum
      depositPercent
      settlementMode
      maxBids
      paymentHours
      startsAt
      endsAt
    }
  }
}
```

## auctionPreviews

`query` → `PublicPreviewPage!` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `UUID` | opt | `—` |  |
| `search` | `String` | opt | `—` |  |
| `currency` | `String` | opt | `—` |  |

```graphql
query AuctionPreviews($beforeId: UUID, $search: String, $currency: String) {
  auctionPreviews(beforeId: $beforeId, search: $search, currency: $currency) {
    items {
      id
      title
      currency
      startsAt
      endsAt
      store {
        id
        name
        slug
      }
      product {
        id
        name
        slug
        thumbnailUrl
      }
      source
      isDemo
      biddingEnabled
      inventoryReserved
      guaranteeVerified
      approvalScope
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## buyingRequest

`query` → `BuyingPost!` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query BuyingRequest($id: ID!) {
  buyingRequest(id: $id) {
    isHidden
    moderationRevision
    moderationReason
    id
    title
    body
    status
    revision
    createdAt
    updatedAt
  }
}
```

## buyingRequestProposals

`query` → `BuyingProposalPage!` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `requestId` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query BuyingRequestProposals($requestId: ID!, $first: Int, $beforeId: ID) {
  buyingRequestProposals(
    requestId: $requestId
    first: $first
    beforeId: $beforeId
  ) {
    items {
      isHidden
      moderationRevision
      moderationReason
      id
      requestId
      storeId
      body
      status
      revision
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## buyingRequests

`query` → `BuyingPostPage!` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query BuyingRequests($first: Int, $beforeId: ID) {
  buyingRequests(first: $first, beforeId: $beforeId) {
    items {
      isHidden
      moderationRevision
      moderationReason
      id
      title
      body
      status
      revision
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## catalogSearchCurrency

`query` → `String` · resolver: `apps.catalog.schema`.



No arguments.

```graphql
query CatalogSearchCurrency {
  catalogSearchCurrency
}
```

## categories

`query` → `CategoryPage!` · resolver: `apps.catalog.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `after` | `String` | opt | `—` |  |
| `parentId` | `ID` | opt | `—` |  |

```graphql
query Categories($first: Int, $after: String, $parentId: ID) {
  categories(first: $first, after: $after, parentId: $parentId) {
    edges {
      cursor
      node {
        id
        name
        slug
      }
    }
    hasNextPage
    endCursor
  }
}
```

## compareGradingPackages

`query` → `GradingComparison!` · resolver: `apps.grading.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `codes` | `[String!]!` | req | `—` |  |
| `cards` | `Int!` | req | `—` |  |
| `declaredValuePerCard` | `Decimal` | opt | `—` |  |

```graphql
query CompareGradingPackages($codes: [String!]!, $cards: Int!, $declaredValuePerCard: Decimal) {
  compareGradingPackages(
    codes: $codes
    cards: $cards
    declaredValuePerCard: $declaredValuePerCard
  ) {
    cards
    currency
    comparedAt
    items {
      package {
        code
        organization
        name
        description
        currency
        feePerCard
        handlingFee
        minimumCards
        maximumDeclaredValue
        businessDaysMin
        businessDaysMax
        timelineNote
        delayNotice
        includedFees
        excludedFees
        sourceNote
        validFrom
        validUntil
        published
        revision
        createdAt
        updatedAt
      }
      eligible
      eligibilityIssues
      listedFeeTotal {
        amount
        currency
      }
    }
  }
}
```

## demoAuctionPreview

`query` → `PublicAuctionPreview!` · resolver: `apps.auctions.preview_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query DemoAuctionPreview($id: UUID!) {
  demoAuctionPreview(id: $id) {
    id
    title
    currency
    startsAt
    endsAt
    store {
      id
      name
      slug
    }
    product {
      id
      name
      slug
      thumbnailUrl
    }
    source
    isDemo
    biddingEnabled
    inventoryReserved
    guaranteeVerified
    approvalScope
    createdAt
    configuration {
      title
      participationTerms
      feeNotice
      cancellationRules
      withdrawalRules
      compensationRules
      scoRules
      currency
      startingPrice
      bidIncrement
      buyerFee
      depositMinimum
      depositPercent
      settlementMode
      maxBids
      paymentHours
      startsAt
      endsAt
    }
  }
}
```

## demoAuctionPreviews

`query` → `PublicPreviewPage!` · resolver: `apps.auctions.preview_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `UUID` | opt | `—` |  |
| `search` | `String` | opt | `—` |  |
| `currency` | `String` | opt | `—` |  |

```graphql
query DemoAuctionPreviews($beforeId: UUID, $search: String, $currency: String) {
  demoAuctionPreviews(beforeId: $beforeId, search: $search, currency: $currency) {
    items {
      id
      title
      currency
      startsAt
      endsAt
      store {
        id
        name
        slug
      }
      product {
        id
        name
        slug
        thumbnailUrl
      }
      source
      isDemo
      biddingEnabled
      inventoryReserved
      guaranteeVerified
      approvalScope
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## demoAuctionSimulation

`query` → `DemoAuctionSession!` · resolver: `apps.auctions.simulation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query DemoAuctionSimulation($id: UUID!) {
  demoAuctionSimulation(id: $id) {
    id
    previewId
    status
    revision
    currency
    configuration {
      title
      participationTerms
      feeNotice
      cancellationRules
      withdrawalRules
      compensationRules
      scoRules
      currency
      startingPrice
      bidIncrement
      buyerFee
      depositMinimum
      depositPercent
      settlementMode
      maxBids
      paymentHours
      startsAt
      endsAt
    }
    limits
    termsDigest
    startsAt
    endsAt
    expiresAt
    bidCount
    activeBidCount
    demoLeaderAlias
    currentDemoAmount
    nextMinimum
    source
    isDemo
    realBiddingEnabled
    pspVerified
    realFundsHeld
    inventoryReserved
    realWinnerSelected
    orderCreated
  }
}
```

## demoAuctionSimulationForPreview

`query` → `DemoAuctionSession` · resolver: `apps.auctions.simulation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query DemoAuctionSimulationForPreview($id: UUID!) {
  demoAuctionSimulationForPreview(id: $id) {
    id
    previewId
    status
    revision
    currency
    configuration {
      title
      participationTerms
      feeNotice
      cancellationRules
      withdrawalRules
      compensationRules
      scoRules
      currency
      startingPrice
      bidIncrement
      buyerFee
      depositMinimum
      depositPercent
      settlementMode
      maxBids
      paymentHours
      startsAt
      endsAt
    }
    limits
    termsDigest
    startsAt
    endsAt
    expiresAt
    bidCount
    activeBidCount
    demoLeaderAlias
    currentDemoAmount
    nextMinimum
    source
    isDemo
    realBiddingEnabled
    pspVerified
    realFundsHeld
    inventoryReserved
    realWinnerSelected
    orderCreated
  }
}
```

## favorites

`query` → `[FavoriteType!]!` · resolver: `apps.catalog.favorites`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `Int` | opt | `—` |  |

```graphql
query Favorites($first: Int, $beforeId: Int) {
  favorites(first: $first, beforeId: $beforeId) {
    id
    productId
    createdAt
    product {
      id
      name
      slug
      description
      category {
        id
        name
        slug
      }
      media {
        id
        url
        alt
        contentType
      }
      thumbnailUrl
      thumbnailAlt
      priceFrom {
        amount
        currency
      }
      priceTo {
        amount
        currency
      }
      variants {
        id
        name
        sku
      }
      availability
      store {
        id
        name
        slug
        description
        seller {
          displayName
          username
        }
      }
    }
  }
}
```

## featuredProducts

`query` → `ProductPage!` · resolver: `apps.catalog.highlights`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `after` | `String` | opt | `—` |  |

```graphql
query FeaturedProducts($first: Int, $after: String) {
  featuredProducts(first: $first, after: $after) {
    edges {
      cursor
      node {
        id
        name
        slug
        description
        category {
          id
          name
          slug
        }
        media {
          id
          url
          alt
          contentType
        }
        thumbnailUrl
        thumbnailAlt
        priceFrom {
          amount
          currency
        }
        priceTo {
          amount
          currency
        }
        variants {
          id
          name
          sku
        }
        availability
        store {
          id
          name
          slug
          description
        }
      }
    }
    hasNextPage
    totalCount
    endCursor
  }
}
```

## gradeSubmitConfig

`query` → `GradeSubmitConfig!` · resolver: `apps.grading.journey_schema`.



No arguments.

```graphql
query GradeSubmitConfig {
  gradeSubmitConfig {
    enabled
    fuzcakeDelegationEnabled
    pageSize
    maxAffected
    maxEvents
    detailRetentionDays
    lookbackDays
    textMaxLength
    milestones {
      code
      number
      label
      scopes
    }
    ownerOperations
  }
}
```

## gradingBatchCandidates

`query` → `BatchCandidatePage!` · resolver: `apps.grading.batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `packageCode` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query GradingBatchCandidates($packageCode: String, $first: Int, $beforeId: ID) {
  gradingBatchCandidates(
    packageCode: $packageCode
    first: $first
    beforeId: $beforeId
  ) {
    items {
      id
      ownerId
      receiptId
      cardCount
      packageCode
      packageRevision
      organization
      currency
    }
    hasNextPage
    endId
  }
}
```

## gradingPackage

`query` → `GradingPackage!` · resolver: `apps.grading.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `code` | `String!` | req | `—` |  |

```graphql
query GradingPackage($code: String!) {
  gradingPackage(code: $code) {
    code
    organization
    name
    description
    currency
    feePerCard
    handlingFee
    minimumCards
    maximumDeclaredValue
    businessDaysMin
    businessDaysMax
    timelineNote
    delayNotice
    includedFees
    excludedFees
    sourceNote
    validFrom
    validUntil
    published
    revision
    createdAt
    updatedAt
  }
}
```

## gradingPackageHistory

`query` → `GradingPackageHistoryPage!` · resolver: `apps.grading.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `code` | `String!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query GradingPackageHistory($code: String!, $first: Int, $beforeId: ID) {
  gradingPackageHistory(code: $code, first: $first, beforeId: $beforeId) {
    items {
      id
      actorId
      revision
      snapshot
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## gradingPackages

`query` → `GradingPackagePage!` · resolver: `apps.grading.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `organization` | `String` | opt | `—` |  |
| `currency` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query GradingPackages($organization: String, $currency: String, $first: Int, $beforeId: ID) {
  gradingPackages(
    organization: $organization
    currency: $currency
    first: $first
    beforeId: $beforeId
  ) {
    items {
      code
      organization
      name
      description
      currency
      feePerCard
      handlingFee
      minimumCards
      maximumDeclaredValue
      businessDaysMin
      businessDaysMax
      timelineNote
      delayNotice
      includedFees
      excludedFees
      sourceNote
      validFrom
      validUntil
      published
      revision
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## isFavorite

`query` → `Boolean!` · resolver: `apps.catalog.favorites`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `productId` | `ID!` | req | `—` |  |

```graphql
query IsFavorite($productId: ID!) {
  isFavorite(productId: $productId)
}
```

## isNotificationFollowed

`query` → `Boolean!` · resolver: `apps.notifications.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `kind` | `SubscriptionKind!` | req | `—` |  |
| `objectId` | `ID!` | req | `—` |  |

```graphql
query IsNotificationFollowed($kind: SubscriptionKind!, $objectId: ID!) {
  isNotificationFollowed(kind: $kind, objectId: $objectId)
}
```

## loginMethods

`query` → `[String!]!` · resolver: `apps.accounts.schema`.



No arguments.

```graphql
query LoginMethods {
  loginMethods
}
```

## managedProductMedia

`query` → `[ProductMedia!]!` · resolver: `apps.catalog.management_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query ManagedProductMedia($id: UUID!) {
  managedProductMedia(id: $id) {
    id
    url
    alt
    contentType
  }
}
```

## managedProducts

`query` → `[ManagedProductType!]!` · resolver: `apps.catalog.management_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `afterId` | `UUID` | opt | `—` |  |
| `storeId` | `Int` | opt | `—` |  |

```graphql
query ManagedProducts($first: Int, $afterId: UUID, $storeId: Int) {
  managedProducts(first: $first, afterId: $afterId, storeId: $storeId) {
    id
    saleorId
    variantId
    name
    slug
    description
    productTypeId
    categoryId
    sku
    expectedCurrency
    kind
    condition
    language
    tags
    lowStockThreshold
    desiredPublished
    syncStatus
    revision
    createdAt
    updatedAt
    desiredPrice
    storeId
  }
}
```

## managementAccess

`query` → `ManagementAccess!` · resolver: `apps.catalog.management_schema`.



No arguments.

```graphql
query ManagementAccess {
  managementAccess {
    canManageStore
    canManagePlatform
    saleorDashboardUrl
    sellerPublication
    allowedWarehouseIds
  }
}
```

## managementProductTypes

`query` → `[CatalogOption!]!` · resolver: `apps.catalog.management_schema`.



No arguments.

```graphql
query ManagementProductTypes {
  managementProductTypes {
    id
    name
  }
}
```

## managementWarehouses

`query` → `[CatalogOption!]!` · resolver: `apps.catalog.management_schema`.



No arguments.

```graphql
query ManagementWarehouses {
  managementWarehouses {
    id
    name
  }
}
```

## marketplaceAuction

`query` → `GenericScalar!` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query MarketplaceAuction($id: UUID!) {
  marketplaceAuction(id: $id)
}
```

## marketplaceAuctions

`query` → `GenericScalar!` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `mine` | `Boolean` | def | `false` |  |
| `before` | `UUID` | opt | `—` |  |

```graphql
query MarketplaceAuctions($mine: Boolean, $before: UUID) {
  marketplaceAuctions(mine: $mine, before: $before)
}
```

## marketplaceInventoryIntent

`query` → `GenericScalar!` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `auctionId` | `UUID!` | req | `—` |  |
| `beforeEvent` | `ID` | opt | `—` |  |

```graphql
query MarketplaceInventoryIntent($auctionId: UUID!, $beforeEvent: ID) {
  marketplaceInventoryIntent(auctionId: $auctionId, beforeEvent: $beforeEvent)
}
```

## marketplaceInventoryIntents

`query` → `GenericScalar!` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `search` | `String` | opt | `—` |  |
| `createdFrom` | `DateTime` | opt | `—` |  |
| `createdUntil` | `DateTime` | opt | `—` |  |
| `deadlineBefore` | `DateTime` | opt | `—` |  |
| `needsReview` | `Boolean` | opt | `—` |  |
| `productId` | `UUID` | opt | `—` |  |
| `state` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `before` | `ID` | opt | `—` |  |

```graphql
query MarketplaceInventoryIntents($search: String, $createdFrom: DateTime, $createdUntil: DateTime, $deadlineBefore: DateTime, $needsReview: Boolean, $productId: UUID, $state: String, $first: Int, $before: ID) {
  marketplaceInventoryIntents(
    search: $search
    createdFrom: $createdFrom
    createdUntil: $createdUntil
    deadlineBefore: $deadlineBefore
    needsReview: $needsReview
    productId: $productId
    state: $state
    first: $first
    before: $before
  )
}
```

## marketplaceOfferReview

`query` → `GenericScalar!` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `offerId` | `UUID!` | req | `—` |  |
| `beforeEvidence` | `ID` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |

```graphql
query MarketplaceOfferReview($offerId: UUID!, $beforeEvidence: ID, $first: Int) {
  marketplaceOfferReview(
    offerId: $offerId
    beforeEvidence: $beforeEvidence
    first: $first
  )
}
```

## marketplaceProductInventory

`query` → `GenericScalar!` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `createdFrom` | `DateTime` | opt | `—` |  |
| `createdUntil` | `DateTime` | opt | `—` |  |
| `expiresBefore` | `DateTime` | opt | `—` |  |
| `productId` | `UUID!` | req | `—` |  |
| `warehouseId` | `UUID` | opt | `—` |  |
| `kind` | `String` | opt | `—` |  |
| `before` | `String` | opt | `—` |  |

```graphql
query MarketplaceProductInventory($createdFrom: DateTime, $createdUntil: DateTime, $expiresBefore: DateTime, $productId: UUID!, $warehouseId: UUID, $kind: String, $before: String) {
  marketplaceProductInventory(
    createdFrom: $createdFrom
    createdUntil: $createdUntil
    expiresBefore: $expiresBefore
    productId: $productId
    warehouseId: $warehouseId
    kind: $kind
    before: $before
  )
}
```

## me

`query` → `UserType` · resolver: `apps.accounts.schema`.



No arguments.

```graphql
query Me {
  me {
    id
    username
    displayName
    email
    phoneNumber
    emailVerified
    phoneVerified
    role
    firstName
    lastName
    bio
    locale
    dateJoined
    updatedAt
  }
}
```

## multiShopPolicy

`query` → `MultiShopPolicy!` · resolver: `apps.commerce.multi_shop_schema`.



No arguments.

```graphql
query MultiShopPolicy {
  multiShopPolicy {
    enabled
    maxShops
    quoteMinutes
    termsVersion
    instructions
    currencies
    allocationMethod
  }
}
```

## myActivityAccess

`query` → `ActivityAccess!` · resolver: `apps.activity.schema`.



No arguments.

```graphql
query MyActivityAccess {
  myActivityAccess {
    enabled
    role
    allowed
    collectionEnabled
    statisticsAvailable
  }
}
```

## myActivityStatistics

`query` → `ActivityStatisticsResult!` · resolver: `apps.activity.schema`.



No arguments.

```graphql
query MyActivityStatistics {
  myActivityStatistics {
    ok
    metrics {
      interactionCount
      searchCount
      productViewCount
      productViewSeconds
    }
    errors {
      code
      severity
      field
      message
      params
    }
  }
}
```

## myAddress

`query` → `AddressType!` · resolver: `apps.accounts.address_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `Int!` | req | `—` |  |

```graphql
query MyAddress($id: Int!) {
  myAddress(id: $id) {
    id
    label
    recipient
    phoneNumber
    company
    streetLine1
    streetLine2
    city
    district
    region
    postalCode
    country
    deliveryNote
    isDefault
    createdAt
    updatedAt
  }
}
```

## myAuctionFollows

`query` → `AuctionFollowPage!` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `ID` | opt | `—` |  |
| `includeUnfollowed` | `Boolean` | def | `false` |  |

```graphql
query MyAuctionFollows($beforeId: ID, $includeUnfollowed: Boolean) {
  myAuctionFollows(beforeId: $beforeId, includeUnfollowed: $includeUnfollowed) {
    items {
      id
      previewId
      active
      createdAt
      withdrawnAt
      expiresAt
      available
      preview {
        id
        title
        currency
        startsAt
        endsAt
        store {
          id
          name
          slug
        }
        product {
          id
          name
          slug
          thumbnailUrl
        }
        source
        isDemo
        biddingEnabled
        inventoryReserved
        guaranteeVerified
        approvalScope
        createdAt
      }
    }
    hasNextPage
    endId
  }
}
```

## myAuctionPlan

`query` → `AuctionPlan!` · resolver: `apps.auctions.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyAuctionPlan($id: ID!) {
  myAuctionPlan(id: $id) {
    id
    status
    revision
    title
    currency
    startsAt
    endsAt
    productId
    productName
    ownerId
    source
    isDemo
    biddingEnabled
    publiclyListed
    inventoryReserved
    approvalScope
    previewReference
    configuration {
      title
      participationTerms
      feeNotice
      cancellationRules
      withdrawalRules
      compensationRules
      scoRules
      currency
      startingPrice
      bidIncrement
      buyerFee
      depositMinimum
      depositPercent
      settlementMode
      maxBids
      paymentHours
      startsAt
      endsAt
    }
    productSnapshot
    events {
      action
      status
      revision
      configuration {
        title
        participationTerms
        feeNotice
        cancellationRules
        withdrawalRules
        compensationRules
        scoRules
        currency
        startingPrice
        bidIncrement
        buyerFee
        depositMinimum
        depositPercent
        settlementMode
        maxBids
        paymentHours
        startsAt
        endsAt
      }
      productSnapshot
      message
      actorId
      createdAt
    }
    createdAt
    closedAt
    expiresAt
  }
}
```

## myAuctionPlans

`query` → `PlanPage!` · resolver: `apps.auctions.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query MyAuctionPlans($beforeId: ID, $status: String) {
  myAuctionPlans(beforeId: $beforeId, status: $status) {
    items {
      id
      status
      revision
      title
      currency
      startsAt
      endsAt
      productId
      productName
      ownerId
      source
      isDemo
      biddingEnabled
      publiclyListed
      inventoryReserved
      approvalScope
      previewReference
      configuration {
        title
        participationTerms
        feeNotice
        cancellationRules
        withdrawalRules
        compensationRules
        scoRules
        currency
        startingPrice
        bidIncrement
        buyerFee
        depositMinimum
        depositPercent
        settlementMode
        maxBids
        paymentHours
        startsAt
        endsAt
      }
      productSnapshot
      events {
        action
        status
        revision
        configuration {
          title
          participationTerms
          feeNotice
          cancellationRules
          withdrawalRules
          compensationRules
          scoRules
          currency
          startingPrice
          bidIncrement
          buyerFee
          depositMinimum
          depositPercent
          settlementMode
          maxBids
          paymentHours
          startsAt
          endsAt
        }
        productSnapshot
        message
        actorId
        createdAt
      }
      createdAt
      closedAt
      expiresAt
    }
    hasNextPage
    endId
  }
}
```

## myAuctionPreviewPublication

`query` → `PrivateAuctionPreview!` · resolver: `apps.auctions.preview_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query MyAuctionPreviewPublication($id: UUID!) {
  myAuctionPreviewPublication(id: $id) {
    id
    planId
    planRevision
    ownerId
    status
    revision
    configuration {
      title
      participationTerms
      feeNotice
      cancellationRules
      withdrawalRules
      compensationRules
      scoRules
      currency
      startingPrice
      bidIncrement
      buyerFee
      depositMinimum
      depositPercent
      settlementMode
      maxBids
      paymentHours
      startsAt
      endsAt
    }
    productSnapshot
    events {
      status
      reason
      revision
      actorId
      createdAt
    }
    isDemo
    biddingEnabled
    createdAt
  }
}
```

## myBuyingProposals

`query` → `BuyingProposalPage!` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyBuyingProposals($first: Int, $beforeId: ID) {
  myBuyingProposals(first: $first, beforeId: $beforeId) {
    items {
      isHidden
      moderationRevision
      moderationReason
      id
      requestId
      storeId
      body
      status
      revision
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## myBuyingRequests

`query` → `BuyingPostPage!` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyBuyingRequests($first: Int, $beforeId: ID) {
  myBuyingRequests(first: $first, beforeId: $beforeId) {
    items {
      isHidden
      moderationRevision
      moderationReason
      id
      title
      body
      status
      revision
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## myCarrierChange

`query` → `CarrierChange!` · resolver: `apps.commerce.carrier_change_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyCarrierChange($id: ID!) {
  myCarrierChange(id: $id) {
    id
    orderId
    entitlementId
    storeId
    storeName
    status
    revision
    baseDeliveryRevision
    appliedDeliveryRevision
    reason
    previous {
      optionName
      carrierCode
      carrierName
      feePayer
      feeNotice
      instructions
    }
    proposed {
      optionName
      carrierCode
      carrierName
      feePayer
      feeNotice
      instructions
    }
    requestedBy
    createdAt
    decidedAt
    events {
      status
      displayName
      createdAt
    }
  }
}
```

## myCarrierChanges

`query` → `CarrierChangePage!` · resolver: `apps.commerce.carrier_change_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `orderId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query MyCarrierChanges($first: Int, $beforeId: ID, $orderId: ID, $status: String) {
  myCarrierChanges(
    first: $first
    beforeId: $beforeId
    orderId: $orderId
    status: $status
  ) {
    items {
      id
      orderId
      entitlementId
      storeId
      storeName
      status
      revision
      baseDeliveryRevision
      appliedDeliveryRevision
      reason
      previous {
        optionName
        carrierCode
        carrierName
        feePayer
        feeNotice
        instructions
      }
      proposed {
        optionName
        carrierCode
        carrierName
        feePayer
        feeNotice
        instructions
      }
      requestedBy
      createdAt
      decidedAt
      events {
        status
        displayName
        createdAt
      }
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## myCart

`query` → `CartResult!` · resolver: `apps.commerce.schema`.



No arguments.

```graphql
query MyCart {
  myCart {
    ok
    cart {
      lines {
        variantId
        quantity
        name
        sku
        quantityAvailable
        localPurchaseAllowed
        productId
        productName
        productSlug
        thumbnailUrl
        unitPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
        totalPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
      }
      subtotalPrice {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      shippingPrice {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      totalPrice {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      updatedAt
    }
    errors {
      code
      severity
      field
      message
      params
    }
    warnings {
      code
      severity
      field
      message
      params
    }
    context {
      ownerScope
      displayName
      maxQuantityPerLine
      maxLines
      writesBlocked
    }
  }
}
```

## myCheckout

`query` → `CheckoutResult!` · resolver: `apps.commerce.checkout_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `auctionOfferId` | `UUID` | opt | `—` |  |

```graphql
query MyCheckout($auctionOfferId: UUID) {
  myCheckout(auctionOfferId: $auctionOfferId) {
    ok
    checkout {
      cart {
        lines {
          variantId
          quantity
          name
          sku
          quantityAvailable
          localPurchaseAllowed
          productId
          productName
          productSlug
          thumbnailUrl
          unitPrice {
            net {
              amount
              currency
            }
            gross {
              amount
              currency
            }
          }
          totalPrice {
            net {
              amount
              currency
            }
            gross {
              amount
              currency
            }
          }
        }
        subtotalPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
        shippingPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
        totalPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
        updatedAt
      }
      email
      shippingRequired
      shippingAddress {
        firstName
        lastName
        companyName
        streetAddress1
        streetAddress2
        city
        cityArea
        postalCode
        country
        countryArea
        phone
      }
      billingAddress {
        firstName
        lastName
        companyName
        streetAddress1
        streetAddress2
        city
        cityArea
        postalCode
        country
        countryArea
        phone
      }
      selectedOptionId
      selectedOptionName
      detailsComplete
      missingFields
      preparationIssues
    }
    errors {
      code
      severity
      field
      message
      params
    }
    warnings {
      code
      severity
      field
      message
      params
    }
  }
}
```

## myCheckoutSellerDelivery

`query` → `GenericScalar!` · resolver: `apps.commerce.seller_delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `auctionOfferId` | `UUID` | opt | `—` |  |

```graphql
query MyCheckoutSellerDelivery($auctionOfferId: UUID) {
  myCheckoutSellerDelivery(auctionOfferId: $auctionOfferId)
}
```

## myConversation

`query` → `DirectConversationView!` · resolver: `apps.conversations.direct_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query MyConversation($id: UUID!) {
  myConversation(id: $id) {
    id
    displayName
    role
    revision
    blockedByMe
    canSend
    unreadCount
    lastMessage {
      id
      conversationId
      body
      displayName
      role
      revision
      editedAt
      deletedAt
      createdAt
      quote {
        id
        body
        displayName
        editedAt
        deletedAt
      }
      attachments {
        id
        state
        contentType
        size
        width
        height
        duration
        expiresAt
        url
        createdAt
      }
    }
    createdAt
    updatedAt
  }
}
```

## myConversationMessages

`query` → `DirectMessagePage!` · resolver: `apps.conversations.direct_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `search` | `String` | opt | `—` |  |

```graphql
query MyConversationMessages($id: UUID!, $first: Int, $beforeId: ID, $search: String) {
  myConversationMessages(
    id: $id
    first: $first
    beforeId: $beforeId
    search: $search
  ) {
    items {
      id
      conversationId
      body
      displayName
      role
      revision
      editedAt
      deletedAt
      createdAt
      quote {
        id
        body
        displayName
        editedAt
        deletedAt
      }
      attachments {
        id
        state
        contentType
        size
        width
        height
        duration
        expiresAt
        url
        createdAt
      }
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## myConversations

`query` → `DirectConversationPage!` · resolver: `apps.conversations.direct_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `String` | opt | `—` |  |
| `search` | `String` | opt | `—` |  |
| `unreadOnly` | `Boolean` | opt | `—` |  |

```graphql
query MyConversations($first: Int, $beforeId: String, $search: String, $unreadOnly: Boolean) {
  myConversations(
    first: $first
    beforeId: $beforeId
    search: $search
    unreadOnly: $unreadOnly
  ) {
    items {
      id
      displayName
      role
      revision
      blockedByMe
      canSend
      unreadCount
      lastMessage {
        id
        conversationId
        body
        displayName
        role
        revision
        editedAt
        deletedAt
        createdAt
        quote {
          id
          body
          displayName
          editedAt
          deletedAt
        }
        attachments {
          id
          state
          contentType
          size
          width
          height
          duration
          expiresAt
          url
          createdAt
        }
      }
      createdAt
      updatedAt
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## myDemoAuctionBids

`query` → `[DemoAuctionBid!]!` · resolver: `apps.auctions.simulation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query MyDemoAuctionBids($id: UUID!) {
  myDemoAuctionBids(id: $id) {
    id
    sessionId
    sessionRevision
    sequence
    amount
    participantAlias
    withdrawn
    withdrawnAt
    createdAt
    source
    isDemo
  }
}
```

## myDemoAuctionFollows

`query` → `AuctionFollowPage!` · resolver: `apps.auctions.preview_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `ID` | opt | `—` |  |
| `includeUnfollowed` | `Boolean` | def | `false` |  |

```graphql
query MyDemoAuctionFollows($beforeId: ID, $includeUnfollowed: Boolean) {
  myDemoAuctionFollows(beforeId: $beforeId, includeUnfollowed: $includeUnfollowed) {
    items {
      id
      previewId
      active
      createdAt
      withdrawnAt
      expiresAt
      available
      preview {
        id
        title
        currency
        startsAt
        endsAt
        store {
          id
          name
          slug
        }
        product {
          id
          name
          slug
          thumbnailUrl
        }
        source
        isDemo
        biddingEnabled
        inventoryReserved
        guaranteeVerified
        approvalScope
        createdAt
      }
    }
    hasNextPage
    endId
  }
}
```

## myDemoAuctionParticipation

`query` → `DemoAuctionParticipant` · resolver: `apps.auctions.simulation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query MyDemoAuctionParticipation($id: UUID!) {
  myDemoAuctionParticipation(id: $id) {
    id
    sessionId
    guaranteeRevision
    guaranteeStatus
    confirmedDemoAmount
    guaranteeExpiresAt
    requiredForNextBid
    sufficientForNextBid
    localWindowOpen
    bidCount
    acceptedTermsDigest
    source
    pspVerified
    realFundsHeld
    guaranteeEvents {
      status
      amount
      revision
      createdAt
    }
  }
}
```

## myDemoGradingReturn

`query` → `GradingReturn!` · resolver: `apps.grading.return_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyDemoGradingReturn($id: ID!) {
  myDemoGradingReturn(id: $id) {
    id
    submissionId
    resultId
    decisionId
    ownerId
    status
    revision
    source
    isDemo
    realShipmentCreated
    physicalReceiptConfirmed
    ownerConfirmedDemo
    cardCount
    cardReferences
    address {
      recipient
      phoneNumber
      company
      streetLine1
      streetLine2
      city
      district
      region
      postalCode
      country
      deliveryNote
    }
    carrier
    trackingNumber
    events {
      evidenceReference
      status
      revision
      observedAt
      location
      message
      createdAt
      actorId
    }
    createdAt
    lastObservedAt
    closedAt
    privateExpiresAt
  }
}
```

## myDemoGradingReturns

`query` → `ReturnPage!` · resolver: `apps.grading.return_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query MyDemoGradingReturns($beforeId: ID, $status: String) {
  myDemoGradingReturns(beforeId: $beforeId, status: $status) {
    items {
      id
      submissionId
      resultId
      decisionId
      ownerId
      status
      revision
      source
      isDemo
      realShipmentCreated
      physicalReceiptConfirmed
      ownerConfirmedDemo
      cardCount
      cardReferences
      address {
        recipient
        phoneNumber
        company
        streetLine1
        streetLine2
        city
        district
        region
        postalCode
        country
        deliveryNote
      }
      carrier
      trackingNumber
      events {
        evidenceReference
        status
        revision
        observedAt
        location
        message
        createdAt
        actorId
      }
      createdAt
      lastObservedAt
      closedAt
      privateExpiresAt
    }
    hasNextPage
    endId
  }
}
```

## myDemoPhoneVerification

`query` → `PhoneDemoState!` · resolver: `apps.accounts.phone_demo_schema`.



No arguments.

```graphql
query MyDemoPhoneVerification {
  myDemoPhoneVerification {
    phonePresent
    realPhoneVerified
    demoPhoneVerified
    demoVerifiedAt
    demoExpiresAt
    source
    isDemo
    challenge {
      id
      clientReference
      status
      phoneMasked
      expiresAt
      createdAt
      verifiedAt
      attemptsRemaining
      digits
      source
      isDemo
      realSmsSent
    }
  }
}
```

## myDemoShipments

`query` → `[DemoShipmentType!]!` · resolver: `apps.commerce.demo_shipping_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MyDemoShipments($orderId: ID!) {
  myDemoShipments(orderId: $orderId) {
    carrierVerified
    nativeFulfillmentCreated
    storeId
    id
    orderId
    source
    isDemo
    carrier
    trackingNumber
    status
    revision
    createdAt
    updatedAt
    events {
      evidenceReference
      id
      revision
      status
      location
      message
      occurredAt
      recordedAt
      actorId
    }
  }
}
```

## myDemoSmsMessage

`query` → `DemoSmsMessage` · resolver: `apps.accounts.phone_demo_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `challengeId` | `UUID!` | req | `—` |  |

```graphql
query MyDemoSmsMessage($challengeId: UUID!) {
  myDemoSmsMessage(challengeId: $challengeId) {
    challengeId
    phoneMasked
    code
    message
    expiresAt
    source
    isDemo
    realSmsSent
  }
}
```

## myFuzcakeDeliveries

`query` → `FuzcakeDeliveryPage!` · resolver: `apps.commerce.fuzcake_delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `orderId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |
| `search` | `String` | opt | `—` |  |

```graphql
query MyFuzcakeDeliveries($first: Int, $beforeId: ID, $orderId: ID, $status: String, $search: String) {
  myFuzcakeDeliveries(
    first: $first
    beforeId: $beforeId
    orderId: $orderId
    status: $status
    search: $search
  ) {
    items {
      id
      orderId
      entitlementId
      storeName
      trackingNumber
      status
      revision
      deliveryRevision
      fee {
        amount
        currency
      }
      feeFinalized
      feePayer
      feeNotice
      source
      isFuzcake
      carrierVerified
      nativeFulfillmentCreated
      shipmentId
      createdAt
      updatedAt
      events {
        status
        kind
        revision
        displayName
        fee {
          amount
          currency
        }
        feeFinalized
        location
        message
        occurredAt
        recordedAt
      }
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## myFuzcakeDelivery

`query` → `FuzcakeDeliveryView!` · resolver: `apps.commerce.fuzcake_delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyFuzcakeDelivery($id: ID!) {
  myFuzcakeDelivery(id: $id) {
    id
    orderId
    entitlementId
    storeName
    trackingNumber
    status
    revision
    deliveryRevision
    fee {
      amount
      currency
    }
    feeFinalized
    feePayer
    feeNotice
    source
    isFuzcake
    carrierVerified
    nativeFulfillmentCreated
    shipmentId
    createdAt
    updatedAt
    events {
      status
      kind
      revision
      displayName
      fee {
        amount
        currency
      }
      feeFinalized
      location
      message
      occurredAt
      recordedAt
    }
  }
}
```

## myGradeSubmitHistory

`query` → `GradeSubmitHistory!` · resolver: `apps.grading.journey_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `submissionId` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyGradeSubmitHistory($submissionId: ID!, $first: Int, $beforeId: ID) {
  myGradeSubmitHistory(
    submissionId: $submissionId
    first: $first
    beforeId: $beforeId
  ) {
    items {
      id
      kind
      milestone
      revision
      cardReferences
      occurredAt
      recordedAt
      publicMessage
      isRedacted
      privateExpiresAt
      sourceKind
      sourceId
      capacity
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## myGradeSubmitJourney

`query` → `GradeSubmitJourney!` · resolver: `apps.grading.journey_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `submissionId` | `ID!` | req | `—` |  |

```graphql
query MyGradeSubmitJourney($submissionId: ID!) {
  myGradeSubmitJourney(submissionId: $submissionId) {
    submissionId
    submissionStatus
    submissionRevision
    revision
    status
    cards {
      reference
      milestone
      currentMilestone
      checkRequired
      listingState
      publicationObservedAt
    }
    completedAt
    hasOpenCase
    source
    providerVerified
  }
}
```

## myGradeSubmitJourneys

`query` → `GradeSubmitPage!` · resolver: `apps.grading.journey_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `cursor` | `String` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |
| `packageCode` | `String` | opt | `—` |  |
| `cardQuery` | `String` | opt | `—` |  |
| `milestone` | `String` | opt | `—` |  |
| `checkRequired` | `Boolean` | opt | `—` |  |
| `outboundBatchId` | `ID` | opt | `—` |  |
| `internationalReturnId` | `ID` | opt | `—` |  |
| `ownerReturnId` | `ID` | opt | `—` |  |

```graphql
query MyGradeSubmitJourneys($first: Int, $cursor: String, $status: String, $packageCode: String, $cardQuery: String, $milestone: String, $checkRequired: Boolean, $outboundBatchId: ID, $internationalReturnId: ID, $ownerReturnId: ID) {
  myGradeSubmitJourneys(
    first: $first
    cursor: $cursor
    status: $status
    packageCode: $packageCode
    cardQuery: $cardQuery
    milestone: $milestone
    checkRequired: $checkRequired
    outboundBatchId: $outboundBatchId
    internationalReturnId: $internationalReturnId
    ownerReturnId: $ownerReturnId
  ) {
    items {
      submissionId
      submissionStatus
      submissionRevision
      revision
      status
      cards {
        reference
        milestone
        currentMilestone
        checkRequired
        listingState
        publicationObservedAt
      }
      completedAt
      hasOpenCase
      source
      providerVerified
    }
    totalCount
    hasNextPage
    nextCursor
  }
}
```

## myGradingBatch

`query` → `GradingBatch!` · resolver: `apps.grading.batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyGradingBatch($id: ID!) {
  myGradingBatch(id: $id) {
    id
    code
    organization
    serviceName
    status
    revision
    createdAt
    updatedAt
    packageCode
    packageRevision
    members {
      submissionId
      receiptId
      cards
      active
    }
    carrier
    trackingNumber
    dispatchedAt
    lastObservedAt
    source
    proofUrl
  }
}
```

## myGradingBatchHistory

`query` → `BatchHistoryPage!` · resolver: `apps.grading.batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyGradingBatchHistory($id: ID!, $first: Int, $beforeId: ID) {
  myGradingBatchHistory(id: $id, first: $first, beforeId: $beforeId) {
    items {
      id
      status
      observedAt
      publicMessage
      revision
      source
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## myGradingBatches

`query` → `GradingBatchPage!` · resolver: `apps.grading.batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `status` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyGradingBatches($status: String, $first: Int, $beforeId: ID) {
  myGradingBatches(status: $status, first: $first, beforeId: $beforeId) {
    items {
      id
      code
      organization
      serviceName
      status
      revision
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## myGradingCase

`query` → `GradingCase!` · resolver: `apps.grading.case_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyGradingCase($id: ID!) {
  myGradingCase(id: $id) {
    id
    submissionId
    kind
    shipmentLeg
    status
    revision
    nextUpdateAt
    closedAt
    createdAt
    updatedAt
    details
    context
  }
}
```

## myGradingCaseHistory

`query` → `GradingCaseHistoryPage!` · resolver: `apps.grading.case_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyGradingCaseHistory($id: ID!, $first: Int, $beforeId: ID) {
  myGradingCaseHistory(id: $id, first: $first, beforeId: $beforeId) {
    items {
      id
      status
      reason
      message
      nextUpdateAt
      revision
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## myGradingCases

`query` → `GradingCasePage!` · resolver: `apps.grading.case_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `status` | `String` | opt | `—` |  |
| `kind` | `String` | opt | `—` |  |
| `shipmentLeg` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyGradingCases($status: String, $kind: String, $shipmentLeg: String, $first: Int, $beforeId: ID) {
  myGradingCases(
    status: $status
    kind: $kind
    shipmentLeg: $shipmentLeg
    first: $first
    beforeId: $beforeId
  ) {
    items {
      id
      submissionId
      kind
      shipmentLeg
      status
      revision
      nextUpdateAt
      closedAt
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## myGradingListingOffer

`query` → `ListingOffer!` · resolver: `apps.grading.listing_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `submissionId` | `ID!` | req | `—` |  |

```graphql
query MyGradingListingOffer($submissionId: ID!) {
  myGradingListingOffer(submissionId: $submissionId) {
    submissionId
    resultId
    submissionRevision
    storeId
    currency
    termsVersion
    terms
    offerDigest
    cards {
      reference
      name
      outcome
      grade
      certificateNumber
      organization
      certificateVerified
    }
    conditions
    languages
    source
    isDemo
    publicationPerformed
  }
}
```

## myGradingListingRequest

`query` → `GradingListingRequest!` · resolver: `apps.grading.listing_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query MyGradingListingRequest($id: UUID!) {
  myGradingListingRequest(id: $id) {
    id
    submissionId
    resultId
    sourceRevision
    storeId
    status
    revision
    title
    price
    currency
    condition
    language
    productId
    draftCreated
    source
    isDemo
    nativeWritePerformed
    publicationPerformed
    inventoryReserved
    certificateVerified
    card {
      reference
      name
      outcome
      grade
      certificateNumber
      organization
      certificateVerified
    }
    terms {
      version
      notice
    }
    sellerNote
    events {
      status
      revision
      message
      createdAt
    }
    createdAt
    closedAt
    privateExpiresAt
  }
}
```

## myGradingListingRequests

`query` → `ListingPage!` · resolver: `apps.grading.listing_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `UUID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query MyGradingListingRequests($beforeId: UUID, $status: String) {
  myGradingListingRequests(beforeId: $beforeId, status: $status) {
    items {
      id
      submissionId
      resultId
      sourceRevision
      storeId
      status
      revision
      title
      price
      currency
      condition
      language
      productId
      draftCreated
      source
      isDemo
      nativeWritePerformed
      publicationPerformed
      inventoryReserved
      certificateVerified
      card {
        reference
        name
        outcome
        grade
        certificateNumber
        organization
        certificateVerified
      }
      terms {
        version
        notice
      }
      sellerNote
      events {
        status
        revision
        message
        createdAt
      }
      createdAt
      closedAt
      privateExpiresAt
    }
    hasNextPage
    endId
  }
}
```

## myGradingReceipt

`query` → `IntakeReceipt` · resolver: `apps.grading.receipt_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyGradingReceipt($id: ID!) {
  myGradingReceipt(id: $id) {
    id
    submissionId
    payload
    observedIssues
    unresolvedIssues
    images {
      id
      kind
      cardReference
      url
      size
      createdAt
    }
    recordedRevision
    submissionRevision
    submissionStatus
    createdAt
  }
}
```

## myGradingReceiptHistory

`query` → `IntakeReceiptPage!` · resolver: `apps.grading.receipt_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyGradingReceiptHistory($id: ID!, $first: Int, $beforeId: ID) {
  myGradingReceiptHistory(id: $id, first: $first, beforeId: $beforeId) {
    items {
      id
      submissionId
      payload
      observedIssues
      unresolvedIssues
      images {
        id
        kind
        cardReference
        url
        size
        createdAt
      }
      recordedRevision
      submissionRevision
      submissionStatus
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## myGradingResults

`query` → `[GradingResult!]!` · resolver: `apps.grading.result_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `submissionId` | `ID!` | req | `—` |  |

```graphql
query MyGradingResults($submissionId: ID!) {
  myGradingResults(submissionId: $submissionId) {
    id
    submissionId
    batchId
    version
    recordedSubmissionRevision
    submissionRevision
    submissionStatus
    isLatest
    source
    isDemo
    certificateVerified
    recordsChecked
    organization
    receivedAt
    carrier
    trackingNumber
    publicMessage
    cards {
      reference
      name
      outcome
      grade
      certificateNumber
      identityMatches
      reason
      notes
      received
      certificateVerified
    }
    unresolvedIssues {
      reference
      code
    }
    createdAt
    canConfirm
    ownerDecision {
      id
      resultId
      submissionId
      decision
      requestedAction
      actionExecuted
      isDemo
      message
      submissionRevision
      createdAt
    }
  }
}
```

## myGradingReturn

`query` → `GradingReturn!` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyGradingReturn($id: ID!) {
  myGradingReturn(id: $id) {
    id
    submissionId
    resultId
    decisionId
    ownerId
    status
    revision
    source
    isDemo
    realShipmentCreated
    physicalReceiptConfirmed
    ownerConfirmedDemo
    cardCount
    cardReferences
    address {
      recipient
      phoneNumber
      company
      streetLine1
      streetLine2
      city
      district
      region
      postalCode
      country
      deliveryNote
    }
    carrier
    trackingNumber
    events {
      evidenceReference
      status
      revision
      observedAt
      location
      message
      createdAt
      actorId
    }
    createdAt
    lastObservedAt
    closedAt
    privateExpiresAt
  }
}
```

## myGradingReturnBatch

`query` → `GradingReturnBatch!` · resolver: `apps.grading.return_batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyGradingReturnBatch($id: ID!) {
  myGradingReturnBatch(id: $id) {
    id
    outboundBatchId
    status
    revision
    source
    isDemo
    carrier
    trackingNumber
    dispatchedAt
    lastObservedAt
    privateExpiresAt
    cardCount
    submissionCount
    members
    createdAt
    updatedAt
  }
}
```

## myGradingReturnBatchHistory

`query` → `GradingReturnBatchHistory!` · resolver: `apps.grading.return_batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyGradingReturnBatchHistory($id: ID!, $first: Int, $beforeId: ID) {
  myGradingReturnBatchHistory(id: $id, first: $first, beforeId: $beforeId) {
    items {
      id
      status
      revision
      observedAt
      location
      publicMessage
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## myGradingReturnBatches

`query` → `GradingReturnBatchPage!` · resolver: `apps.grading.return_batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `status` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyGradingReturnBatches($status: String, $first: Int, $beforeId: ID) {
  myGradingReturnBatches(status: $status, first: $first, beforeId: $beforeId) {
    items {
      id
      outboundBatchId
      status
      revision
      source
      isDemo
      carrier
      trackingNumber
      dispatchedAt
      lastObservedAt
      privateExpiresAt
      cardCount
      submissionCount
      members
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## myGradingReturns

`query` → `ReturnPage!` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query MyGradingReturns($beforeId: ID, $status: String) {
  myGradingReturns(beforeId: $beforeId, status: $status) {
    items {
      id
      submissionId
      resultId
      decisionId
      ownerId
      status
      revision
      source
      isDemo
      realShipmentCreated
      physicalReceiptConfirmed
      ownerConfirmedDemo
      cardCount
      cardReferences
      address {
        recipient
        phoneNumber
        company
        streetLine1
        streetLine2
        city
        district
        region
        postalCode
        country
        deliveryNote
      }
      carrier
      trackingNumber
      events {
        evidenceReference
        status
        revision
        observedAt
        location
        message
        createdAt
        actorId
      }
      createdAt
      lastObservedAt
      closedAt
      privateExpiresAt
    }
    hasNextPage
    endId
  }
}
```

## myGradingSubmission

`query` → `GradingSubmission!` · resolver: `apps.grading.submission_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyGradingSubmission($id: ID!) {
  myGradingSubmission(id: $id) {
    resultIsDemo
    id
    cards {
      reference
      name
      declaredValue
      setName
      number
      language
      notes
    }
    packageSnapshot
    policySnapshot
    feeTotal {
      amount
      currency
    }
    status
    revision
    canCancel
    createdAt
    updatedAt
  }
}
```

## myGradingSubmissionHistory

`query` → `GradingSubmissionHistoryPage!` · resolver: `apps.grading.submission_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyGradingSubmissionHistory($id: ID!, $first: Int, $beforeId: ID) {
  myGradingSubmissionHistory(id: $id, first: $first, beforeId: $beforeId) {
    items {
      resultIsDemo
      resultId
      receiptId
      batchId
      id
      status
      reason
      message
      revision
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## myGradingSubmissionProgress

`query` → `GradingProgress!` · resolver: `apps.grading.progress_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `submissionId` | `ID!` | req | `—` |  |

```graphql
query MyGradingSubmissionProgress($submissionId: ID!) {
  myGradingSubmissionProgress(submissionId: $submissionId) {
    journey {
      submissionId
      submissionStatus
      submissionRevision
      revision
      status
      cards {
        reference
        milestone
        currentMilestone
        checkRequired
        listingState
        publicationObservedAt
      }
      completedAt
      hasOpenCase
      source
      providerVerified
    }
    submissionId
    status
    revision
    createdAt
    updatedAt
    observedAt
    components {
      key
      availability
      coverage
      totalCount
      latest {
        id
        status
        revision
        version
        source
        isDemo
        updatedAt
        requestedAction
      }
      statusCounts {
        status
        count
      }
    }
  }
}
```

## myGradingSubmissions

`query` → `GradingSubmissionPage!` · resolver: `apps.grading.submission_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query MyGradingSubmissions($first: Int, $beforeId: ID, $status: String) {
  myGradingSubmissions(first: $first, beforeId: $beforeId, status: $status) {
    items {
      resultIsDemo
      id
      packageCode
      cardCount
      status
      revision
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## myHeldOrderFundAllocations

`query` → `[HeldOrderFunds!]!` · resolver: `apps.commerce.multi_shop_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MyHeldOrderFundAllocations($orderId: ID!) {
  myHeldOrderFundAllocations(orderId: $orderId) {
    id
    allocationId
    storeId
    orderId
    status
    revision
    amount
    currency
    buyerCompleted
    sellersCompleted
    sellersRequired
    source
    bankTransferPerformed
    pspHoldVerified
    instructions
  }
}
```

## myHeldOrderFunds

`query` → `HeldOrderFunds` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |
| `allocationId` | `ID` | opt | `—` |  |

```graphql
query MyHeldOrderFunds($orderId: ID!, $allocationId: ID) {
  myHeldOrderFunds(orderId: $orderId, allocationId: $allocationId) {
    id
    allocationId
    storeId
    orderId
    status
    revision
    amount
    currency
    buyerCompleted
    sellersCompleted
    sellersRequired
    source
    bankTransferPerformed
    pspHoldVerified
    instructions
  }
}
```

## myHeldOrderFundsHistory

`query` → `[GovernanceEvent!]!` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |
| `allocationId` | `ID` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyHeldOrderFundsHistory($orderId: ID!, $allocationId: ID, $beforeId: ID) {
  myHeldOrderFundsHistory(
    orderId: $orderId
    allocationId: $allocationId
    beforeId: $beforeId
  ) {
    id
    kind
    actorKind
    message
    createdAt
    evidenceReference
  }
}
```

## myIdentitySubmission

`query` → `IdentitySubmission!` · resolver: `apps.accounts.identity_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |

```graphql
query MyIdentitySubmission($id: UUID!) {
  myIdentitySubmission(id: $id) {
    id
    ownerId
    status
    revision
    createdAt
    expiresAt
    source
    officialIdentityVerified
    legalName
    country
    evidenceReference
    events {
      revision
      action
      status
      legalName
      country
      evidenceReference
      message
      createdAt
      actorId
      evidenceImages {
        id
        evidenceReference
        kind
        size
        createdRevision
        createdAt
        url
      }
    }
    evidenceImages {
      id
      evidenceReference
      kind
      size
      createdRevision
      createdAt
      url
    }
  }
}
```

## myIdentitySubmissions

`query` → `IdentityPage!` · resolver: `apps.accounts.identity_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `UUID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query MyIdentitySubmissions($beforeId: UUID, $status: String) {
  myIdentitySubmissions(beforeId: $beforeId, status: $status) {
    submissions {
      id
      ownerId
      status
      revision
      createdAt
      expiresAt
      source
      officialIdentityVerified
      legalName
      country
      evidenceReference
      events {
        revision
        action
        status
        legalName
        country
        evidenceReference
        message
        createdAt
        actorId
        evidenceImages {
          id
          evidenceReference
          kind
          size
          createdRevision
          createdAt
          url
        }
      }
      evidenceImages {
        id
        evidenceReference
        kind
        size
        createdRevision
        createdAt
        url
      }
    }
    hasNextPage
    endId
  }
}
```

## myManagedProducts

`query` → `[ManagedProductType!]!` · resolver: `apps.catalog.management_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `afterId` | `UUID` | opt | `—` |  |

```graphql
query MyManagedProducts($first: Int, $afterId: UUID) {
  myManagedProducts(first: $first, afterId: $afterId) {
    id
    saleorId
    variantId
    name
    slug
    description
    productTypeId
    categoryId
    sku
    expectedCurrency
    kind
    condition
    language
    tags
    lowStockThreshold
    desiredPublished
    syncStatus
    revision
    createdAt
    updatedAt
    desiredPrice
    storeId
  }
}
```

## myMessageAction

`query` → `DirectActionStatus` · resolver: `apps.conversations.direct_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |

```graphql
query MyMessageAction($clientReference: UUID!) {
  myMessageAction(clientReference: $clientReference) {
    kind
    createdAt
    conversation {
      id
      displayName
      role
      revision
      blockedByMe
      canSend
      unreadCount
      lastMessage {
        id
        conversationId
        body
        displayName
        role
        revision
        editedAt
        deletedAt
        createdAt
        quote {
          id
          body
          displayName
          editedAt
          deletedAt
        }
        attachments {
          id
          state
          contentType
          size
          width
          height
          duration
          expiresAt
          url
          createdAt
        }
      }
      createdAt
      updatedAt
    }
    message {
      id
      conversationId
      body
      displayName
      role
      revision
      editedAt
      deletedAt
      createdAt
      quote {
        id
        body
        displayName
        editedAt
        deletedAt
      }
      attachments {
        id
        state
        contentType
        size
        width
        height
        duration
        expiresAt
        url
        createdAt
      }
    }
    attachment {
      id
      state
      contentType
      size
      width
      height
      duration
      expiresAt
      url
      createdAt
    }
  }
}
```

## myMessagingAccess

`query` → `DirectAccess!` · resolver: `apps.conversations.direct_schema`.



No arguments.

```graphql
query MyMessagingAccess {
  myMessagingAccess {
    accountScope
    enabled
    uploadsEnabled
    maxFileBytes
    mediaRetentionDays
  }
}
```

## myMultiShopQuote

`query` → `MultiShopQuote!` · resolver: `apps.commerce.multi_shop_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `paymentMethod` | `String` | def | `"COD"` |  |

```graphql
query MyMultiShopQuote($paymentMethod: String) {
  myMultiShopQuote(paymentMethod: $paymentMethod) {
    paymentMethod
    expectedUpdatedAt
    currency
    total {
      amount
      currency
    }
    termsVersion
    instructions
    allocationMethod
    quoteDigest
    expiresAt
    shops {
      storeId
      storeName
      quantity
      amount {
        amount
        currency
      }
      merchandise {
        amount
        currency
      }
      originalGross {
        amount
        currency
      }
      adjustment {
        amount
        currency
      }
      nativeShipping {
        amount
        currency
      }
      deliveryName
      feePayer
    }
  }
}
```

## myNotificationSubscriptions

`query` → `SubscriptionPage!` · resolver: `apps.notifications.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `kind` | `SubscriptionKind` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `first` | `Int` | def | `20` |  |

```graphql
query MyNotificationSubscriptions($kind: SubscriptionKind, $beforeId: ID, $first: Int) {
  myNotificationSubscriptions(kind: $kind, beforeId: $beforeId, first: $first) {
    items {
      id
      kind
      objectId
      label
      target
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## myNotificationSummary

`query` → `NotificationSummary!` · resolver: `apps.notifications.schema`.



No arguments.

```graphql
query MyNotificationSummary {
  myNotificationSummary {
    unreadCount
    latestId
    categories {
      id
      label
      description
      totalCount
      unreadCount
      enabled
    }
  }
}
```

## myNotifications

`query` → `NotificationPage!` · resolver: `apps.notifications.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `category` | `String` | opt | `—` |  |
| `unreadOnly` | `Boolean` | def | `false` |  |
| `sort` | `NotificationSort` | def | `NEWEST` |  |
| `after` | `String` | opt | `—` |  |
| `first` | `Int` | def | `20` |  |

```graphql
query MyNotifications($category: String, $unreadOnly: Boolean, $sort: NotificationSort, $after: String, $first: Int) {
  myNotifications(
    category: $category
    unreadOnly: $unreadOnly
    sort: $sort
    after: $after
    first: $first
  ) {
    items {
      id
      category
      kind
      title
      body
      target
      createdAt
      readAt
    }
    hasNextPage
    endCursor
    latestId
  }
}
```

## myOrder

`query` → `BuyerOrder!` · resolver: `apps.commerce.order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyOrder($id: ID!) {
  myOrder(id: $id) {
    paymentMethod
    id
    number
    status
    created
    updatedAt
    observedAt
    isPaid
    chargeStatus
    totalCharged {
      amount
      currency
    }
    email
    shippingRequired
    shippingMethod
    shippingAddress {
      firstName
      lastName
      companyName
      streetAddress1
      streetAddress2
      city
      cityArea
      postalCode
      country
      countryArea
      phone
    }
    billingAddress {
      firstName
      lastName
      companyName
      streetAddress1
      streetAddress2
      city
      cityArea
      postalCode
      country
      countryArea
      phone
    }
    subtotal {
      net {
        amount
        currency
      }
      gross {
        amount
        currency
      }
    }
    shippingPrice {
      net {
        amount
        currency
      }
      gross {
        amount
        currency
      }
    }
    total {
      net {
        amount
        currency
      }
      gross {
        amount
        currency
      }
    }
    lines {
      productName
      variantName
      sku
      quantity
      unitPrice {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      totalPrice {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
    }
    attentionReasons
  }
}
```

## myOrderCancellationAgreements

`query` → `[CancellationAgreement!]!` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyOrderCancellationAgreements($orderId: ID!, $beforeId: ID) {
  myOrderCancellationAgreements(orderId: $orderId, beforeId: $beforeId) {
    id
    orderId
    revision
    status
    requesterKind
    reason
    message
    requiredCount
    acceptedCount
    allAccepted
    myDecision
  }
}
```

## myOrderCancellationHistory

`query` → `CancellationHistory!` · resolver: `apps.commerce.cancellation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyOrderCancellationHistory($id: ID!, $first: Int, $beforeId: ID) {
  myOrderCancellationHistory(id: $id, first: $first, beforeId: $beforeId) {
    items {
      id
      status
      reason
      source
      message
      revision
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## myOrderCancellations

`query` → `CancellationPage!` · resolver: `apps.commerce.cancellation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `status` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyOrderCancellations($status: String, $first: Int, $beforeId: ID) {
  myOrderCancellations(status: $status, first: $first, beforeId: $beforeId) {
    items {
      id
      orderId
      requesterKind
      storeId
      status
      revision
      reason
      message
      context
      nativeStatus
      nativeUpdatedAt
      observedAt
      attentionReasons
      source
      nativeWritePerformed
      executionState
      closedAt
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## myOrderCodCollection

`query` → `CodCashRecord` · resolver: `apps.commerce.cod_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MyOrderCodCollection($orderId: ID!) {
  myOrderCodCollection(orderId: $orderId) {
    id
    orderId
    status
    revision
    amount {
      amount
      currency
    }
    collectedAt
    message
    voidedAt
    createdAt
    updatedAt
    source
    isDemo
    nativePaymentUpdated
  }
}
```

## myOrderCodCollectionHistory

`query` → `CodCashHistory!` · resolver: `apps.commerce.cod_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyOrderCodCollectionHistory($orderId: ID!, $first: Int, $beforeId: ID) {
  myOrderCodCollectionHistory(
    orderId: $orderId
    first: $first
    beforeId: $beforeId
  ) {
    items {
      id
      status
      revision
      amount {
        amount
        currency
      }
      collectedAt
      message
      createdAt
      source
    }
    hasNextPage
    endId
  }
}
```

## myOrderCodNativePosting

`query` → `CodPosting` · resolver: `apps.commerce.cod_posting_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MyOrderCodNativePosting($orderId: ID!) {
  myOrderCodNativePosting(orderId: $orderId) {
    id
    orderId
    state
    revision
    source
    confirmationSource
    confirmedAt
    lastObservedAt
    createdAt
    updatedAt
  }
}
```

## myOrderComplaints

`query` → `[Complaint!]!` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyOrderComplaints($orderId: ID!, $beforeId: ID) {
  myOrderComplaints(orderId: $orderId, beforeId: $beforeId) {
    id
    orderId
    entitlementId
    status
    revision
    category
    details
    resolution
    createdAt
    closedAt
  }
}
```

## myOrderDelivery

`query` → `BuyerOrderDelivery` · resolver: `apps.commerce.delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyOrderDelivery($id: ID!) {
  myOrderDelivery(id: $id) {
    id
    revision
    orderStatus
    orderUpdatedAt
    shippingMethod
    source
    observedAt
    canConfirmReceipt
    confirmationIssues
    shipments {
      reference
      status
      trackingNumber
      createdAt
      lines {
        productName
        variantName
        sku
        quantity
        shippingRequired
      }
    }
  }
}
```

## myOrderParticipants

`query` → `[OrderParticipant!]!` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MyOrderParticipants($orderId: ID!) {
  myOrderParticipants(orderId: $orderId) {
    id
    orderId
    storeId
    storeName
  }
}
```

## myOrderPaymentOverview

`query` → `OwnerPaymentOverview!` · resolver: `apps.commerce.payment_overview_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MyOrderPaymentOverview($orderId: ID!) {
  myOrderPaymentOverview(orderId: $orderId) {
    walletAllocations {
      platformFeeCollected
      platformFee {
        amount
        currency
      }
      sellerAmount {
        amount
        currency
      }
      id
      orderId
      storeName
      amount {
        amount
        currency
      }
      status
      revision
      releaseDays
      releaseAt
      hasOpenCase
      releaseReviewRequired
      terms
      source
      testCredit
      nativePaymentCreated
      createdAt
      updatedAt
      completedAt
      events {
        revision
        status
        kind
        displayName
        createdAt
      }
    }
    walletCredit {
      platformFeeCollected
      platformFee {
        amount
        currency
      }
      sellerAmount {
        amount
        currency
      }
      id
      orderId
      storeName
      amount {
        amount
        currency
      }
      status
      revision
      releaseDays
      releaseAt
      hasOpenCase
      releaseReviewRequired
      terms
      source
      testCredit
      nativePaymentCreated
      createdAt
      updatedAt
      completedAt
      events {
        revision
        status
        kind
        displayName
        createdAt
      }
    }
    orderId
    placementState
    originalTotal {
      amount
      currency
    }
    source
    asOf
    native {
      source
      isDemo
      availability
      isPaid
      chargeStatus
      orderStatus
      total {
        amount
        currency
      }
      totalCharged {
        amount
        currency
      }
      observedAt
      nativeUpdatedAt
    }
    codCash {
      source
      isDemo
      availability
      id
      status
      revision
      amount {
        amount
        currency
      }
      collectedAt
      updatedAt
      voidedAt
      postingState
      postingConfirmedAt
      postingMatchesObservation
    }
    vnpaySandbox {
      source
      isDemo
      availability
      attemptCount
      pendingCount
      expiredPendingCount
      succeededCount
      failedCount
      reviewRequiredCount
      latestId
      latestStatus
      latestExpired
      latestAmount {
        amount
        currency
      }
      observedAt
    }
    requiresReview
    reviewReasons
    attentionReasons
    refreshRecommended
  }
}
```

## myOrderPlacement

`query` → `BuyerOrderPlacement!` · resolver: `apps.commerce.order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |

```graphql
query MyOrderPlacement($clientReference: UUID!) {
  myOrderPlacement(clientReference: $clientReference) {
    clientReference
    id
    status
    paymentMethod
    failureCode
    order {
      paymentMethod
      id
      number
      status
      created
      updatedAt
      observedAt
      isPaid
      chargeStatus
      totalCharged {
        amount
        currency
      }
      email
      shippingRequired
      shippingMethod
      shippingAddress {
        firstName
        lastName
        companyName
        streetAddress1
        streetAddress2
        city
        cityArea
        postalCode
        country
        countryArea
        phone
      }
      billingAddress {
        firstName
        lastName
        companyName
        streetAddress1
        streetAddress2
        city
        cityArea
        postalCode
        country
        countryArea
        phone
      }
      subtotal {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      shippingPrice {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      total {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      lines {
        productName
        variantName
        sku
        quantity
        unitPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
        totalPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
      }
      attentionReasons
    }
    termsSnapshot
    createdAt
    updatedAt
  }
}
```

## myOrderReceipt

`query` → `BuyerOrderReceipt` · resolver: `apps.commerce.delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyOrderReceipt($id: ID!) {
  myOrderReceipt(id: $id) {
    source
    id
    clientReference
    deliveryRevision
    confirmedAt
    orderStatusAtConfirmation
    orderUpdatedAt
  }
}
```

## myOrderSellerDelivery

`query` → `GenericScalar!` · resolver: `apps.commerce.seller_delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MyOrderSellerDelivery($orderId: ID!) {
  myOrderSellerDelivery(orderId: $orderId)
}
```

## myOrderSellerProgress

`query` → `[BuyerSellerProgress!]!` · resolver: `apps.commerce.seller_order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MyOrderSellerProgress($orderId: ID!) {
  myOrderSellerProgress(orderId: $orderId) {
    carrierFeeExternal
    trackingUrl
    carrier
    trackingNumber
    displayStatus
    shippingFee
    shippingCurrency
    storeId
    storeName
    status
    isDemo
    source
    shipmentId
    events {
      status
      message
      createdAt
    }
  }
}
```

## myOrderShopPurchases

`query` → `[OrderShopPurchase!]!` · resolver: `apps.commerce.multi_shop_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MyOrderShopPurchases($orderId: ID!) {
  myOrderShopPurchases(orderId: $orderId) {
    orderId
    allocationId
    entitlementId
    storeId
    storeName
    currency
    amount {
      amount
      currency
    }
    allocationSource
    paymentMethod
    placementState
    preparationStatus
    deliveryStatus
    shipmentRevision
    receipt {
      orderId
      entitlementId
      storeId
      confirmed
      confirmedAt
      shipmentRevision
      reviewWindowDays
      source
    }
    walletPayment {
      platformFeeCollected
      platformFee {
        amount
        currency
      }
      sellerAmount {
        amount
        currency
      }
      id
      orderId
      storeName
      amount {
        amount
        currency
      }
      status
      revision
      releaseDays
      releaseAt
      hasOpenCase
      releaseReviewRequired
      terms
      source
      testCredit
      nativePaymentCreated
      createdAt
      updatedAt
      completedAt
      events {
        revision
        status
        kind
        displayName
        createdAt
      }
    }
    heldFunds {
      id
      allocationId
      storeId
      orderId
      status
      revision
      amount
      currency
      buyerCompleted
      sellersCompleted
      sellersRequired
      source
      bankTransferPerformed
      pspHoldVerified
      instructions
    }
  }
}
```

## myOrderShopReceipt

`query` → `ShopReceipt!` · resolver: `apps.commerce.multi_shop_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `entitlementId` | `ID!` | req | `—` |  |

```graphql
query MyOrderShopReceipt($entitlementId: ID!) {
  myOrderShopReceipt(entitlementId: $entitlementId) {
    orderId
    entitlementId
    storeId
    confirmed
    confirmedAt
    shipmentRevision
    reviewWindowDays
    source
  }
}
```

## myOrders

`query` → `BuyerOrderPage!` · resolver: `apps.commerce.order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `after` | `String` | opt | `—` |  |
| `filter` | `BuyerOrderHistoryFilter` | opt | `—` |  |
| `order` | `BuyerOrderHistoryOrder` | opt | `—` |  |

```graphql
query MyOrders($first: Int, $beforeId: ID, $after: String, $filter: BuyerOrderHistoryFilter, $order: BuyerOrderHistoryOrder) {
  myOrders(
    first: $first
    beforeId: $beforeId
    after: $after
    filter: $filter
    order: $order
  ) {
    items {
      paymentMethod
      id
      number
      status
      isPaid
      total {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      attentionReasons
      observedAt
      createdAt
    }
    hasNextPage
    endId
    endCursor
    totalCount
  }
}
```

## myPendingMessageUploads

`query` → `DirectUploadPage!` · resolver: `apps.conversations.direct_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `UUID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `UUID` | opt | `—` |  |

```graphql
query MyPendingMessageUploads($id: UUID!, $first: Int, $beforeId: UUID) {
  myPendingMessageUploads(id: $id, first: $first, beforeId: $beforeId) {
    items {
      id
      state
      contentType
      size
      width
      height
      duration
      expiresAt
      url
      createdAt
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## myPendingOrderPlacement

`query` → `BuyerOrderPlacement` · resolver: `apps.commerce.order_schema`.



No arguments.

```graphql
query MyPendingOrderPlacement {
  myPendingOrderPlacement {
    clientReference
    id
    status
    paymentMethod
    failureCode
    order {
      paymentMethod
      id
      number
      status
      created
      updatedAt
      observedAt
      isPaid
      chargeStatus
      totalCharged {
        amount
        currency
      }
      email
      shippingRequired
      shippingMethod
      shippingAddress {
        firstName
        lastName
        companyName
        streetAddress1
        streetAddress2
        city
        cityArea
        postalCode
        country
        countryArea
        phone
      }
      billingAddress {
        firstName
        lastName
        companyName
        streetAddress1
        streetAddress2
        city
        cityArea
        postalCode
        country
        countryArea
        phone
      }
      subtotal {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      shippingPrice {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      total {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      lines {
        productName
        variantName
        sku
        quantity
        unitPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
        totalPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
      }
      attentionReasons
    }
    termsSnapshot
    createdAt
    updatedAt
  }
}
```

## myProductCommentBlocks

`query` → `CommentBlockPage!` · resolver: `apps.conversations.blocking_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `ID` | opt | `—` |  |
| `includeWithdrawn` | `Boolean` | def | `false` |  |

```graphql
query MyProductCommentBlocks($beforeId: ID, $includeWithdrawn: Boolean) {
  myProductCommentBlocks(beforeId: $beforeId, includeWithdrawn: $includeWithdrawn) {
    items {
      id
      sourceCommentId
      status
      revision
      authorLabel
      createdAt
      withdrawnAt
      expiresAt
      scope
      isAccountSuspension
    }
    hasNextPage
    endId
  }
}
```

## myProductComments

`query` → `ProductCommentPage!` · resolver: `apps.conversations.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyProductComments($first: Int, $beforeId: ID) {
  myProductComments(first: $first, beforeId: $beforeId) {
    comments {
      id
      productId
      parentId
      body
      authorLabel
      sellerReply
      status
      revision
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## myProductReview

`query` → `MyPurchaseProductReview!` · resolver: `apps.catalog.product_review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyProductReview($id: ID!) {
  myProductReview(id: $id) {
    id
    productId
    displayName
    stars
    body
    verifiedPurchase
    source
    status
    revision
    createdAt
    updatedAt
    reply {
      id
      displayName
      body
      status
      createdAt
    }
    orderId
  }
}
```

## myProductReviewEligibility

`query` → `ProductReviewEligibility!` · resolver: `apps.catalog.product_review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MyProductReviewEligibility($orderId: ID!) {
  myProductReviewEligibility(orderId: $orderId) {
    items {
      productId
      productName
      reviewed
      deadline
      expired
    }
    deadline
    expired
    receiptRequired
  }
}
```

## myProductReviews

`query` → `MyProductReviewPage!` · resolver: `apps.catalog.product_review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `product` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query MyProductReviews($first: Int, $beforeId: ID, $product: ID, $status: String) {
  myProductReviews(
    first: $first
    beforeId: $beforeId
    product: $product
    status: $status
  ) {
    items {
      id
      productId
      displayName
      stars
      body
      verifiedPurchase
      source
      status
      revision
      createdAt
      updatedAt
      reply {
        id
        displayName
        body
        status
        createdAt
      }
      orderId
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## myReviewableStores

`query` → `[ReviewableStore!]!` · resolver: `apps.catalog.review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MyReviewableStores($orderId: ID!) {
  myReviewableStores(orderId: $orderId) {
    storeId
    storeName
    alreadyReviewed
  }
}
```

## mySandboxPayments

`query` → `[SandboxPaymentType!]!` · resolver: `apps.commerce.sandbox_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MySandboxPayments($orderId: ID!) {
  mySandboxPayments(orderId: $orderId) {
    id
    orderId
    reference
    provider
    isDemo
    status
    amount {
      amount
      currency
    }
    createdAt
    expiresAt
    expired
    callbackAt
    paidAt
    responseCode
    transactionStatus
    bankCode
    paymentUrl
  }
}
```

## mySellerApplication

`query` → `SellerApplicationType` · resolver: `apps.stores.schema`.



No arguments.

```graphql
query MySellerApplication {
  mySellerApplication {
    id
    storeName
    legalName
    businessRegistration
    country
    description
    evidenceReference
    status
    decisionReason
    revision
    submissionVersion
    reviewedAt
    submittedAt
    updatedAt
  }
}
```

## mySellerApplicationHistory

`query` → `SellerApplicationHistory!` · resolver: `apps.stores.onboarding_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MySellerApplicationHistory($first: Int, $beforeId: ID) {
  mySellerApplicationHistory(first: $first, beforeId: $beforeId) {
    application {
      id
      status
      revision
      submissionVersion
      updatedAt
    }
    events {
      id
      action
      previousStatus
      status
      message
      revision
      submissionVersion
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## mySellerCancellationOrders

`query` → `SellerCancellationOrders!` · resolver: `apps.commerce.cancellation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MySellerCancellationOrders($first: Int, $beforeId: ID) {
  mySellerCancellationOrders(first: $first, beforeId: $beforeId) {
    items {
      id
      orderId
      storeId
      number
      nativeStatus
      orderUpdatedAt
      observedAt
      canRequest
      source
    }
    hasNextPage
    endId
  }
}
```

## mySellerCarrierChange

`query` → `CarrierChange!` · resolver: `apps.commerce.carrier_change_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MySellerCarrierChange($id: ID!) {
  mySellerCarrierChange(id: $id) {
    id
    orderId
    entitlementId
    storeId
    storeName
    status
    revision
    baseDeliveryRevision
    appliedDeliveryRevision
    reason
    previous {
      optionName
      carrierCode
      carrierName
      feePayer
      feeNotice
      instructions
    }
    proposed {
      optionName
      carrierCode
      carrierName
      feePayer
      feeNotice
      instructions
    }
    requestedBy
    createdAt
    decidedAt
    events {
      status
      displayName
      createdAt
    }
  }
}
```

## mySellerCarrierChanges

`query` → `CarrierChangePage!` · resolver: `apps.commerce.carrier_change_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `orderId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query MySellerCarrierChanges($first: Int, $beforeId: ID, $orderId: ID, $status: String) {
  mySellerCarrierChanges(
    first: $first
    beforeId: $beforeId
    orderId: $orderId
    status: $status
  ) {
    items {
      id
      orderId
      entitlementId
      storeId
      storeName
      status
      revision
      baseDeliveryRevision
      appliedDeliveryRevision
      reason
      previous {
        optionName
        carrierCode
        carrierName
        feePayer
        feeNotice
        instructions
      }
      proposed {
        optionName
        carrierCode
        carrierName
        feePayer
        feeNotice
        instructions
      }
      requestedBy
      createdAt
      decidedAt
      events {
        status
        displayName
        createdAt
      }
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## mySellerFuzcakeDeliveries

`query` → `SellerFuzcakeDeliveryPage!` · resolver: `apps.commerce.fuzcake_delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `orderId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |
| `search` | `String` | opt | `—` |  |

```graphql
query MySellerFuzcakeDeliveries($first: Int, $beforeId: ID, $orderId: ID, $status: String, $search: String) {
  mySellerFuzcakeDeliveries(
    first: $first
    beforeId: $beforeId
    orderId: $orderId
    status: $status
    search: $search
  ) {
    items {
      id
      orderId
      entitlementId
      storeName
      trackingNumber
      status
      revision
      deliveryRevision
      fee {
        amount
        currency
      }
      feeFinalized
      feePayer
      feeNotice
      source
      isFuzcake
      carrierVerified
      nativeFulfillmentCreated
      shipmentId
      createdAt
      updatedAt
      events {
        status
        kind
        revision
        displayName
        fee {
          amount
          currency
        }
        feeFinalized
        location
        message
        occurredAt
        recordedAt
      }
      pickupAddress
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## mySellerFuzcakeDelivery

`query` → `SellerFuzcakeDelivery!` · resolver: `apps.commerce.fuzcake_delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MySellerFuzcakeDelivery($id: ID!) {
  mySellerFuzcakeDelivery(id: $id) {
    id
    orderId
    entitlementId
    storeName
    trackingNumber
    status
    revision
    deliveryRevision
    fee {
      amount
      currency
    }
    feeFinalized
    feePayer
    feeNotice
    source
    isFuzcake
    carrierVerified
    nativeFulfillmentCreated
    shipmentId
    createdAt
    updatedAt
    events {
      status
      kind
      revision
      displayName
      fee {
        amount
        currency
      }
      feeFinalized
      location
      message
      occurredAt
      recordedAt
    }
    pickupAddress
  }
}
```

## mySellerOrder

`query` → `SellerOrder!` · resolver: `apps.commerce.seller_order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MySellerOrder($id: ID!) {
  mySellerOrder(id: $id) {
    deliveryRevision
    selectedCarrierCode
    selectedCarrierName
    deliveryOptionName
    deliveryInstructions
    deliveryFeeNotice
    deliveryFeePayer
    handoverReference
    createdAt
    itemCount
    carrierFeeExternal
    carrier
    trackingNumber
    displayStatus
    shippingFee
    shippingCurrency
    id
    orderId
    storeId
    number
    status
    revision
    snapshotRevision
    hasSnapshot
    lines {
      productName
      variantName
      sku
      quantity
      unitPrice {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
      totalPrice {
        net {
          amount
          currency
        }
        gross {
          amount
          currency
        }
      }
    }
    nativeStatus
    observedAt
    source
    lineSource
    isDemo
    nativeWritePerformed
    holdReasons
    canAdvance
    shipmentId
  }
}
```

## mySellerOrderHistory

`query` → `[SellerWorkEvent!]!` · resolver: `apps.commerce.seller_order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MySellerOrderHistory($id: ID!) {
  mySellerOrderHistory(id: $id) {
    id
    status
    revision
    snapshotRevision
    snapshot
    message
    internalNote
    createdAt
  }
}
```

## mySellerOrderSummary

`query` → `SellerOrderSummary!` · resolver: `apps.commerce.seller_order_schema`.



No arguments.

```graphql
query MySellerOrderSummary {
  mySellerOrderSummary {
    total
    new
    preparing
    ready
    handedOver
    reviewRequired
  }
}
```

## mySellerOrders

`query` → `SellerOrdersPage!` · resolver: `apps.commerce.seller_order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |
| `search` | `String` | opt | `—` |  |

```graphql
query MySellerOrders($first: Int, $beforeId: ID, $status: String, $search: String) {
  mySellerOrders(
    first: $first
    beforeId: $beforeId
    status: $status
    search: $search
  ) {
    items {
      deliveryRevision
      selectedCarrierCode
      selectedCarrierName
      deliveryOptionName
      deliveryInstructions
      deliveryFeeNotice
      deliveryFeePayer
      handoverReference
      createdAt
      itemCount
      carrierFeeExternal
      carrier
      trackingNumber
      displayStatus
      shippingFee
      shippingCurrency
      id
      orderId
      storeId
      number
      status
      revision
      snapshotRevision
      hasSnapshot
      lines {
        productName
        variantName
        sku
        quantity
        unitPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
        totalPrice {
          net {
            amount
            currency
          }
          gross {
            amount
            currency
          }
        }
      }
      nativeStatus
      observedAt
      source
      lineSource
      isDemo
      nativeWritePerformed
      holdReasons
      canAdvance
      shipmentId
    }
    hasNextPage
    endId
  }
}
```

## mySellerReviews

`query` → `SellerReviewPage!` · resolver: `apps.catalog.review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MySellerReviews($first: Int, $beforeId: ID) {
  mySellerReviews(first: $first, beforeId: $beforeId) {
    items {
      id
      storeId
      orderId
      buyerLabel
      verifiedPurchase
      source
      stars
      body
      status
      revision
      reply {
        id
        body
        status
        createdAt
      }
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## mySellerWalletPayments

`query` → `WalletPaymentPage!` · resolver: `apps.commerce.wallet_payment_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |
| `releaseReviewRequired` | `Boolean` | opt | `—` |  |

```graphql
query MySellerWalletPayments($first: Int, $beforeId: ID, $status: String, $releaseReviewRequired: Boolean) {
  mySellerWalletPayments(
    first: $first
    beforeId: $beforeId
    status: $status
    releaseReviewRequired: $releaseReviewRequired
  ) {
    items {
      platformFeeCollected
      platformFee {
        amount
        currency
      }
      sellerAmount {
        amount
        currency
      }
      id
      orderId
      storeName
      amount {
        amount
        currency
      }
      status
      revision
      releaseDays
      releaseAt
      hasOpenCase
      releaseReviewRequired
      terms
      source
      testCredit
      nativePaymentCreated
      createdAt
      updatedAt
      completedAt
      events {
        revision
        status
        kind
        displayName
        createdAt
      }
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## myShipmentRecords

`query` → `[ShipmentRecord!]!` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MyShipmentRecords($orderId: ID!) {
  myShipmentRecords(orderId: $orderId) {
    carrierVerified
    nativeFulfillmentCreated
    storeId
    id
    orderId
    source
    isDemo
    carrier
    trackingNumber
    status
    revision
    createdAt
    updatedAt
    events {
      evidenceReference
      id
      revision
      status
      location
      message
      occurredAt
      recordedAt
      actorId
    }
    handoverReference
  }
}
```

## mySimulatedBidWithdrawalRequests

`query` → `[BidWithdrawal!]!` · resolver: `apps.auctions.withdrawal_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `sessionId` | `UUID!` | req | `—` |  |

```graphql
query MySimulatedBidWithdrawalRequests($sessionId: UUID!) {
  mySimulatedBidWithdrawalRequests(sessionId: $sessionId) {
    id
    sessionId
    bidId
    status
    revision
    reason
    details
    evidenceReference
    context
    decisionMessage
    createdAt
    closedAt
    source
    isDemo
    realBidWithdrawn
    realGuaranteeReleased
    demoBidWithdrawn
    events {
      status
      revision
      sessionRevision
      demoLeaderAlias
      demoAmount
      createdAt
      actorId
    }
  }
}
```

## myStorageHolding

`query` → `StorageHolding!` · resolver: `apps.warehouse.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyStorageHolding($id: ID!) {
  myStorageHolding(id: $id) {
    id
    submissionId
    resultId
    status
    revision
    currency
    agreedFeeTotal
    totalDays
    storedAt
    endsAt
    lastObservedAt
    overdue
    closedAt
    privateExpiresAt
    createdAt
    source
    isDemo
    paymentCollected
    automaticOverdueFee
    contract {
      feeBasis
      termsVersion
      terms
      currency
      dailyFee
      initialDays
      freeDays
      initialFee
      maxExtensionDays
      maxTotalDays
      maxExtensions
      maxEvents
    }
    cards {
      reference
      name
      outcome
      grade
      certificateNumber
      certificateVerified
    }
    extensions {
      id
      days
      fee
      status
      revision
      originalEndsAt
      proposedEndsAt
      message
      createdAt
      closedAt
    }
    events {
      action
      status
      revision
      extensionId
      endsAt
      agreedFeeTotal
      occurredAt
      createdAt
      message
    }
  }
}
```

## myStorageHoldings

`query` → `StoragePage!` · resolver: `apps.warehouse.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query MyStorageHoldings($beforeId: ID, $status: String) {
  myStorageHoldings(beforeId: $beforeId, status: $status) {
    items {
      id
      submissionId
      resultId
      status
      revision
      currency
      agreedFeeTotal
      totalDays
      storedAt
      endsAt
      lastObservedAt
      overdue
      closedAt
      privateExpiresAt
      createdAt
      source
      isDemo
      paymentCollected
      automaticOverdueFee
      contract {
        feeBasis
        termsVersion
        terms
        currency
        dailyFee
        initialDays
        freeDays
        initialFee
        maxExtensionDays
        maxTotalDays
        maxExtensions
        maxEvents
      }
      cards {
        reference
        name
        outcome
        grade
        certificateNumber
        certificateVerified
      }
      extensions {
        id
        days
        fee
        status
        revision
        originalEndsAt
        proposedEndsAt
        message
        createdAt
        closedAt
      }
      events {
        action
        status
        revision
        extensionId
        endsAt
        agreedFeeTotal
        occurredAt
        createdAt
        message
      }
    }
    hasNextPage
    endId
  }
}
```

## myStorageOffer

`query` → `StorageOffer!` · resolver: `apps.warehouse.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `submissionId` | `ID!` | req | `—` |  |

```graphql
query MyStorageOffer($submissionId: ID!) {
  myStorageOffer(submissionId: $submissionId) {
    submissionId
    resultId
    submissionRevision
    contract {
      feeBasis
      termsVersion
      terms
      currency
      dailyFee
      initialDays
      freeDays
      initialFee
      maxExtensionDays
      maxTotalDays
      maxExtensions
      maxEvents
    }
    termsDigest
    source
    isDemo
    paymentCollected
  }
}
```

## myStore

`query` → `StoreType` · resolver: `apps.stores.browsing`.



No arguments.

```graphql
query MyStore {
  myStore {
    id
    name
    slug
    description
    shippingPolicy
    returnPolicy
    country
    isActive
    isSuspended
    statusRevision
    logoRevision
    logoAlt
    createdAt
    updatedAt
    logoUrl
    sellerDisplayName
  }
}
```

## myStoreDeliveryOptions

`query` → `GenericScalar!` · resolver: `apps.commerce.seller_delivery_schema`.



No arguments.

```graphql
query MyStoreDeliveryOptions {
  myStoreDeliveryOptions
}
```

## myStoreProductReviews

`query` → `PrivateProductReviewPage!` · resolver: `apps.catalog.product_review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `product` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |

```graphql
query MyStoreProductReviews($first: Int, $beforeId: ID, $product: ID, $status: String) {
  myStoreProductReviews(
    first: $first
    beforeId: $beforeId
    product: $product
    status: $status
  ) {
    items {
      id
      productId
      displayName
      stars
      body
      verifiedPurchase
      source
      status
      revision
      createdAt
      updatedAt
      reply {
        id
        displayName
        body
        status
        createdAt
      }
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## myStoreReviews

`query` → `SellerReviewPage!` · resolver: `apps.catalog.review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyStoreReviews($first: Int, $beforeId: ID) {
  myStoreReviews(first: $first, beforeId: $beforeId) {
    items {
      id
      storeId
      orderId
      buyerLabel
      verifiedPurchase
      source
      stars
      body
      status
      revision
      reply {
        id
        body
        status
        createdAt
      }
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## myStoreSalesOverview

`query` → `OrderOverview!` · resolver: `apps.reporting.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `dateFrom` | `Date!` | req | `—` |  |
| `dateTo` | `Date!` | req | `—` |  |

```graphql
query MyStoreSalesOverview($dateFrom: Date!, $dateTo: Date!) {
  myStoreSalesOverview(dateFrom: $dateFrom, dateTo: $dateTo) {
    scope
    storeId
    dateFrom
    dateTo
    timeZone
    timeBasis
    source
    grossValueBasis
    generatedAt
    observedFrom
    observedTo
    orderCount
    intentCount
    unresolvedIntentCount
    rejectedIntentCount
    demoHandoverCount
    sandboxSucceededAttemptCount
    ordersOnCancellationHold
    coverageComplete
    warnings
    currencyGroups {
      currency
      orderCount
      fullyPaidOrderCount
      partiallyChargedOrderCount
      returnedOrderCount
      paymentReviewOrderCount
      missingLineSnapshotCount
      missingPaidLineSnapshotCount
      staleOrderCount
      observedGrossValue
      fullyPaidOrderGrossValue
      observedNativeChargedAmount
      lineQuantity
      statusCounts {
        status
        count
      }
    }
    daily {
      date
      currencyGroups {
        currency
        orderCount
        fullyPaidOrderCount
        partiallyChargedOrderCount
        returnedOrderCount
        paymentReviewOrderCount
        missingLineSnapshotCount
        missingPaidLineSnapshotCount
        staleOrderCount
        observedGrossValue
        fullyPaidOrderGrossValue
        observedNativeChargedAmount
        lineQuantity
        statusCounts {
          status
          count
        }
      }
    }
    settlementVerified
  }
}
```

## myStoreStatusHistory

`query` → `StoreStatusHistory!` · resolver: `apps.stores.status_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyStoreStatusHistory($first: Int, $beforeId: ID) {
  myStoreStatusHistory(first: $first, beforeId: $beforeId) {
    status {
      id
      active
      suspended
      revision
      locallyAvailable
    }
    events {
      id
      source
      reason
      previousActive
      previousSuspended
      active
      suspended
      revision
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## myViolationReport

`query` → `ViolationReportType!` · resolver: `apps.moderation.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyViolationReport($id: ID!) {
  myViolationReport(id: $id) {
    id
    sourceContext
    privateExpiresAt
    targetKind
    targetReference
    reason
    details
    status
    revision
    decisionReason
    createdAt
    updatedAt
  }
}
```

## myViolationReports

`query` → `MyViolationReportPage!` · resolver: `apps.moderation.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query MyViolationReports($first: Int, $beforeId: ID) {
  myViolationReports(first: $first, beforeId: $beforeId) {
    reports {
      id
      sourceContext
      privateExpiresAt
      targetKind
      targetReference
      reason
      details
      status
      revision
      decisionReason
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## myWalletOrderPayment

`query` → `WalletOrderPaymentView` · resolver: `apps.commerce.wallet_payment_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
query MyWalletOrderPayment($orderId: ID!) {
  myWalletOrderPayment(orderId: $orderId) {
    platformFeeCollected
    platformFee {
      amount
      currency
    }
    sellerAmount {
      amount
      currency
    }
    id
    orderId
    storeName
    amount {
      amount
      currency
    }
    status
    revision
    releaseDays
    releaseAt
    hasOpenCase
    releaseReviewRequired
    terms
    source
    testCredit
    nativePaymentCreated
    createdAt
    updatedAt
    completedAt
    events {
      revision
      status
      kind
      displayName
      createdAt
    }
  }
}
```

## myWalletPayment

`query` → `WalletOrderPaymentView!` · resolver: `apps.commerce.wallet_payment_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query MyWalletPayment($id: ID!) {
  myWalletPayment(id: $id) {
    platformFeeCollected
    platformFee {
      amount
      currency
    }
    sellerAmount {
      amount
      currency
    }
    id
    orderId
    storeName
    amount {
      amount
      currency
    }
    status
    revision
    releaseDays
    releaseAt
    hasOpenCase
    releaseReviewRequired
    terms
    source
    testCredit
    nativePaymentCreated
    createdAt
    updatedAt
    completedAt
    events {
      revision
      status
      kind
      displayName
      createdAt
    }
  }
}
```

## myWalletPayments

`query` → `WalletPaymentPage!` · resolver: `apps.commerce.wallet_payment_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `status` | `String` | opt | `—` |  |
| `releaseReviewRequired` | `Boolean` | opt | `—` |  |

```graphql
query MyWalletPayments($first: Int, $beforeId: ID, $status: String, $releaseReviewRequired: Boolean) {
  myWalletPayments(
    first: $first
    beforeId: $beforeId
    status: $status
    releaseReviewRequired: $releaseReviewRequired
  ) {
    items {
      platformFeeCollected
      platformFee {
        amount
        currency
      }
      sellerAmount {
        amount
        currency
      }
      id
      orderId
      storeName
      amount {
        amount
        currency
      }
      status
      revision
      releaseDays
      releaseAt
      hasOpenCase
      releaseReviewRequired
      terms
      source
      testCredit
      nativePaymentCreated
      createdAt
      updatedAt
      completedAt
      events {
        revision
        status
        kind
        displayName
        createdAt
      }
    }
    totalCount
    hasNextPage
    endId
  }
}
```

## notificationCategories

`query` → `[NotificationCategory!]!` · resolver: `apps.notifications.schema`.



No arguments.

```graphql
query NotificationCategories {
  notificationCategories {
    id
    label
    description
    totalCount
    unreadCount
    enabled
  }
}
```

## officialDeliveryCarriers

`query` → `GenericScalar!` · resolver: `apps.commerce.seller_delivery_schema`.



No arguments.

```graphql
query OfficialDeliveryCarriers {
  officialDeliveryCarriers
}
```

## orderComplaintMessages

`query` → `[GovernanceEvent!]!` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query OrderComplaintMessages($id: ID!, $beforeId: ID) {
  orderComplaintMessages(id: $id, beforeId: $beforeId) {
    id
    kind
    actorKind
    message
    createdAt
    evidenceReference
  }
}
```

## orderGovernancePolicy

`query` → `GovernancePolicy!` · resolver: `apps.commerce.governance_schema`.



No arguments.

```graphql
query OrderGovernancePolicy {
  orderGovernancePolicy {
    enabled
    heldTransferEnabled
    pageSize
    messageMaxLength
    maxCasesPerOrder
    maxEventsPerOrder
    transferInstructions
  }
}
```

## product

`query` → `Product` · resolver: `apps.catalog.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query Product($id: ID!) {
  product(id: $id) {
    id
    name
    slug
    description
    category {
      id
      name
      slug
    }
    media {
      id
      url
      alt
      contentType
    }
    thumbnailUrl
    thumbnailAlt
    priceFrom {
      amount
      currency
    }
    priceTo {
      amount
      currency
    }
    variants {
      id
      name
      sku
    }
    availability
    store {
      id
      name
      slug
      description
      seller {
        displayName
        username
      }
    }
  }
}
```

## productCommentHistory

`query` → `ModerationHistoryPage!` · resolver: `apps.conversations.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `commentId` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query ProductCommentHistory($commentId: ID!, $first: Int, $beforeId: ID) {
  productCommentHistory(commentId: $commentId, first: $first, beforeId: $beforeId) {
    events {
      id
      actorId
      previousStatus
      status
      revision
      reason
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## productComments

`query` → `ProductCommentPage!` · resolver: `apps.conversations.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `productId` | `ID!` | req | `—` |  |
| `parentId` | `ID` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `afterId` | `ID` | opt | `—` |  |

```graphql
query ProductComments($productId: ID!, $parentId: ID, $first: Int, $afterId: ID) {
  productComments(
    productId: $productId
    parentId: $parentId
    first: $first
    afterId: $afterId
  ) {
    comments {
      id
      productId
      parentId
      body
      authorLabel
      sellerReply
      status
      revision
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## productReviewSummary

`query` → `ProductReviewSummary!` · resolver: `apps.catalog.product_review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `product` | `ID!` | req | `—` |  |

```graphql
query ProductReviewSummary($product: ID!) {
  productReviewSummary(product: $product) {
    productId
    reviewCount
    averageStars
    distribution {
      stars
      count
    }
    source
  }
}
```

## productReviews

`query` → `ProductReviewPage!` · resolver: `apps.catalog.product_review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `product` | `ID!` | req | `—` |  |
| `page` | `Int` | def | `1` |  |
| `stars` | `Int` | opt | `—` |  |
| `search` | `String` | def | `""` |  |
| `sort` | `String` | def | `"NEWEST"` |  |

```graphql
query ProductReviews($product: ID!, $page: Int, $stars: Int, $search: String, $sort: String) {
  productReviews(
    product: $product
    page: $page
    stars: $stars
    search: $search
    sort: $sort
  ) {
    items {
      id
      productId
      displayName
      stars
      body
      verifiedPurchase
      source
      status
      revision
      createdAt
      updatedAt
      reply {
        id
        displayName
        body
        status
        createdAt
      }
    }
    totalCount
    page
    pageSize
    hasNextPage
  }
}
```

## products

`query` → `ProductPage!` · resolver: `apps.catalog.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |
| `after` | `String` | opt | `—` |  |
| `search` | `String` | opt | `—` |  |
| `categoryId` | `ID` | opt | `—` |  |
| `minimumPrice` | `Decimal` | opt | `—` |  |
| `maximumPrice` | `Decimal` | opt | `—` |  |
| `stock` | `ProductStockFilter` | opt | `—` |  |
| `order` | `ProductOrder` | def | `NAME_ASC` |  |
| `includeTotal` | `Boolean` | def | `false` |  |

```graphql
query Products($first: Int, $after: String, $search: String, $categoryId: ID, $minimumPrice: Decimal, $maximumPrice: Decimal, $stock: ProductStockFilter, $order: ProductOrder, $includeTotal: Boolean) {
  products(
    first: $first
    after: $after
    search: $search
    categoryId: $categoryId
    minimumPrice: $minimumPrice
    maximumPrice: $maximumPrice
    stock: $stock
    order: $order
    includeTotal: $includeTotal
  ) {
    edges {
      cursor
      node {
        id
        name
        slug
        description
        category {
          id
          name
          slug
        }
        media {
          id
          url
          alt
          contentType
        }
        thumbnailUrl
        thumbnailAlt
        priceFrom {
          amount
          currency
        }
        priceTo {
          amount
          currency
        }
        variants {
          id
          name
          sku
        }
        availability
        store {
          id
          name
          slug
          description
        }
      }
    }
    hasNextPage
    totalCount
    endCursor
  }
}
```

## publicConfig

`query` → `PublicConfig!` · resolver: `apps.core.schema`.



No arguments.

```graphql
query PublicConfig {
  publicConfig {
    directMessaging {
      enabled
      uploadsEnabled
      pageSize
      bodyMaxLength
      messagesPerHour
      uploadsPerHour
      maxAttachments
      maxLiveBytesMb
      stagingHours
      videoMaxSeconds
      imageMaxPixels
      cleanupBatchSize
      maxConversations
    }
    walletPayments {
      termsDigest
      enabled
      autoReleaseEnabled
      releaseDays
      maxAmountVnd
      pageSize
      batchSize
      termsVersion
      instructions
    }
    productReviews {
      enabled
      pageSize
      bodyMaxLength
      replyMaxLength
      maxEvents
    }
    fuzcakeDelivery {
      enabled
      pageSize
      maxRequests
      maxEvents
      baseFeeVnd
      additionalItemFeeVnd
      maxFeeVnd
    }
    carrierChanges {
      enabled
      pageSize
      maxRequests
      reasonMaxLength
    }
    accountLabel
    catalogBrowsing {
      defaultPageSize
      maxPageSize
      searchMaxLength
      priceDigits
      priceDecimals
    }
    sellerDelivery {
      enabled
    }
    notifications {
      enabled
    }
    marketplaceAuctions {
      enabled
    }
    gradingListings {
      enabled
      termsVersion
      pageSize
      maxRequestsPerCard
    }
    warehouse {
      enabled
      termsVersion
      maxExtensionDays
      pageSize
    }
    manualOperations {
      enabled
    }
    commentBlocking {
      enabled
      pageSize
      maxActive
      maxRetained
      blocksPerWindow
      windowSeconds
      withdrawnRetentionDays
      existingBlocksEnforced
    }
    gradingReturns {
      enabled
      pageSize
      maxRequestsPerSubmission
      maxEvents
      messageMaxLength
      closedRetentionDays
      isDemo
    }
    auctionSimulation {
      maxWithdrawalRequests
      maxWithdrawalsPerUser
      withdrawalTextMaxLength
      enabled
      isDemo
      realBiddingEnabled
      maxParticipants
      maxBidsPerSession
      maxBidsPerParticipant
    }
    auctionPreviews {
      enabled
      pageSize
      scanLimit
      maxFollows
      maxRetainedFollows
      unfollowedRetentionDays
      biddingEnabled
      isDemo
    }
    auctionPlans {
      enabled
      pageSize
      maxOpen
      maxRetained
      maxEvents
      textMaxLength
      maxScheduleDays
      maxDurationHours
      closedRetentionDays
      biddingEnabled
      isDemo
    }
    identityImages {
      uploadsEnabled
      maxImages
      submissionMaxBytes
      imageInputMaxBytes
      imageMaxPixels
      imageMaxSide
      imageMaxBytes
    }
    identityReview {
      enabled
      pageSize
      maxSubmissionsPerUser
      maxUpdates
      retentionDays
      messageMaxLength
    }
    phoneDemo {
      enabled
      isDemo
      realSmsEnabled
      digits
      codeSeconds
      proofSeconds
      cooldownSeconds
    }
    orderReporting {
      enabled
      maxDays
      maxOrders
      maxSnapshotAgeHours
      timeZone
    }
    sellerOrders {
      enabled
      pageSize
      maxLines
      messageMaxLength
    }
    orderCancellations {
      enabled
      pageSize
      messageMaxLength
      maxOpenRequests
      closedRetentionDays
    }
    sellerReviews {
      enabled
      bodyMaxLength
      pageSize
      maxUpdates
    }
    gradingResults {
      manualRecordingEnabled
      supportedSources
      enabled
      isDemo
      maxCards
      maxVersions
    }
    demoShipping {
      enabled
      maxShipments
      maxEvents
    }
    vnpaySandbox {
      enabled
      isDemo
      expiryMinutes
    }
    orders {
      deliveryEnabled
      receiptEnabled
      maxShipments
      trackingMaxLength
      codEnabled
      historyEnabled
      pageSize
      maxOrderLines
      termsVersion
      codInstructions
    }
    gradingCases {
      enabled
      detailsMaxLength
      messageMaxLength
      pageSize
      maxOpenCases
      casesPerWindow
      messagesPerWindow
      maxUpdates
      windowSeconds
      closedRetentionDays
      maxFollowupDays
    }
    gradingReturnBatches {
      enabled
      pageSize
      maxEvents
      closedRetentionDays
      messageMaxLength
    }
    gradingBatches {
      enabled
      minimumCards
      maxCards
      maxSubmissions
      pageSize
      textMaxLength
      lookbackDays
      maxProofs
      proofTotalMaxBytes
      imageInputMaxBytes
      imageMaxPixels
      imageMaxSide
      imageMaxBytes
    }
    gradingReceipts {
      enabled
      maxCards
      maxImages
      maxVersions
      textMaxLength
      receiptLookbackDays
      imageInputMaxBytes
      imageMaxPixels
      imageMaxSide
      imageMaxBytes
      submissionMaxBytes
    }
    gradingSubmissions {
      enabled
      termsVersion
      intakeInstructions
      responsibilityNotice
      maxCards
      maxOpenSubmissions
      submissionsPerWindow
      windowSeconds
      pageSize
      messageMaxLength
    }
    gradingGuide {
      enabled
      textMaxLength
      pageSize
      maxCompare
      maxCards
      maxValidityDays
      currencies
    }
    buyingRequests {
      moderationEnabled
      moderationRetentionDays
      enabled
      titleMaxLength
      bodyMaxLength
      maxOpenPosts
      postsPerWindow
      windowSeconds
      pageSize
    }
    checkoutPreparation {
      enabled
      emailMaxLength
      nameMaxLength
      maxDeliveryOptions
    }
    sellerOnboarding {
      retentionDays
      reviewsPerWindow
      windowSeconds
    }
    storeStatus {
      updatesEnabled
      retentionDays
      updatesPerWindow
      windowSeconds
    }
    storeLogos {
      uploadsEnabled
      inputMaxBytes
      maxPixels
      maxSide
      maxBytes
      altMaxLength
    }
    reporting {
      proposalReportsEnabled
      certificateReportsEnabled
      enabled
      detailsMaxLength
      reportsPerWindow
      windowSeconds
      retentionDays
    }
    version
    featuredProductsEnabled
    productComments {
      enabled
      moderationRequired
      bodyMaxLength
      postsPerWindow
      windowSeconds
    }
    productManagement {
      nameMaxLength
      descriptionMaxLength
      maxTags
      tagMaxLength
      maxImages
      imageMaxBytes
      defaultKind
      defaultCondition
      defaultLanguage
      kinds
      conditions
      languages
    }
    displayName {
      minLength
      maxLength
    }
    username {
      minLength
      maxLength
    }
    password {
      minLength
      maxLength
    }
    registration {
      emailRequired
      emailEnabled
      phoneEnabled
      phoneRequired
      emailVerificationRequired
      phoneVerificationRequired
    }
    cart {
      maxLines
      maxQuantityPerLine
    }
    usernameGuidance
    usernamePresets
  }
}
```

## sellerApplicationForReview

`query` → `SellerApplicationType!` · resolver: `apps.stores.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
query SellerApplicationForReview($id: ID!) {
  sellerApplicationForReview(id: $id) {
    id
    storeName
    legalName
    businessRegistration
    country
    description
    evidenceReference
    status
    decisionReason
    revision
    submissionVersion
    reviewedAt
    submittedAt
    updatedAt
  }
}
```

## sellerApplicationQueue

`query` → `SellerApplicationQueuePage!` · resolver: `apps.stores.onboarding_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `status` | `String` | def | `"PENDING"` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query SellerApplicationQueue($status: String, $first: Int, $beforeId: ID) {
  sellerApplicationQueue(status: $status, first: $first, beforeId: $beforeId) {
    items {
      id
      status
      revision
      submissionVersion
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## sellerApplications

`query` → `[SellerApplicationType!]!` · resolver: `apps.stores.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `first` | `Int` | opt | `—` |  |

```graphql
query SellerApplications($first: Int) {
  sellerApplications(first: $first) {
    id
    storeName
    legalName
    businessRegistration
    country
    description
    evidenceReference
    status
    decisionReason
    revision
    submissionVersion
    reviewedAt
    submittedAt
    updatedAt
  }
}
```

## sellerReputation

`query` → `SellerReputation!` · resolver: `apps.catalog.review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `storeSlug` | `String!` | req | `—` |  |

```graphql
query SellerReputation($storeSlug: String!) {
  sellerReputation(storeSlug: $storeSlug) {
    storeId
    reviewCount
    averageStars
    distribution {
      stars
      count
    }
    source
  }
}
```

## sellerReviews

`query` → `SellerReviewPage!` · resolver: `apps.catalog.review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `storeSlug` | `String!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query SellerReviews($storeSlug: String!, $first: Int, $beforeId: ID) {
  sellerReviews(storeSlug: $storeSlug, first: $first, beforeId: $beforeId) {
    items {
      id
      storeId
      orderId
      buyerLabel
      verifiedPurchase
      source
      stars
      body
      status
      revision
      reply {
        id
        body
        status
        createdAt
      }
      createdAt
      updatedAt
    }
    hasNextPage
    endId
  }
}
```

## serviceVersion

`query` → `String!` · resolver: `apps.core.schema`.



No arguments.

```graphql
query ServiceVersion {
  serviceVersion
}
```

## store

`query` → `StoreType` · resolver: `apps.stores.browsing`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `slug` | `String!` | req | `—` |  |

```graphql
query Store($slug: String!) {
  store(slug: $slug) {
    id
    name
    slug
    description
    shippingPolicy
    returnPolicy
    country
    isActive
    isSuspended
    statusRevision
    logoRevision
    logoAlt
    createdAt
    updatedAt
    logoUrl
    sellerDisplayName
  }
}
```

## storeCountries

`query` → `[String!]!` · resolver: `apps.stores.browsing`.



No arguments.

```graphql
query StoreCountries {
  storeCountries
}
```

## storeDirectory

`query` → `StoreDirectoryPage!` · resolver: `apps.stores.browsing`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `search` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `afterId` | `Int` | opt | `—` |  |
| `seller` | `String` | opt | `—` |  |
| `country` | `String` | opt | `—` |  |
| `order` | `StoreDirectoryOrder` | def | `DIRECTORY` |  |
| `after` | `String` | opt | `—` |  |
| `includeTotal` | `Boolean` | def | `false` |  |

```graphql
query StoreDirectory($search: String, $first: Int, $afterId: Int, $seller: String, $country: String, $order: StoreDirectoryOrder, $after: String, $includeTotal: Boolean) {
  storeDirectory(
    search: $search
    first: $first
    afterId: $afterId
    seller: $seller
    country: $country
    order: $order
    after: $after
    includeTotal: $includeTotal
  ) {
    stores {
      id
      name
      slug
      description
      shippingPolicy
      returnPolicy
      country
      isActive
      isSuspended
      statusRevision
      logoRevision
      logoAlt
      createdAt
      updatedAt
      logoUrl
      sellerDisplayName
    }
    hasNextPage
    endId
    endCursor
    totalCount
  }
}
```

## storeNews

`query` → `StoreNewsPage!` · resolver: `apps.notifications.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `storeId` | `ID!` | req | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |
| `first` | `Int` | def | `10` |  |

```graphql
query StoreNews($storeId: ID!, $beforeId: ID, $first: Int) {
  storeNews(storeId: $storeId, beforeId: $beforeId, first: $first) {
    items {
      published
      id
      title
      body
      createdAt
    }
    hasNextPage
    endId
  }
}
```

## storeProducts

`query` → `StoreProductPage!` · resolver: `apps.stores.browsing`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `slug` | `String!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `afterId` | `UUID` | opt | `—` |  |

```graphql
query StoreProducts($slug: String!, $first: Int, $afterId: UUID) {
  storeProducts(slug: $slug, first: $first, afterId: $afterId) {
    products {
      id
      name
      slug
      description
      category {
        id
        name
        slug
      }
      media {
        id
        url
        alt
        contentType
      }
      thumbnailUrl
      thumbnailAlt
      priceFrom {
        amount
        currency
      }
      priceTo {
        amount
        currency
      }
      variants {
        id
        name
        sku
      }
      availability
      store {
        id
        name
        slug
        description
        seller {
          displayName
          username
        }
      }
    }
    endId
    hasNextPage
  }
}
```

## stores

`query` → `[StoreType!]!` · resolver: `apps.stores.browsing`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `search` | `String` | opt | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `afterId` | `Int` | opt | `—` |  |

```graphql
query Stores($search: String, $first: Int, $afterId: Int) {
  stores(search: $search, first: $first, afterId: $afterId) {
    id
    name
    slug
    description
    shippingPolicy
    returnPolicy
    country
    isActive
    isSuspended
    statusRevision
    logoRevision
    logoAlt
    createdAt
    updatedAt
    logoUrl
    sellerDisplayName
  }
}
```

## violationReportHistory

`query` → `ReportDecisionPage!` · resolver: `apps.moderation.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `reportId` | `ID!` | req | `—` |  |
| `first` | `Int` | opt | `—` |  |
| `beforeId` | `ID` | opt | `—` |  |

```graphql
query ViolationReportHistory($reportId: ID!, $first: Int, $beforeId: ID) {
  violationReportHistory(reportId: $reportId, first: $first, beforeId: $beforeId) {
    events {
      id
      actorId
      previousStatus
      status
      reason
      revision
      createdAt
    }
    hasNextPage
    endId
  }
}
```

[🧭 Navigation](../NAVIGATION.md)
