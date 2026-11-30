[🧭 Navigation](../NAVIGATION.md)

# GraphQL mutation reference

Generated from the Python schema by `scripts/export_contracts.py`. A `!` type rejects null; req has no default, opt may be omitted, and def applies only when omitted, never when null is supplied. Domain authorization, revision and policy checks remain mandatory; see [MODULE_REFERENCE](MODULE_REFERENCE.md). Selection examples may be reduced. No mutation is executed by this exporter. Response fields do not grant write access.

## actOnHeldOrderFunds

`mutation` → `ActOnHeldFunds` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `action` | `String!` | req | `—` |  |
| `allocationId` | `ID` | opt | `—` |  |
| `amount` | `Decimal` | opt | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `currency` | `String` | opt | `—` |  |
| `evidenceReference` | `UUID` | opt | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `orderId` | `ID!` | req | `—` |  |

```graphql
mutation ActOnHeldOrderFunds($action: String!, $allocationId: ID, $amount: Decimal, $clientReference: UUID!, $currency: String, $evidenceReference: UUID, $expectedRevision: Int!, $operationsConfirmed: Boolean!, $orderId: ID!) {
  actOnHeldOrderFunds(
    action: $action
    allocationId: $allocationId
    amount: $amount
    clientReference: $clientReference
    currency: $currency
    evidenceReference: $evidenceReference
    expectedRevision: $expectedRevision
    operationsConfirmed: $operationsConfirmed
    orderId: $orderId
  ) {
    ok
    changed
    funds {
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

## actOnMarketplaceAuction

`mutation` → `MarketplaceAuctionResult` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `action` | `MarketplaceAuctionAction!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `guaranteeAccepted` | `Boolean` | def | `false` |  |
| `id` | `UUID!` | req | `—` |  |
| `offerId` | `UUID` | opt | `—` |  |
| `reason` | `String` | def | `""` |  |
| `simulationAccepted` | `Boolean!` | req | `—` |  |
| `termsAccepted` | `Boolean` | def | `false` |  |
| `termsDigest` | `String` | opt | `—` |  |
| `value` | `String` | opt | `—` |  |

```graphql
mutation ActOnMarketplaceAuction($action: MarketplaceAuctionAction!, $clientReference: UUID!, $expectedRevision: Int!, $guaranteeAccepted: Boolean, $id: UUID!, $offerId: UUID, $reason: String, $simulationAccepted: Boolean!, $termsAccepted: Boolean, $termsDigest: String, $value: String) {
  actOnMarketplaceAuction(
    action: $action
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    guaranteeAccepted: $guaranteeAccepted
    id: $id
    offerId: $offerId
    reason: $reason
    simulationAccepted: $simulationAccepted
    termsAccepted: $termsAccepted
    termsDigest: $termsDigest
    value: $value
  ) {
    ok
    auction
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

## addMyGradingCaseMessage

`mutation` → `GradingCaseResult` · resolver: `apps.grading.case_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `message` | `String!` | req | `—` |  |

```graphql
mutation AddMyGradingCaseMessage($expectedRevision: Int!, $id: ID!, $message: String!) {
  addMyGradingCaseMessage(
    expectedRevision: $expectedRevision
    id: $id
    message: $message
  ) {
    ok
    changed
    case {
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

## adminCreateDemoShipment

`mutation` → `DemoShipmentResult` · resolver: `apps.commerce.demo_shipping_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `carrier` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `orderId` | `ID!` | req | `—` |  |
| `trackingNumber` | `String` | def | `""` |  |

```graphql
mutation AdminCreateDemoShipment($carrier: String!, $clientReference: UUID!, $orderId: ID!, $trackingNumber: String) {
  adminCreateDemoShipment(
    carrier: $carrier
    clientReference: $clientReference
    orderId: $orderId
    trackingNumber: $trackingNumber
  ) {
    ok
    changed
    shipment {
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

## adminCreateShipmentRecord

`mutation` → `ShipmentRecordOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `carrier` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `orderId` | `ID!` | req | `—` |  |
| `trackingNumber` | `String` | def | `""` |  |

```graphql
mutation AdminCreateShipmentRecord($carrier: String!, $clientReference: UUID!, $evidenceReference: UUID!, $operationsConfirmed: Boolean!, $orderId: ID!, $trackingNumber: String) {
  adminCreateShipmentRecord(
    carrier: $carrier
    clientReference: $clientReference
    evidenceReference: $evidenceReference
    operationsConfirmed: $operationsConfirmed
    orderId: $orderId
    trackingNumber: $trackingNumber
  ) {
    ok
    changed
    shipment {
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

## adminDeleteProduct

`mutation` → `Result` · resolver: `apps.catalog.management_schema`.

Delete any Saleor product with permission and linked revision checks.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int` | opt | `—` |  |
| `productId` | `ID!` | req | `—` |  |

```graphql
mutation AdminDeleteProduct($expectedRevision: Int, $productId: ID!) {
  adminDeleteProduct(expectedRevision: $expectedRevision, productId: $productId) {
    ok
    user {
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

## adminEditProduct

`mutation` → `Result` · resolver: `apps.catalog.management_schema`.

Edit any Saleor product, including products not linked to a store.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int` | opt | `—` |  |
| `input` | `AdminProductInput!` | req | `—` |  |
| `productId` | `ID!` | req | `—` |  |

```graphql
mutation AdminEditProduct($expectedRevision: Int, $input: AdminProductInput!, $productId: ID!) {
  adminEditProduct(
    expectedRevision: $expectedRevision
    input: $input
    productId: $productId
  ) {
    ok
    user {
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

## adminExecuteOrderCancellation

`mutation` → `CancellationResult` · resolver: `apps.commerce.cancellation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedOrderUpdatedAt` | `DateTime!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `message` | `String!` | req | `—` |  |

```graphql
mutation AdminExecuteOrderCancellation($clientReference: UUID!, $expectedOrderUpdatedAt: DateTime!, $expectedRevision: Int!, $id: ID!, $internalNote: String, $message: String!) {
  adminExecuteOrderCancellation(
    clientReference: $clientReference
    expectedOrderUpdatedAt: $expectedOrderUpdatedAt
    expectedRevision: $expectedRevision
    id: $id
    internalNote: $internalNote
    message: $message
  ) {
    ok
    changed
    request {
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

## adminModerateSellerReview

`mutation` → `ReviewOperation` · resolver: `apps.catalog.review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |
| `target` | `String!` | req | `—` |  |

```graphql
mutation AdminModerateSellerReview($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $reason: String!, $status: String!, $target: String!) {
  adminModerateSellerReview(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    reason: $reason
    status: $status
    target: $target
  ) {
    ok
    changed
    review {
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

## adminPostCodCollectionToSaleor

`mutation` → `CodPostingResult` · resolver: `apps.commerce.cod_posting_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `expectedCollectionRevision` | `Int!` | req | `—` |  |
| `expectedOrderUpdatedAt` | `DateTime!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `orderId` | `ID!` | req | `—` |  |
| `recordVerified` | `Boolean!` | req | `—` |  |

```graphql
mutation AdminPostCodCollectionToSaleor($clientReference: UUID!, $evidenceReference: UUID!, $expectedCollectionRevision: Int!, $expectedOrderUpdatedAt: DateTime!, $internalNote: String, $operationsConfirmed: Boolean!, $orderId: ID!, $recordVerified: Boolean!) {
  adminPostCodCollectionToSaleor(
    clientReference: $clientReference
    evidenceReference: $evidenceReference
    expectedCollectionRevision: $expectedCollectionRevision
    expectedOrderUpdatedAt: $expectedOrderUpdatedAt
    internalNote: $internalNote
    operationsConfirmed: $operationsConfirmed
    orderId: $orderId
    recordVerified: $recordVerified
  ) {
    ok
    changed
    posting {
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

## adminPreviewCodNativePosting

`mutation` → `PreviewResult` · resolver: `apps.commerce.cod_posting_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
mutation AdminPreviewCodNativePosting($orderId: ID!) {
  adminPreviewCodNativePosting(orderId: $orderId) {
    ok
    quote {
      orderId
      collectionId
      collectionRevision
      amount {
        amount
        currency
      }
      orderUpdatedAt
      observedAt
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

## adminProcessStorageHolding

`mutation` → `AdminHoldingOperation` · resolver: `apps.warehouse.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `action` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `internalLocation` | `String` | def | `""` |  |
| `internalNote` | `String` | def | `""` |  |
| `message` | `String!` | req | `—` |  |
| `observedAt` | `DateTime!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation AdminProcessStorageHolding($action: String!, $clientReference: UUID!, $evidenceReference: UUID!, $expectedRevision: Int!, $id: ID!, $internalLocation: String, $internalNote: String, $message: String!, $observedAt: DateTime!, $operationsConfirmed: Boolean!) {
  adminProcessStorageHolding(
    action: $action
    clientReference: $clientReference
    evidenceReference: $evidenceReference
    expectedRevision: $expectedRevision
    id: $id
    internalLocation: $internalLocation
    internalNote: $internalNote
    message: $message
    observedAt: $observedAt
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    holding {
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

## adminProgressDemoGradingReturn

`mutation` → `ReturnOperation` · resolver: `apps.grading.return_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `carrier` | `String` | def | `""` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `location` | `String` | def | `""` |  |
| `message` | `String!` | req | `—` |  |
| `observedAt` | `DateTime!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |
| `trackingNumber` | `String` | def | `""` |  |

```graphql
mutation AdminProgressDemoGradingReturn($carrier: String, $clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $id: ID!, $location: String, $message: String!, $observedAt: DateTime!, $status: String!, $trackingNumber: String) {
  adminProgressDemoGradingReturn(
    carrier: $carrier
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    id: $id
    location: $location
    message: $message
    observedAt: $observedAt
    status: $status
    trackingNumber: $trackingNumber
  ) {
    ok
    changed
    request {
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

## adminProgressGradingReturn

`mutation` → `ReturnOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `carrier` | `String` | def | `""` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `location` | `String` | def | `""` |  |
| `message` | `String!` | req | `—` |  |
| `observedAt` | `DateTime!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |
| `trackingNumber` | `String` | def | `""` |  |

```graphql
mutation AdminProgressGradingReturn($carrier: String, $clientReference: UUID!, $evidenceReference: UUID!, $expectedRevision: Int!, $id: ID!, $location: String, $message: String!, $observedAt: DateTime!, $operationsConfirmed: Boolean!, $status: String!, $trackingNumber: String) {
  adminProgressGradingReturn(
    carrier: $carrier
    clientReference: $clientReference
    evidenceReference: $evidenceReference
    expectedRevision: $expectedRevision
    id: $id
    location: $location
    message: $message
    observedAt: $observedAt
    operationsConfirmed: $operationsConfirmed
    status: $status
    trackingNumber: $trackingNumber
  ) {
    ok
    changed
    request {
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

## adminRecordCodCollection

`mutation` → `CodCashResult` · resolver: `apps.commerce.cod_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `amount` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `collectedAt` | `DateTime!` | req | `—` |  |
| `currency` | `String!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `expectedOrderUpdatedAt` | `DateTime!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `message` | `String!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `orderId` | `ID!` | req | `—` |  |

```graphql
mutation AdminRecordCodCollection($amount: String!, $clientReference: UUID!, $collectedAt: DateTime!, $currency: String!, $evidenceReference: UUID!, $expectedOrderUpdatedAt: DateTime!, $expectedRevision: Int!, $internalNote: String, $message: String!, $operationsConfirmed: Boolean!, $orderId: ID!) {
  adminRecordCodCollection(
    amount: $amount
    clientReference: $clientReference
    collectedAt: $collectedAt
    currency: $currency
    evidenceReference: $evidenceReference
    expectedOrderUpdatedAt: $expectedOrderUpdatedAt
    expectedRevision: $expectedRevision
    internalNote: $internalNote
    message: $message
    operationsConfirmed: $operationsConfirmed
    orderId: $orderId
  ) {
    ok
    changed
    collection {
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

## adminRecordDemoGradingResult

`mutation` → `RecordGradingResult` · resolver: `apps.grading.result_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `input` | `GradingResultInput!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `submissionId` | `ID!` | req | `—` |  |

```graphql
mutation AdminRecordDemoGradingResult($clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $input: GradingResultInput!, $internalNote: String, $submissionId: ID!) {
  adminRecordDemoGradingResult(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    input: $input
    internalNote: $internalNote
    submissionId: $submissionId
  ) {
    ok
    changed
    result {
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

## adminRecordGradingResult

`mutation` → `RecordManualGradingResult` · resolver: `apps.grading.result_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `input` | `GradingResultInput!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `recordsChecked` | `Boolean!` | req | `—` |  |
| `submissionId` | `ID!` | req | `—` |  |

```graphql
mutation AdminRecordGradingResult($clientReference: UUID!, $evidenceReference: UUID!, $expectedRevision: Int!, $input: GradingResultInput!, $internalNote: String, $recordsChecked: Boolean!, $submissionId: ID!) {
  adminRecordGradingResult(
    clientReference: $clientReference
    evidenceReference: $evidenceReference
    expectedRevision: $expectedRevision
    input: $input
    internalNote: $internalNote
    recordsChecked: $recordsChecked
    submissionId: $submissionId
  ) {
    ok
    changed
    result {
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

## adminRecordShipmentProgress

`mutation` → `ShipmentRecordOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `location` | `String` | def | `""` |  |
| `message` | `String` | def | `""` |  |
| `occurredAt` | `DateTime!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |

```graphql
mutation AdminRecordShipmentProgress($clientReference: UUID!, $evidenceReference: UUID!, $expectedRevision: Int!, $id: ID!, $location: String, $message: String, $occurredAt: DateTime!, $operationsConfirmed: Boolean!, $status: String!) {
  adminRecordShipmentProgress(
    clientReference: $clientReference
    evidenceReference: $evidenceReference
    expectedRevision: $expectedRevision
    id: $id
    location: $location
    message: $message
    occurredAt: $occurredAt
    operationsConfirmed: $operationsConfirmed
    status: $status
  ) {
    ok
    changed
    shipment {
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

## adminRefreshCodNativePosting

`mutation` → `CodPostingResult` · resolver: `apps.commerce.cod_posting_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
mutation AdminRefreshCodNativePosting($orderId: ID!) {
  adminRefreshCodNativePosting(orderId: $orderId) {
    ok
    changed
    posting {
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

## adminRefreshOrderCancellation

`mutation` → `CancellationResult` · resolver: `apps.commerce.cancellation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
mutation AdminRefreshOrderCancellation($id: ID!) {
  adminRefreshOrderCancellation(id: $id) {
    ok
    changed
    request {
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

## adminRefreshPlatformOrder

`mutation` → `RefreshPlatformOrder` · resolver: `apps.commerce.admin_order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
mutation AdminRefreshPlatformOrder($id: ID!) {
  adminRefreshPlatformOrder(id: $id) {
    ok
    order {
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

## adminReviewGradingListingRequest

`mutation` → `AdminListingOperation` · resolver: `apps.grading.listing_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `decision` | `String!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `message` | `String!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `productTypeId` | `ID` | def | `""` |  |

```graphql
mutation AdminReviewGradingListingRequest($clientReference: UUID!, $decision: String!, $evidenceReference: UUID!, $expectedRevision: Int!, $id: UUID!, $internalNote: String, $message: String!, $operationsConfirmed: Boolean!, $productTypeId: ID) {
  adminReviewGradingListingRequest(
    clientReference: $clientReference
    decision: $decision
    evidenceReference: $evidenceReference
    expectedRevision: $expectedRevision
    id: $id
    internalNote: $internalNote
    message: $message
    operationsConfirmed: $operationsConfirmed
    productTypeId: $productTypeId
  ) {
    ok
    changed
    request {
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

## adminReviewOrderCancellation

`mutation` → `CancellationResult` · resolver: `apps.commerce.cancellation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `message` | `String!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |

```graphql
mutation AdminReviewOrderCancellation($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $internalNote: String, $message: String!, $status: String!) {
  adminReviewOrderCancellation(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    internalNote: $internalNote
    message: $message
    status: $status
  ) {
    ok
    changed
    request {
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

## adminReviewStorageExtension

`mutation` → `AdminHoldingOperation` · resolver: `apps.warehouse.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `decision` | `String!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `expectedExtensionRevision` | `Int!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `extensionId` | `UUID!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `message` | `String!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation AdminReviewStorageExtension($clientReference: UUID!, $decision: String!, $evidenceReference: UUID!, $expectedExtensionRevision: Int!, $expectedRevision: Int!, $extensionId: UUID!, $id: ID!, $message: String!, $operationsConfirmed: Boolean!) {
  adminReviewStorageExtension(
    clientReference: $clientReference
    decision: $decision
    evidenceReference: $evidenceReference
    expectedExtensionRevision: $expectedExtensionRevision
    expectedRevision: $expectedRevision
    extensionId: $extensionId
    id: $id
    message: $message
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    holding {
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

## adminUpdateDemoShipment

`mutation` → `DemoShipmentResult` · resolver: `apps.commerce.demo_shipping_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `location` | `String` | def | `""` |  |
| `message` | `String` | def | `""` |  |
| `occurredAt` | `DateTime` | opt | `—` |  |
| `status` | `String!` | req | `—` |  |

```graphql
mutation AdminUpdateDemoShipment($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $location: String, $message: String, $occurredAt: DateTime, $status: String!) {
  adminUpdateDemoShipment(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    location: $location
    message: $message
    occurredAt: $occurredAt
    status: $status
  ) {
    ok
    changed
    shipment {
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

## adminVoidCodCollectionEntry

`mutation` → `CodCashResult` · resolver: `apps.commerce.cod_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `incorrectEntryConfirmed` | `Boolean!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `message` | `String!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `orderId` | `ID!` | req | `—` |  |

```graphql
mutation AdminVoidCodCollectionEntry($clientReference: UUID!, $evidenceReference: UUID!, $expectedRevision: Int!, $incorrectEntryConfirmed: Boolean!, $internalNote: String, $message: String!, $operationsConfirmed: Boolean!, $orderId: ID!) {
  adminVoidCodCollectionEntry(
    clientReference: $clientReference
    evidenceReference: $evidenceReference
    expectedRevision: $expectedRevision
    incorrectEntryConfirmed: $incorrectEntryConfirmed
    internalNote: $internalNote
    message: $message
    operationsConfirmed: $operationsConfirmed
    orderId: $orderId
  ) {
    ok
    changed
    collection {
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

## advanceMySellerOrder

`mutation` → `SellerOrderOperation` · resolver: `apps.commerce.seller_order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `carrier` | `String` | def | `""` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `expectedSnapshotRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `message` | `String` | def | `""` |  |
| `status` | `String!` | req | `—` |  |
| `trackingNumber` | `String` | def | `""` |  |

```graphql
mutation AdvanceMySellerOrder($carrier: String, $clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $expectedSnapshotRevision: Int!, $id: ID!, $internalNote: String, $message: String, $status: String!, $trackingNumber: String) {
  advanceMySellerOrder(
    carrier: $carrier
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    expectedSnapshotRevision: $expectedSnapshotRevision
    id: $id
    internalNote: $internalNote
    message: $message
    status: $status
    trackingNumber: $trackingNumber
  ) {
    ok
    changed
    order {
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

## blockProductCommentAuthor

`mutation` → `CommentBlockOperation` · resolver: `apps.conversations.blocking_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `commentId` | `ID!` | req | `—` |  |

```graphql
mutation BlockProductCommentAuthor($clientReference: UUID!, $commentId: ID!) {
  blockProductCommentAuthor(
    clientReference: $clientReference
    commentId: $commentId
  ) {
    ok
    changed
    block {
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

## calculateMyCheckoutDeliveryOptions

`mutation` → `CheckoutDeliveryOptionsResult` · resolver: `apps.commerce.checkout_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `auctionOfferId` | `UUID` | opt | `—` |  |

```graphql
mutation CalculateMyCheckoutDeliveryOptions($auctionOfferId: UUID) {
  calculateMyCheckoutDeliveryOptions(auctionOfferId: $auctionOfferId) {
    ok
    options {
      optionId
      name
      quotedPrice {
        amount
        currency
      }
      minimumDeliveryDays
      maximumDeliveryDays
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

## cancelGradingBatch

`mutation` → `BatchResult` · resolver: `apps.grading.batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `message` | `String!` | req | `—` |  |

```graphql
mutation CancelGradingBatch($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $message: String!) {
  cancelGradingBatch(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    message: $message
  ) {
    ok
    changed
    batch {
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

## cancelMyAuctionPlan

`mutation` → `PlanOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation CancelMyAuctionPlan($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $operationsConfirmed: Boolean!) {
  cancelMyAuctionPlan(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    plan {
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

## cancelMyDemoAuctionPlan

`mutation` → `PlanOperation` · resolver: `apps.auctions.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation CancelMyDemoAuctionPlan($clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $id: ID!) {
  cancelMyDemoAuctionPlan(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    changed
    plan {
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

## cancelMyDemoGradingReturn

`mutation` → `ReturnOperation` · resolver: `apps.grading.return_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation CancelMyDemoGradingReturn($clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $id: ID!) {
  cancelMyDemoGradingReturn(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    changed
    request {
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

## cancelMyFuzcakePickup

`mutation` → `FuzcakeDeliveryResult` · resolver: `apps.commerce.fuzcake_delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation CancelMyFuzcakePickup($clientReference: UUID!, $expectedRevision: Int!, $id: ID!) {
  cancelMyFuzcakePickup(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    recorded
    delivery {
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

## cancelMyGradingReturn

`mutation` → `ReturnOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation CancelMyGradingReturn($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $operationsConfirmed: Boolean!) {
  cancelMyGradingReturn(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    request {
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

## cancelMyGradingSubmission

`mutation` → `SubmissionResult` · resolver: `apps.grading.submission_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation CancelMyGradingSubmission($expectedRevision: Int!, $id: ID!) {
  cancelMyGradingSubmission(expectedRevision: $expectedRevision, id: $id) {
    ok
    changed
    submission {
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

## cancelMySimulatedBidWithdrawal

`mutation` → `WithdrawalOperation` · resolver: `apps.auctions.withdrawal_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |

```graphql
mutation CancelMySimulatedBidWithdrawal($clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $id: UUID!) {
  cancelMySimulatedBidWithdrawal(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    changed
    request {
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

## changeLocalAuctionSimulation

`mutation` → `SessionOperation` · resolver: `apps.auctions.simulation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |

```graphql
mutation ChangeLocalAuctionSimulation($clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $id: UUID!, $status: String!) {
  changeLocalAuctionSimulation(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    id: $id
    status: $status
  ) {
    ok
    changed
    session {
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

## changeMyDirectMessage

`mutation` → `DirectResult` · resolver: `apps.conversations.direct_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `accountScope` | `String!` | req | `—` |  |
| `action` | `String!` | req | `—` |  |
| `body` | `String` | opt | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation ChangeMyDirectMessage($accountScope: String!, $action: String!, $body: String, $clientReference: UUID!, $expectedRevision: Int!, $id: ID!) {
  changeMyDirectMessage(
    accountScope: $accountScope
    action: $action
    body: $body
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    recorded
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

## changeMyStorageHolding

`mutation` → `HoldingOperation` · resolver: `apps.warehouse.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `action` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `message` | `String` | def | `""` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation ChangeMyStorageHolding($action: String!, $clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $message: String, $operationsConfirmed: Boolean!) {
  changeMyStorageHolding(
    action: $action
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    message: $message
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    holding {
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

## changePassword

`mutation` → `Result` · resolver: `apps.accounts.schema`.

Require the current password and apply all Django password validators.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `currentPassword` | `String!` | req | `—` |  |
| `expectedAccountId` | `ID` | opt | `—` |  |
| `newPassword` | `String!` | req | `—` |  |

```graphql
mutation ChangePassword($currentPassword: String!, $expectedAccountId: ID, $newPassword: String!) {
  changePassword(
    currentPassword: $currentPassword
    expectedAccountId: $expectedAccountId
    newPassword: $newPassword
  ) {
    ok
    user {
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

## closeBuyingRequest

`mutation` → `BuyingWriteResult` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation CloseBuyingRequest($expectedRevision: Int!, $id: ID!) {
  closeBuyingRequest(expectedRevision: $expectedRevision, id: $id) {
    ok
    changed
    post {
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
    proposal {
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

## closeOrderComplaint

`mutation` → `CloseComplaint` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `message` | `String!` | req | `—` |  |
| `withdraw` | `Boolean` | def | `false` |  |

```graphql
mutation CloseOrderComplaint($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $message: String!, $withdraw: Boolean) {
  closeOrderComplaint(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    message: $message
    withdraw: $withdraw
  ) {
    ok
    changed
    complaint {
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

## completeMyWalletOrder

`mutation` → `WalletPaymentResult` · resolver: `apps.commerce.wallet_payment_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `received` | `Boolean!` | req | `—` |  |

```graphql
mutation CompleteMyWalletOrder($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $received: Boolean!) {
  completeMyWalletOrder(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    received: $received
  ) {
    ok
    recorded
    payment {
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

## confirmMyDemoGradingReturn

`mutation` → `ReturnOperation` · resolver: `apps.grading.return_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation ConfirmMyDemoGradingReturn($clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $id: ID!) {
  confirmMyDemoGradingReturn(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    changed
    request {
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

## confirmMyGradingReturn

`mutation` → `ReturnOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation ConfirmMyGradingReturn($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $operationsConfirmed: Boolean!) {
  confirmMyGradingReturn(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    request {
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

## confirmMyOrderReceived

`mutation` → `ConfirmMyOrderReceived` · resolver: `apps.commerce.delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedDeliveryRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `received` | `Boolean!` | req | `—` |  |

```graphql
mutation ConfirmMyOrderReceived($clientReference: UUID!, $expectedDeliveryRevision: Int!, $id: ID!, $received: Boolean!) {
  confirmMyOrderReceived(
    clientReference: $clientReference
    expectedDeliveryRevision: $expectedDeliveryRevision
    id: $id
    received: $received
  ) {
    ok
    changed
    receipt {
      source
      id
      clientReference
      deliveryRevision
      confirmedAt
      orderStatusAtConfirmation
      orderUpdatedAt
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

## confirmMyOrderShopReceipt

`mutation` → `ConfirmOrderShopReceipt` · resolver: `apps.commerce.multi_shop_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `entitlementId` | `ID!` | req | `—` |  |
| `expectedShipmentRevision` | `Int!` | req | `—` |  |
| `received` | `Boolean!` | req | `—` |  |

```graphql
mutation ConfirmMyOrderShopReceipt($clientReference: UUID!, $entitlementId: ID!, $expectedShipmentRevision: Int!, $received: Boolean!) {
  confirmMyOrderShopReceipt(
    clientReference: $clientReference
    entitlementId: $entitlementId
    expectedShipmentRevision: $expectedShipmentRevision
    received: $received
  ) {
    ok
    recorded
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

## confirmSignInEmailVerification

`mutation` → `Result` · resolver: `apps.accounts.schema`.

Verify email using current credentials and single-use mailbox proof.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `identifier` | `String!` | req | `—` |  |
| `password` | `String!` | req | `—` |  |
| `token` | `String!` | req | `—` |  |

```graphql
mutation ConfirmSignInEmailVerification($identifier: String!, $password: String!, $token: String!) {
  confirmSignInEmailVerification(
    identifier: $identifier
    password: $password
    token: $token
  ) {
    ok
    user {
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

## createGradingBatch

`mutation` → `BatchResult` · resolver: `apps.grading.batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `code` | `String!` | req | `—` |  |
| `submissionIds` | `[ID!]!` | req | `—` |  |

```graphql
mutation CreateGradingBatch($code: String!, $submissionIds: [ID!]!) {
  createGradingBatch(code: $code, submissionIds: $submissionIds) {
    ok
    changed
    batch {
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

## createMarketplaceAuction

`mutation` → `MarketplaceAuctionResult` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `input` | `MarketplaceAuctionInput!` | req | `—` |  |
| `productId` | `UUID!` | req | `—` |  |
| `simulationAccepted` | `Boolean!` | req | `—` |  |

```graphql
mutation CreateMarketplaceAuction($clientReference: UUID!, $input: MarketplaceAuctionInput!, $productId: UUID!, $simulationAccepted: Boolean!) {
  createMarketplaceAuction(
    clientReference: $clientReference
    input: $input
    productId: $productId
    simulationAccepted: $simulationAccepted
  ) {
    ok
    auction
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

## createMyAuctionPlan

`mutation` → `PlanOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `input` | `AuctionConfigurationInput!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `productId` | `UUID!` | req | `—` |  |

```graphql
mutation CreateMyAuctionPlan($clientReference: UUID!, $input: AuctionConfigurationInput!, $operationsConfirmed: Boolean!, $productId: UUID!) {
  createMyAuctionPlan(
    clientReference: $clientReference
    input: $input
    operationsConfirmed: $operationsConfirmed
    productId: $productId
  ) {
    ok
    changed
    plan {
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

## createMyDemoAuctionPlan

`mutation` → `PlanOperation` · resolver: `apps.auctions.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `input` | `AuctionConfigurationInput!` | req | `—` |  |
| `productId` | `UUID!` | req | `—` |  |

```graphql
mutation CreateMyDemoAuctionPlan($clientReference: UUID!, $demoAccepted: Boolean!, $input: AuctionConfigurationInput!, $productId: UUID!) {
  createMyDemoAuctionPlan(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    input: $input
    productId: $productId
  ) {
    ok
    changed
    plan {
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

## createMyLocalAuctionSimulation

`mutation` → `SessionOperation` · resolver: `apps.auctions.simulation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `previewId` | `UUID!` | req | `—` |  |

```graphql
mutation CreateMyLocalAuctionSimulation($clientReference: UUID!, $demoAccepted: Boolean!, $previewId: UUID!) {
  createMyLocalAuctionSimulation(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    previewId: $previewId
  ) {
    ok
    changed
    session {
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

## createMyProductReview

`mutation` → `MyProductReviewResult` · resolver: `apps.catalog.product_review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `body` | `String` | def | `""` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `orderId` | `ID!` | req | `—` |  |
| `product` | `ID!` | req | `—` |  |
| `stars` | `Int!` | req | `—` |  |

```graphql
mutation CreateMyProductReview($body: String, $clientReference: UUID!, $orderId: ID!, $product: ID!, $stars: Int!) {
  createMyProductReview(
    body: $body
    clientReference: $clientReference
    orderId: $orderId
    product: $product
    stars: $stars
  ) {
    ok
    recorded
    review {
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

## createMySellerReview

`mutation` → `ReviewOperation` · resolver: `apps.catalog.review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `body` | `String` | def | `""` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `orderId` | `ID!` | req | `—` |  |
| `stars` | `Int!` | req | `—` |  |
| `storeId` | `ID!` | req | `—` |  |

```graphql
mutation CreateMySellerReview($body: String, $clientReference: UUID!, $orderId: ID!, $stars: Int!, $storeId: ID!) {
  createMySellerReview(
    body: $body
    clientReference: $clientReference
    orderId: $orderId
    stars: $stars
    storeId: $storeId
  ) {
    ok
    changed
    review {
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

## decideMyDemoGradingResult

`mutation` → `DecideGradingResult` · resolver: `apps.grading.result_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `decision` | `String!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `message` | `String` | def | `""` |  |
| `requestedAction` | `String` | def | `""` |  |
| `resultId` | `ID!` | req | `—` |  |
| `submissionId` | `ID!` | req | `—` |  |

```graphql
mutation DecideMyDemoGradingResult($clientReference: UUID!, $decision: String!, $demoAccepted: Boolean!, $expectedRevision: Int!, $message: String, $requestedAction: String, $resultId: ID!, $submissionId: ID!) {
  decideMyDemoGradingResult(
    clientReference: $clientReference
    decision: $decision
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    message: $message
    requestedAction: $requestedAction
    resultId: $resultId
    submissionId: $submissionId
  ) {
    ok
    changed
    decision {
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

## decideMyGradingReceipt

`mutation` → `ReceiptResult` · resolver: `apps.grading.receipt_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `decision` | `String!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `message` | `String` | def | `""` |  |
| `receiptId` | `ID!` | req | `—` |  |

```graphql
mutation DecideMyGradingReceipt($decision: String!, $expectedRevision: Int!, $id: ID!, $message: String, $receiptId: ID!) {
  decideMyGradingReceipt(
    decision: $decision
    expectedRevision: $expectedRevision
    id: $id
    message: $message
    receiptId: $receiptId
  ) {
    ok
    changed
    receipt {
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

## decideMyGradingResult

`mutation` → `DecideManualGradingResult` · resolver: `apps.grading.result_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `decision` | `String!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `message` | `String` | def | `""` |  |
| `requestedAction` | `String` | def | `""` |  |
| `resultId` | `ID!` | req | `—` |  |
| `resultReviewed` | `Boolean!` | req | `—` |  |
| `submissionId` | `ID!` | req | `—` |  |

```graphql
mutation DecideMyGradingResult($clientReference: UUID!, $decision: String!, $expectedRevision: Int!, $message: String, $requestedAction: String, $resultId: ID!, $resultReviewed: Boolean!, $submissionId: ID!) {
  decideMyGradingResult(
    clientReference: $clientReference
    decision: $decision
    expectedRevision: $expectedRevision
    message: $message
    requestedAction: $requestedAction
    resultId: $resultId
    resultReviewed: $resultReviewed
    submissionId: $submissionId
  ) {
    ok
    changed
    decision {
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

## decideMyOrderCancellation

`mutation` → `DecideCancellation` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `accepted` | `Boolean!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation DecideMyOrderCancellation($accepted: Boolean!, $clientReference: UUID!, $expectedRevision: Int!, $id: ID!) {
  decideMyOrderCancellation(
    accepted: $accepted
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    changed
    agreement {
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

## deleteAddress

`mutation` → `Result` · resolver: `apps.accounts.address_schema`.

Delete an owned address without exposing entries owned by other users.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedUpdatedAt` | `DateTime` | opt | `—` |  |
| `id` | `Int!` | req | `—` |  |

```graphql
mutation DeleteAddress($expectedUpdatedAt: DateTime, $id: Int!) {
  deleteAddress(expectedUpdatedAt: $expectedUpdatedAt, id: $id) {
    ok
    user {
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

## deleteManagedImage

`mutation` → `ManagementResult` · resolver: `apps.catalog.management_schema`.

Delete an image only after verifying product-gallery membership.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `mediaId` | `ID!` | req | `—` |  |

```graphql
mutation DeleteManagedImage($expectedRevision: Int!, $id: UUID!, $mediaId: ID!) {
  deleteManagedImage(
    expectedRevision: $expectedRevision
    id: $id
    mediaId: $mediaId
  ) {
    ok
    product {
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

## deleteManagedProduct

`mutation` → `ManagementResult` · resolver: `apps.catalog.management_schema`.

Delete an owned product and retain its local audit tombstone.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |

```graphql
mutation DeleteManagedProduct($expectedRevision: Int!, $id: UUID!) {
  deleteManagedProduct(expectedRevision: $expectedRevision, id: $id) {
    ok
    product {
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

## deleteMyProductComment

`mutation` → `CommentResult` · resolver: `apps.conversations.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation DeleteMyProductComment($expectedRevision: Int!, $id: ID!) {
  deleteMyProductComment(expectedRevision: $expectedRevision, id: $id) {
    ok
    changed
    comment {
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

## deleteMyStoreLogo

`mutation` → `StoreLogoResult` · resolver: `apps.stores.browsing`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |

```graphql
mutation DeleteMyStoreLogo($expectedRevision: Int!) {
  deleteMyStoreLogo(expectedRevision: $expectedRevision) {
    ok
    changed
    store {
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

## dispatchGradingBatch

`mutation` → `BatchResult` · resolver: `apps.grading.batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `carrier` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `destination` | `String!` | req | `—` |  |
| `dispatchedAt` | `DateTime!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `handoverNote` | `String!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `proofId` | `ID!` | req | `—` |  |
| `publicMessage` | `String!` | req | `—` |  |
| `serviceConfirmed` | `Boolean!` | req | `—` |  |
| `trackingNumber` | `String!` | req | `—` |  |

```graphql
mutation DispatchGradingBatch($carrier: String!, $clientReference: UUID!, $destination: String!, $dispatchedAt: DateTime!, $expectedRevision: Int!, $handoverNote: String!, $id: ID!, $proofId: ID!, $publicMessage: String!, $serviceConfirmed: Boolean!, $trackingNumber: String!) {
  dispatchGradingBatch(
    carrier: $carrier
    clientReference: $clientReference
    destination: $destination
    dispatchedAt: $dispatchedAt
    expectedRevision: $expectedRevision
    handoverNote: $handoverNote
    id: $id
    proofId: $proofId
    publicMessage: $publicMessage
    serviceConfirmed: $serviceConfirmed
    trackingNumber: $trackingNumber
  ) {
    ok
    changed
    batch {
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

## dropMyMessageUpload

`mutation` → `DirectResult` · resolver: `apps.conversations.direct_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `accountScope` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |

```graphql
mutation DropMyMessageUpload($accountScope: String!, $clientReference: UUID!, $id: UUID!) {
  dropMyMessageUpload(
    accountScope: $accountScope
    clientReference: $clientReference
    id: $id
  ) {
    ok
    recorded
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

## editMyAuctionPlan

`mutation` → `PlanOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `input` | `AuctionConfigurationInput!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation EditMyAuctionPlan($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $input: AuctionConfigurationInput!, $operationsConfirmed: Boolean!) {
  editMyAuctionPlan(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    input: $input
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    plan {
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

## editMyDemoAuctionPlan

`mutation` → `PlanOperation` · resolver: `apps.auctions.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `input` | `AuctionConfigurationInput!` | req | `—` |  |

```graphql
mutation EditMyDemoAuctionPlan($clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $id: ID!, $input: AuctionConfigurationInput!) {
  editMyDemoAuctionPlan(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    id: $id
    input: $input
  ) {
    ok
    changed
    plan {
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

## executeAdminGradeSubmitOwnerAction

`mutation` → `GradeSubmitOperation` · resolver: `apps.grading.journey_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `arguments` | `GenericScalar!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `operation` | `String!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `submissionId` | `ID!` | req | `—` |  |

```graphql
mutation ExecuteAdminGradeSubmitOwnerAction($arguments: GenericScalar!, $clientReference: UUID!, $operation: String!, $operationsConfirmed: Boolean!, $submissionId: ID!) {
  executeAdminGradeSubmitOwnerAction(
    arguments: $arguments
    clientReference: $clientReference
    operation: $operation
    operationsConfirmed: $operationsConfirmed
    submissionId: $submissionId
  ) {
    ok
    recorded
    commandId
    affected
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

## followAuctionPreview

`mutation` → `FollowOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation FollowAuctionPreview($clientReference: UUID!, $id: UUID!, $operationsConfirmed: Boolean!) {
  followAuctionPreview(
    clientReference: $clientReference
    id: $id
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    follow {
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

## followDemoAuctionPreview

`mutation` → `FollowOperation` · resolver: `apps.auctions.preview_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |

```graphql
mutation FollowDemoAuctionPreview($clientReference: UUID!, $demoAccepted: Boolean!, $id: UUID!) {
  followDemoAuctionPreview(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    id: $id
  ) {
    ok
    changed
    follow {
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

## hideAuctionPreview

`mutation` → `PublicationOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |

```graphql
mutation HideAuctionPreview($clientReference: UUID!, $expectedRevision: Int!, $id: UUID!, $operationsConfirmed: Boolean!, $reason: String!) {
  hideAuctionPreview(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    operationsConfirmed: $operationsConfirmed
    reason: $reason
  ) {
    ok
    changed
    publication {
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

## hideDemoAuctionPreview

`mutation` → `PublicationOperation` · resolver: `apps.auctions.preview_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |

```graphql
mutation HideDemoAuctionPreview($clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $id: UUID!, $reason: String!) {
  hideDemoAuctionPreview(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    id: $id
    reason: $reason
  ) {
    ok
    changed
    publication {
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

## login

`mutation` → `Result` · resolver: `apps.accounts.schema`.

Start an HttpOnly Django session with a fixed server-side expiry.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `identifier` | `String!` | req | `—` |  |
| `password` | `String!` | req | `—` |  |
| `rememberMe` | `Boolean` | def | `false` |  |

```graphql
mutation Login($identifier: String!, $password: String!, $rememberMe: Boolean) {
  login(identifier: $identifier, password: $password, rememberMe: $rememberMe) {
    ok
    user {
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

## logout

`mutation` → `Result` · resolver: `apps.accounts.schema`.

Revoke this browser session; repeated calls are safe.

No arguments.

```graphql
mutation Logout {
  logout {
    ok
    user {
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

## markNotificationRead

`mutation` → `Result` · resolver: `apps.notifications.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |
| `read` | `Boolean` | def | `true` |  |

```graphql
mutation MarkNotificationRead($id: ID!, $read: Boolean) {
  markNotificationRead(id: $id, read: $read) {
    ok
    user {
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

## markNotificationsRead

`mutation` → `Result` · resolver: `apps.notifications.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `category` | `String` | opt | `—` |  |
| `upToId` | `ID!` | req | `—` |  |

```graphql
mutation MarkNotificationsRead($category: String, $upToId: ID!) {
  markNotificationsRead(category: $category, upToId: $upToId) {
    ok
    user {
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

## messageOrderComplaint

`mutation` → `MessageComplaint` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `message` | `String!` | req | `—` |  |
| `shareWithCounterparty` | `Boolean!` | req | `—` |  |

```graphql
mutation MessageOrderComplaint($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $message: String!, $shareWithCounterparty: Boolean!) {
  messageOrderComplaint(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    message: $message
    shareWithCounterparty: $shareWithCounterparty
  ) {
    ok
    changed
    complaint {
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

## moderateBuyingRequest

`mutation` → `BuyingModerationResult` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedModerationRevision` | `Int!` | req | `—` |  |
| `hidden` | `Boolean!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |

```graphql
mutation ModerateBuyingRequest($clientReference: UUID!, $expectedModerationRevision: Int!, $hidden: Boolean!, $id: ID!, $reason: String!) {
  moderateBuyingRequest(
    clientReference: $clientReference
    expectedModerationRevision: $expectedModerationRevision
    hidden: $hidden
    id: $id
    reason: $reason
  ) {
    ok
    changed
    target {
      isHidden
      moderationRevision
      moderationReason
      id
      kind
      status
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

## moderateProductComment

`mutation` → `CommentResult` · resolver: `apps.conversations.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |

```graphql
mutation ModerateProductComment($expectedRevision: Int!, $id: ID!, $reason: String!, $status: String!) {
  moderateProductComment(
    expectedRevision: $expectedRevision
    id: $id
    reason: $reason
    status: $status
  ) {
    ok
    changed
    comment {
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

## moderateProductReview

`mutation` → `ProductReviewResult` · resolver: `apps.catalog.product_review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `hidden` | `Boolean!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `reason` | `String` | opt | `—` |  |
| `target` | `String!` | req | `—` |  |

```graphql
mutation ModerateProductReview($clientReference: UUID!, $expectedRevision: Int!, $hidden: Boolean!, $id: ID!, $reason: String, $target: String!) {
  moderateProductReview(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    hidden: $hidden
    id: $id
    reason: $reason
    target: $target
  ) {
    ok
    recorded
    review {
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

## moderateReportedSellerProposal

`mutation` → `BuyingModerationResult` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedModerationRevision` | `Int!` | req | `—` |  |
| `hidden` | `Boolean!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `reportId` | `ID!` | req | `—` |  |

```graphql
mutation ModerateReportedSellerProposal($clientReference: UUID!, $expectedModerationRevision: Int!, $hidden: Boolean!, $reason: String!, $reportId: ID!) {
  moderateReportedSellerProposal(
    clientReference: $clientReference
    expectedModerationRevision: $expectedModerationRevision
    hidden: $hidden
    reason: $reason
    reportId: $reportId
  ) {
    ok
    changed
    target {
      isHidden
      moderationRevision
      moderationReason
      id
      kind
      status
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

## observeAdminGradeSubmitPublication

`mutation` → `GradeSubmitOperation` · resolver: `apps.grading.journey_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedProductRevision` | `Int!` | req | `—` |  |
| `listingId` | `UUID!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation ObserveAdminGradeSubmitPublication($clientReference: UUID!, $expectedProductRevision: Int!, $listingId: UUID!, $operationsConfirmed: Boolean!) {
  observeAdminGradeSubmitPublication(
    clientReference: $clientReference
    expectedProductRevision: $expectedProductRevision
    listingId: $listingId
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    recorded
    commandId
    affected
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

## openGradingShipmentCase

`mutation` → `GradingCaseResult` · resolver: `apps.grading.case_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `details` | `String!` | req | `—` |  |
| `kind` | `String!` | req | `—` |  |
| `shareShipmentDetails` | `Boolean!` | req | `—` |  |
| `shipmentId` | `ID!` | req | `—` |  |
| `shipmentLeg` | `String!` | req | `—` |  |
| `submissionId` | `ID!` | req | `—` |  |

```graphql
mutation OpenGradingShipmentCase($clientReference: UUID!, $details: String!, $kind: String!, $shareShipmentDetails: Boolean!, $shipmentId: ID!, $shipmentLeg: String!, $submissionId: ID!) {
  openGradingShipmentCase(
    clientReference: $clientReference
    details: $details
    kind: $kind
    shareShipmentDetails: $shareShipmentDetails
    shipmentId: $shipmentId
    shipmentLeg: $shipmentLeg
    submissionId: $submissionId
  ) {
    ok
    changed
    case {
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

## openMyConversation

`mutation` → `DirectResult` · resolver: `apps.conversations.direct_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `accountScope` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `sourceId` | `ID!` | req | `—` |  |
| `sourceKind` | `String!` | req | `—` |  |

```graphql
mutation OpenMyConversation($accountScope: String!, $clientReference: UUID!, $sourceId: ID!, $sourceKind: String!) {
  openMyConversation(
    accountScope: $accountScope
    clientReference: $clientReference
    sourceId: $sourceId
    sourceKind: $sourceKind
  ) {
    ok
    recorded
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

## openMyGradingCase

`mutation` → `GradingCaseResult` · resolver: `apps.grading.case_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `details` | `String!` | req | `—` |  |
| `kind` | `String!` | req | `—` |  |
| `submissionId` | `ID!` | req | `—` |  |

```graphql
mutation OpenMyGradingCase($clientReference: UUID!, $details: String!, $kind: String!, $submissionId: ID!) {
  openMyGradingCase(
    clientReference: $clientReference
    details: $details
    kind: $kind
    submissionId: $submissionId
  ) {
    ok
    changed
    case {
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

## openMyOrderComplaint

`mutation` → `OpenComplaint` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `category` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `details` | `String!` | req | `—` |  |
| `entitlementId` | `ID!` | req | `—` |  |
| `shareWithCounterparty` | `Boolean!` | req | `—` |  |

```graphql
mutation OpenMyOrderComplaint($category: String!, $clientReference: UUID!, $details: String!, $entitlementId: ID!, $shareWithCounterparty: Boolean!) {
  openMyOrderComplaint(
    category: $category
    clientReference: $clientReference
    details: $details
    entitlementId: $entitlementId
    shareWithCounterparty: $shareWithCounterparty
  ) {
    ok
    changed
    complaint {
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

## placeMyCodOrder

`mutation` → `PlaceOrderResult` · resolver: `apps.commerce.order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `acceptedTerms` | `Boolean!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `currency` | `String!` | req | `—` |  |
| `expectedTotal` | `Decimal!` | req | `—` |  |
| `expectedUpdatedAt` | `DateTime!` | req | `—` |  |
| `multiShopAccepted` | `Boolean` | opt | `—` |  |
| `multiShopDigest` | `String` | opt | `—` |  |
| `termsVersion` | `String!` | req | `—` |  |

```graphql
mutation PlaceMyCodOrder($acceptedTerms: Boolean!, $clientReference: UUID!, $currency: String!, $expectedTotal: Decimal!, $expectedUpdatedAt: DateTime!, $multiShopAccepted: Boolean, $multiShopDigest: String, $termsVersion: String!) {
  placeMyCodOrder(
    acceptedTerms: $acceptedTerms
    clientReference: $clientReference
    currency: $currency
    expectedTotal: $expectedTotal
    expectedUpdatedAt: $expectedUpdatedAt
    multiShopAccepted: $multiShopAccepted
    multiShopDigest: $multiShopDigest
    termsVersion: $termsVersion
  ) {
    ok
    placement {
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

## placeMyHeldTransferOrder

`mutation` → `PlaceOrderResult` · resolver: `apps.commerce.governance_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `acceptedTerms` | `Boolean!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `currency` | `String!` | req | `—` |  |
| `expectedTotal` | `Decimal!` | req | `—` |  |
| `expectedUpdatedAt` | `DateTime!` | req | `—` |  |
| `multiShopAccepted` | `Boolean` | opt | `—` |  |
| `multiShopDigest` | `String` | opt | `—` |  |
| `termsVersion` | `String!` | req | `—` |  |

```graphql
mutation PlaceMyHeldTransferOrder($acceptedTerms: Boolean!, $clientReference: UUID!, $currency: String!, $expectedTotal: Decimal!, $expectedUpdatedAt: DateTime!, $multiShopAccepted: Boolean, $multiShopDigest: String, $termsVersion: String!) {
  placeMyHeldTransferOrder(
    acceptedTerms: $acceptedTerms
    clientReference: $clientReference
    currency: $currency
    expectedTotal: $expectedTotal
    expectedUpdatedAt: $expectedUpdatedAt
    multiShopAccepted: $multiShopAccepted
    multiShopDigest: $multiShopDigest
    termsVersion: $termsVersion
  ) {
    ok
    placement {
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

## placeMySimulatedAuctionBid

`mutation` → `BidOperation` · resolver: `apps.auctions.simulation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `amount` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |

```graphql
mutation PlaceMySimulatedAuctionBid($amount: String!, $clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $id: UUID!) {
  placeMySimulatedAuctionBid(
    amount: $amount
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    changed
    bid {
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

## placeMyWalletOrder

`mutation` → `PlaceOrderResult` · resolver: `apps.commerce.wallet_payment_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `acceptedTerms` | `Boolean!` | req | `—` |  |
| `auctionOfferId` | `UUID` | opt | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `currency` | `String!` | req | `—` |  |
| `expectedTotal` | `Decimal!` | req | `—` |  |
| `expectedUpdatedAt` | `DateTime!` | req | `—` |  |
| `multiShopAccepted` | `Boolean` | opt | `—` |  |
| `multiShopDigest` | `String` | opt | `—` |  |
| `termsVersion` | `String!` | req | `—` |  |
| `walletScope` | `String!` | req | `—` |  |
| `walletTermsDigest` | `String!` | req | `—` |  |

```graphql
mutation PlaceMyWalletOrder($acceptedTerms: Boolean!, $auctionOfferId: UUID, $clientReference: UUID!, $currency: String!, $expectedTotal: Decimal!, $expectedUpdatedAt: DateTime!, $multiShopAccepted: Boolean, $multiShopDigest: String, $termsVersion: String!, $walletScope: String!, $walletTermsDigest: String!) {
  placeMyWalletOrder(
    acceptedTerms: $acceptedTerms
    auctionOfferId: $auctionOfferId
    clientReference: $clientReference
    currency: $currency
    expectedTotal: $expectedTotal
    expectedUpdatedAt: $expectedUpdatedAt
    multiShopAccepted: $multiShopAccepted
    multiShopDigest: $multiShopDigest
    termsVersion: $termsVersion
    walletScope: $walletScope
    walletTermsDigest: $walletTermsDigest
  ) {
    ok
    placement {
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

## postProductComment

`mutation` → `CommentResult` · resolver: `apps.conversations.schema`.

Omit parentId for a root; only the product's seller can supply a parentId.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `body` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `parentId` | `ID` | opt | `—` |  |
| `productId` | `ID!` | req | `—` |  |

```graphql
mutation PostProductComment($body: String!, $clientReference: UUID!, $parentId: ID, $productId: ID!) {
  postProductComment(
    body: $body
    clientReference: $clientReference
    parentId: $parentId
    productId: $productId
  ) {
    ok
    changed
    comment {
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

## prepareMarketplaceCheckout

`mutation` → `MarketplaceAuctionResult` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `acceptedTerms` | `Boolean!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `offerId` | `UUID!` | req | `—` |  |
| `termsDigest` | `String!` | req | `—` |  |

```graphql
mutation PrepareMarketplaceCheckout($acceptedTerms: Boolean!, $clientReference: UUID!, $expectedRevision: Int!, $offerId: UUID!, $termsDigest: String!) {
  prepareMarketplaceCheckout(
    acceptedTerms: $acceptedTerms
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    offerId: $offerId
    termsDigest: $termsDigest
  ) {
    ok
    auction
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

## publishBuyingRequest

`mutation` → `BuyingWriteResult` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `body` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `title` | `String!` | req | `—` |  |

```graphql
mutation PublishBuyingRequest($body: String!, $clientReference: UUID!, $title: String!) {
  publishBuyingRequest(
    body: $body
    clientReference: $clientReference
    title: $title
  ) {
    ok
    changed
    post {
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
    proposal {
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

## publishCreditMarketplaceAuction

`mutation` → `MarketplaceAuctionResult` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `acceptedTerms` | `Boolean!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `compensationLimit` | `String` | def | `"0"` |  |
| `creditPolicy` | `AuctionCreditPolicy!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `input` | `MarketplaceAuctionInput!` | req | `—` |  |
| `productId` | `UUID!` | req | `—` |  |

```graphql
mutation PublishCreditMarketplaceAuction($acceptedTerms: Boolean!, $clientReference: UUID!, $compensationLimit: String, $creditPolicy: AuctionCreditPolicy!, $expectedRevision: Int!, $input: MarketplaceAuctionInput!, $productId: UUID!) {
  publishCreditMarketplaceAuction(
    acceptedTerms: $acceptedTerms
    clientReference: $clientReference
    compensationLimit: $compensationLimit
    creditPolicy: $creditPolicy
    expectedRevision: $expectedRevision
    input: $input
    productId: $productId
  ) {
    ok
    auction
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

## publishMyAuctionPreview

`mutation` → `PublicationOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedPlanRevision` | `Int!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `planId` | `ID!` | req | `—` |  |
| `publicAccepted` | `Boolean!` | req | `—` |  |

```graphql
mutation PublishMyAuctionPreview($clientReference: UUID!, $expectedPlanRevision: Int!, $operationsConfirmed: Boolean!, $planId: ID!, $publicAccepted: Boolean!) {
  publishMyAuctionPreview(
    clientReference: $clientReference
    expectedPlanRevision: $expectedPlanRevision
    operationsConfirmed: $operationsConfirmed
    planId: $planId
    publicAccepted: $publicAccepted
  ) {
    ok
    changed
    publication {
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

## publishMyDemoAuctionPreview

`mutation` → `PublicationOperation` · resolver: `apps.auctions.preview_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedPlanRevision` | `Int!` | req | `—` |  |
| `planId` | `ID!` | req | `—` |  |
| `publicAccepted` | `Boolean!` | req | `—` |  |

```graphql
mutation PublishMyDemoAuctionPreview($clientReference: UUID!, $demoAccepted: Boolean!, $expectedPlanRevision: Int!, $planId: ID!, $publicAccepted: Boolean!) {
  publishMyDemoAuctionPreview(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedPlanRevision: $expectedPlanRevision
    planId: $planId
    publicAccepted: $publicAccepted
  ) {
    ok
    changed
    publication {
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

## publishMyStoreNews

`mutation` → `PublishStoreNewsResult` · resolver: `apps.notifications.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `body` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `title` | `String!` | req | `—` |  |

```graphql
mutation PublishMyStoreNews($body: String!, $clientReference: UUID!, $title: String!) {
  publishMyStoreNews(
    body: $body
    clientReference: $clientReference
    title: $title
  ) {
    ok
    changed
    news {
      published
      id
      title
      body
      createdAt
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

## reassignManagedProduct

`mutation` → `ManagementResult` · resolver: `apps.catalog.management_schema`.

Explicit platform-admin ownership transfer using a local UUID and revision.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `storeId` | `Int!` | req | `—` |  |

```graphql
mutation ReassignManagedProduct($expectedRevision: Int!, $id: UUID!, $storeId: Int!) {
  reassignManagedProduct(
    expectedRevision: $expectedRevision
    id: $id
    storeId: $storeId
  ) {
    ok
    product {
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

## reconcileMarketplaceCheckout

`mutation` → `MarketplaceAuctionResult` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `offerId` | `UUID!` | req | `—` |  |

```graphql
mutation ReconcileMarketplaceCheckout($offerId: UUID!) {
  reconcileMarketplaceCheckout(offerId: $offerId) {
    ok
    auction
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

## reconcileMarketplaceInventory

`mutation` → `MarketplaceAuctionResult` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `cancel` | `Boolean` | def | `false` |  |
| `id` | `UUID!` | req | `—` |  |

```graphql
mutation ReconcileMarketplaceInventory($cancel: Boolean, $id: UUID!) {
  reconcileMarketplaceInventory(cancel: $cancel, id: $id) {
    ok
    auction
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

## reconcileMyOrderPlacement

`mutation` → `PlaceOrderResult` · resolver: `apps.commerce.order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |

```graphql
mutation ReconcileMyOrderPlacement($clientReference: UUID!) {
  reconcileMyOrderPlacement(clientReference: $clientReference) {
    ok
    placement {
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

## recordAdminGradeSubmitMilestone

`mutation` → `GradeSubmitOperation` · resolver: `apps.grading.journey_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `cardReferences` | `[String!]` | opt | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `kind` | `String` | def | `"MILESTONE"` |  |
| `milestone` | `String!` | req | `—` |  |
| `occurredAt` | `DateTime!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `previewDigest` | `String!` | req | `—` |  |
| `publicMessage` | `String!` | req | `—` |  |
| `reason` | `String` | def | `""` |  |
| `scopeId` | `ID!` | req | `—` |  |
| `scopeKind` | `String!` | req | `—` |  |

```graphql
mutation RecordAdminGradeSubmitMilestone($cardReferences: [String!], $clientReference: UUID!, $evidenceReference: UUID!, $internalNote: String, $kind: String, $milestone: String!, $occurredAt: DateTime!, $operationsConfirmed: Boolean!, $previewDigest: String!, $publicMessage: String!, $reason: String, $scopeId: ID!, $scopeKind: String!) {
  recordAdminGradeSubmitMilestone(
    cardReferences: $cardReferences
    clientReference: $clientReference
    evidenceReference: $evidenceReference
    internalNote: $internalNote
    kind: $kind
    milestone: $milestone
    occurredAt: $occurredAt
    operationsConfirmed: $operationsConfirmed
    previewDigest: $previewDigest
    publicMessage: $publicMessage
    reason: $reason
    scopeId: $scopeId
    scopeKind: $scopeKind
  ) {
    ok
    recorded
    commandId
    affected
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

## recordDemoAuctionGuarantee

`mutation` → `MemberOperation` · resolver: `apps.auctions.simulation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `amount` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `participantId` | `UUID!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |

```graphql
mutation RecordDemoAuctionGuarantee($amount: String!, $clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $participantId: UUID!, $status: String!) {
  recordDemoAuctionGuarantee(
    amount: $amount
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    participantId: $participantId
    status: $status
  ) {
    ok
    changed
    participant {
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

## recordGradingReceipt

`mutation` → `ReceiptResult` · resolver: `apps.grading.receipt_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `input` | `IntakeReceiptInput!` | req | `—` |  |

```graphql
mutation RecordGradingReceipt($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $input: IntakeReceiptInput!) {
  recordGradingReceipt(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    input: $input
  ) {
    ok
    changed
    receipt {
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

## recordGradingReturnDispatch

`mutation` → `GradingReturnBatchResult` · resolver: `apps.grading.return_batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `carrier` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `dispatchedAt` | `DateTime!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `outboundBatchId` | `ID!` | req | `—` |  |
| `publicMessage` | `String!` | req | `—` |  |
| `trackingNumber` | `String!` | req | `—` |  |

```graphql
mutation RecordGradingReturnDispatch($carrier: String!, $clientReference: UUID!, $dispatchedAt: DateTime!, $evidenceReference: UUID!, $internalNote: String, $operationsConfirmed: Boolean!, $outboundBatchId: ID!, $publicMessage: String!, $trackingNumber: String!) {
  recordGradingReturnDispatch(
    carrier: $carrier
    clientReference: $clientReference
    dispatchedAt: $dispatchedAt
    evidenceReference: $evidenceReference
    internalNote: $internalNote
    operationsConfirmed: $operationsConfirmed
    outboundBatchId: $outboundBatchId
    publicMessage: $publicMessage
    trackingNumber: $trackingNumber
  ) {
    ok
    changed
    batch {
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

## recordMySellerOrderPreparation

`mutation` → `SellerOrderOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `carrier` | `String` | def | `""` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `evidenceReference` | `UUID` | opt | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `expectedSnapshotRevision` | `Int!` | req | `—` |  |
| `handoverReference` | `String` | def | `""` |  |
| `id` | `ID!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `message` | `String` | def | `""` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `shippingCurrency` | `String` | def | `""` |  |
| `shippingFee` | `Decimal` | opt | `—` |  |
| `status` | `String!` | req | `—` |  |
| `trackingNumber` | `String` | def | `""` |  |

```graphql
mutation RecordMySellerOrderPreparation($carrier: String, $clientReference: UUID!, $evidenceReference: UUID, $expectedRevision: Int!, $expectedSnapshotRevision: Int!, $handoverReference: String, $id: ID!, $internalNote: String, $message: String, $operationsConfirmed: Boolean!, $shippingCurrency: String, $shippingFee: Decimal, $status: String!, $trackingNumber: String) {
  recordMySellerOrderPreparation(
    carrier: $carrier
    clientReference: $clientReference
    evidenceReference: $evidenceReference
    expectedRevision: $expectedRevision
    expectedSnapshotRevision: $expectedSnapshotRevision
    handoverReference: $handoverReference
    id: $id
    internalNote: $internalNote
    message: $message
    operationsConfirmed: $operationsConfirmed
    shippingCurrency: $shippingCurrency
    shippingFee: $shippingFee
    status: $status
    trackingNumber: $trackingNumber
  ) {
    ok
    changed
    order {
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

## refreshMyOrder

`mutation` → `RefreshMyOrder` · resolver: `apps.commerce.order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
mutation RefreshMyOrder($id: ID!) {
  refreshMyOrder(id: $id) {
    ok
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

## refreshMyOrderCancellation

`mutation` → `CancellationResult` · resolver: `apps.commerce.cancellation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
mutation RefreshMyOrderCancellation($id: ID!) {
  refreshMyOrderCancellation(id: $id) {
    ok
    changed
    request {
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

## refreshMyOrderDelivery

`mutation` → `RefreshMyOrderDelivery` · resolver: `apps.commerce.delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
mutation RefreshMyOrderDelivery($id: ID!) {
  refreshMyOrderDelivery(id: $id) {
    ok
    delivery {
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

## refreshMyOrderPaymentOverview

`mutation` → `PaymentOverviewResult` · resolver: `apps.commerce.payment_overview_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |

```graphql
mutation RefreshMyOrderPaymentOverview($orderId: ID!) {
  refreshMyOrderPaymentOverview(orderId: $orderId) {
    ok
    overview {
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

## refreshMySellerCancellationOrder

`mutation` → `RefreshSellerCancellationOrder` · resolver: `apps.commerce.cancellation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `orderId` | `ID!` | req | `—` |  |
| `storeId` | `ID!` | req | `—` |  |

```graphql
mutation RefreshMySellerCancellationOrder($orderId: ID!, $storeId: ID!) {
  refreshMySellerCancellationOrder(orderId: $orderId, storeId: $storeId) {
    ok
    order {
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

## refreshMySellerOrder

`mutation` → `SellerOrderOperation` · resolver: `apps.commerce.seller_order_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
mutation RefreshMySellerOrder($id: ID!) {
  refreshMySellerOrder(id: $id) {
    ok
    changed
    order {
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

## refreshMySellerOrderRecord

`mutation` → `SellerOrderOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
mutation RefreshMySellerOrderRecord($id: ID!) {
  refreshMySellerOrderRecord(id: $id) {
    ok
    changed
    order {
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

## refundMyCanceledWalletOrder

`mutation` → `WalletPaymentResult` · resolver: `apps.commerce.wallet_payment_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `confirmed` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation RefundMyCanceledWalletOrder($clientReference: UUID!, $confirmed: Boolean!, $expectedRevision: Int!, $id: ID!) {
  refundMyCanceledWalletOrder(
    clientReference: $clientReference
    confirmed: $confirmed
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    recorded
    payment {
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

## register

`mutation` → `Result` · resolver: `apps.accounts.schema`.

Create an unverified CUSTOMER without signing in automatically.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `acceptPrivacy` | `Boolean!` | req | `—` |  |
| `acceptTerms` | `Boolean!` | req | `—` |  |
| `displayName` | `String!` | req | `—` |  |
| `email` | `String` | opt | `—` |  |
| `legalPublicationId` | `UUID!` | req | `—` |  |
| `password` | `String!` | req | `—` |  |
| `phoneNumber` | `String` | opt | `—` |  |
| `username` | `String!` | req | `—` |  |

```graphql
mutation Register($acceptPrivacy: Boolean!, $acceptTerms: Boolean!, $displayName: String!, $email: String, $legalPublicationId: UUID!, $password: String!, $phoneNumber: String, $username: String!) {
  register(
    acceptPrivacy: $acceptPrivacy
    acceptTerms: $acceptTerms
    displayName: $displayName
    email: $email
    legalPublicationId: $legalPublicationId
    password: $password
    phoneNumber: $phoneNumber
    username: $username
  ) {
    ok
    user {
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

## registerMyLocalAuctionParticipation

`mutation` → `MemberOperation` · resolver: `apps.auctions.simulation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `termsAccepted` | `Boolean!` | req | `—` |  |
| `termsDigest` | `String!` | req | `—` |  |

```graphql
mutation RegisterMyLocalAuctionParticipation($clientReference: UUID!, $demoAccepted: Boolean!, $id: UUID!, $termsAccepted: Boolean!, $termsDigest: String!) {
  registerMyLocalAuctionParticipation(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    id: $id
    termsAccepted: $termsAccepted
    termsDigest: $termsDigest
  ) {
    ok
    changed
    participant {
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

## releaseReviewedMarketplaceOffer

`mutation` → `MarketplaceAuctionResult` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `offerId` | `UUID!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |

```graphql
mutation ReleaseReviewedMarketplaceOffer($clientReference: UUID!, $expectedRevision: Int!, $id: UUID!, $offerId: UUID!, $reason: String!) {
  releaseReviewedMarketplaceOffer(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    offerId: $offerId
    reason: $reason
  ) {
    ok
    auction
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

## replyToMyStoreReview

`mutation` → `ReviewOperation` · resolver: `apps.catalog.review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `body` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation ReplyToMyStoreReview($body: String!, $clientReference: UUID!, $expectedRevision: Int!, $id: ID!) {
  replyToMyStoreReview(
    body: $body
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    changed
    review {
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

## reportBuyingRequest

`mutation` → `ViolationReportResult` · resolver: `apps.moderation.schema`.

Report an open, visible buying post; no arbitrary author ID input.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `details` | `String!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `requestId` | `ID!` | req | `—` |  |

```graphql
mutation ReportBuyingRequest($clientReference: UUID!, $details: String!, $reason: String!, $requestId: ID!) {
  reportBuyingRequest(
    clientReference: $clientReference
    details: $details
    reason: $reason
    requestId: $requestId
  ) {
    ok
    changed
    report {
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

## reportCommentAuthor

`mutation` → `ViolationReportResult` · resolver: `apps.moderation.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `commentId` | `ID!` | req | `—` |  |
| `details` | `String!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |

```graphql
mutation ReportCommentAuthor($clientReference: UUID!, $commentId: ID!, $details: String!, $reason: String!) {
  reportCommentAuthor(
    clientReference: $clientReference
    commentId: $commentId
    details: $details
    reason: $reason
  ) {
    ok
    changed
    report {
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

## reportGradingBatchProgress

`mutation` → `BatchResult` · resolver: `apps.grading.batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `observedAt` | `DateTime!` | req | `—` |  |
| `publicMessage` | `String!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |

```graphql
mutation ReportGradingBatchProgress($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $internalNote: String, $observedAt: DateTime!, $publicMessage: String!, $status: String!) {
  reportGradingBatchProgress(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    internalNote: $internalNote
    observedAt: $observedAt
    publicMessage: $publicMessage
    status: $status
  ) {
    ok
    changed
    batch {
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

## reportGradingReturnBatchProgress

`mutation` → `GradingReturnBatchResult` · resolver: `apps.grading.return_batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `location` | `String` | def | `""` |  |
| `observedAt` | `DateTime!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `publicMessage` | `String!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |

```graphql
mutation ReportGradingReturnBatchProgress($clientReference: UUID!, $evidenceReference: UUID!, $expectedRevision: Int!, $id: ID!, $internalNote: String, $location: String, $observedAt: DateTime!, $operationsConfirmed: Boolean!, $publicMessage: String!, $status: String!) {
  reportGradingReturnBatchProgress(
    clientReference: $clientReference
    evidenceReference: $evidenceReference
    expectedRevision: $expectedRevision
    id: $id
    internalNote: $internalNote
    location: $location
    observedAt: $observedAt
    operationsConfirmed: $operationsConfirmed
    publicMessage: $publicMessage
    status: $status
  ) {
    ok
    changed
    batch {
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

## reportMyGradingCertificate

`mutation` → `ViolationReportResult` · resolver: `apps.moderation.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `cardReference` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `details` | `String!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `resultId` | `ID!` | req | `—` |  |
| `shareCertificateDetails` | `Boolean!` | req | `—` |  |

```graphql
mutation ReportMyGradingCertificate($cardReference: String!, $clientReference: UUID!, $details: String!, $reason: String!, $resultId: ID!, $shareCertificateDetails: Boolean!) {
  reportMyGradingCertificate(
    cardReference: $cardReference
    clientReference: $clientReference
    details: $details
    reason: $reason
    resultId: $resultId
    shareCertificateDetails: $shareCertificateDetails
  ) {
    ok
    changed
    report {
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

## reportReceivedSellerProposal

`mutation` → `ViolationReportResult` · resolver: `apps.moderation.schema`.

The buying post owner explicitly shares one received private proposal.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `details` | `String!` | req | `—` |  |
| `proposalId` | `ID!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `shareProposalDetails` | `Boolean!` | req | `—` |  |

```graphql
mutation ReportReceivedSellerProposal($clientReference: UUID!, $details: String!, $proposalId: ID!, $reason: String!, $shareProposalDetails: Boolean!) {
  reportReceivedSellerProposal(
    clientReference: $clientReference
    details: $details
    proposalId: $proposalId
    reason: $reason
    shareProposalDetails: $shareProposalDetails
  ) {
    ok
    changed
    report {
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

## reportStoreOwner

`mutation` → `ViolationReportResult` · resolver: `apps.moderation.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `details` | `String!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `storeId` | `ID!` | req | `—` |  |

```graphql
mutation ReportStoreOwner($clientReference: UUID!, $details: String!, $reason: String!, $storeId: ID!) {
  reportStoreOwner(
    clientReference: $clientReference
    details: $details
    reason: $reason
    storeId: $storeId
  ) {
    ok
    changed
    report {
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

## requestEmailVerification

`mutation` → `Result` · resolver: `apps.accounts.schema`.

Send email proof to the authenticated account's registered address.

No arguments.

```graphql
mutation RequestEmailVerification {
  requestEmailVerification {
    ok
    user {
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

## requestMyDemoGradingReturn

`mutation` → `ReturnOperation` · resolver: `apps.grading.return_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `addressId` | `ID!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `confirmAddress` | `Boolean!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedSubmissionRevision` | `Int!` | req | `—` |  |
| `submissionId` | `ID!` | req | `—` |  |

```graphql
mutation RequestMyDemoGradingReturn($addressId: ID!, $clientReference: UUID!, $confirmAddress: Boolean!, $demoAccepted: Boolean!, $expectedSubmissionRevision: Int!, $submissionId: ID!) {
  requestMyDemoGradingReturn(
    addressId: $addressId
    clientReference: $clientReference
    confirmAddress: $confirmAddress
    demoAccepted: $demoAccepted
    expectedSubmissionRevision: $expectedSubmissionRevision
    submissionId: $submissionId
  ) {
    ok
    changed
    request {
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

## requestMyDemoPhoneVerification

`mutation` → `PhoneDemoOperation` · resolver: `apps.accounts.phone_demo_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |

```graphql
mutation RequestMyDemoPhoneVerification($clientReference: UUID!, $demoAccepted: Boolean!) {
  requestMyDemoPhoneVerification(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
  ) {
    ok
    changed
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

## requestMyFuzcakePickup

`mutation` → `FuzcakeDeliveryResult` · resolver: `apps.commerce.fuzcake_delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `entitlementId` | `ID!` | req | `—` |  |
| `expectedAddressUpdatedAt` | `DateTime!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `expectedSnapshotRevision` | `Int!` | req | `—` |  |
| `pickupAddressId` | `Int!` | req | `—` |  |

```graphql
mutation RequestMyFuzcakePickup($clientReference: UUID!, $entitlementId: ID!, $expectedAddressUpdatedAt: DateTime!, $expectedRevision: Int!, $expectedSnapshotRevision: Int!, $pickupAddressId: Int!) {
  requestMyFuzcakePickup(
    clientReference: $clientReference
    entitlementId: $entitlementId
    expectedAddressUpdatedAt: $expectedAddressUpdatedAt
    expectedRevision: $expectedRevision
    expectedSnapshotRevision: $expectedSnapshotRevision
    pickupAddressId: $pickupAddressId
  ) {
    ok
    recorded
    delivery {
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

## requestMyGradingListing

`mutation` → `ListingOperation` · resolver: `apps.grading.listing_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `cardReference` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `condition` | `String!` | req | `—` |  |
| `currency` | `String!` | req | `—` |  |
| `expectedSubmissionRevision` | `Int!` | req | `—` |  |
| `language` | `String!` | req | `—` |  |
| `offerDigest` | `String!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `price` | `String!` | req | `—` |  |
| `sellerNote` | `String` | def | `""` |  |
| `submissionId` | `ID!` | req | `—` |  |
| `title` | `String` | def | `""` |  |

```graphql
mutation RequestMyGradingListing($cardReference: String!, $clientReference: UUID!, $condition: String!, $currency: String!, $expectedSubmissionRevision: Int!, $language: String!, $offerDigest: String!, $operationsConfirmed: Boolean!, $price: String!, $sellerNote: String, $submissionId: ID!, $title: String) {
  requestMyGradingListing(
    cardReference: $cardReference
    clientReference: $clientReference
    condition: $condition
    currency: $currency
    expectedSubmissionRevision: $expectedSubmissionRevision
    language: $language
    offerDigest: $offerDigest
    operationsConfirmed: $operationsConfirmed
    price: $price
    sellerNote: $sellerNote
    submissionId: $submissionId
    title: $title
  ) {
    ok
    changed
    request {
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

## requestMyGradingReturn

`mutation` → `ReturnOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `addressId` | `ID!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `confirmAddress` | `Boolean!` | req | `—` |  |
| `expectedSubmissionRevision` | `Int!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `submissionId` | `ID!` | req | `—` |  |

```graphql
mutation RequestMyGradingReturn($addressId: ID!, $clientReference: UUID!, $confirmAddress: Boolean!, $expectedSubmissionRevision: Int!, $operationsConfirmed: Boolean!, $submissionId: ID!) {
  requestMyGradingReturn(
    addressId: $addressId
    clientReference: $clientReference
    confirmAddress: $confirmAddress
    expectedSubmissionRevision: $expectedSubmissionRevision
    operationsConfirmed: $operationsConfirmed
    submissionId: $submissionId
  ) {
    ok
    changed
    request {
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

## requestMyOrderCancellation

`mutation` → `CancellationResult` · resolver: `apps.commerce.cancellation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `counterpartyMessage` | `String` | def | `""` |  |
| `expectedOrderUpdatedAt` | `DateTime!` | req | `—` |  |
| `message` | `String` | def | `""` |  |
| `orderId` | `ID!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `shareWithCounterparties` | `Boolean` | def | `false` |  |

```graphql
mutation RequestMyOrderCancellation($clientReference: UUID!, $counterpartyMessage: String, $expectedOrderUpdatedAt: DateTime!, $message: String, $orderId: ID!, $reason: String!, $shareWithCounterparties: Boolean) {
  requestMyOrderCancellation(
    clientReference: $clientReference
    counterpartyMessage: $counterpartyMessage
    expectedOrderUpdatedAt: $expectedOrderUpdatedAt
    message: $message
    orderId: $orderId
    reason: $reason
    shareWithCounterparties: $shareWithCounterparties
  ) {
    ok
    changed
    request {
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

## requestMySellerCarrierChange

`mutation` → `CarrierChangeResult` · resolver: `apps.commerce.carrier_change_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `entitlementId` | `ID!` | req | `—` |  |
| `expectedDeliveryRevision` | `Int!` | req | `—` |  |
| `expectedOptionRevision` | `Int!` | req | `—` |  |
| `optionId` | `ID!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |

```graphql
mutation RequestMySellerCarrierChange($clientReference: UUID!, $entitlementId: ID!, $expectedDeliveryRevision: Int!, $expectedOptionRevision: Int!, $optionId: ID!, $reason: String!) {
  requestMySellerCarrierChange(
    clientReference: $clientReference
    entitlementId: $entitlementId
    expectedDeliveryRevision: $expectedDeliveryRevision
    expectedOptionRevision: $expectedOptionRevision
    optionId: $optionId
    reason: $reason
  ) {
    ok
    recorded
    change {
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

## requestMySellerOrderCancellation

`mutation` → `CancellationResult` · resolver: `apps.commerce.cancellation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `counterpartyMessage` | `String` | def | `""` |  |
| `expectedOrderUpdatedAt` | `DateTime!` | req | `—` |  |
| `message` | `String` | def | `""` |  |
| `orderId` | `ID!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `shareWithCounterparties` | `Boolean` | def | `false` |  |
| `storeId` | `ID!` | req | `—` |  |

```graphql
mutation RequestMySellerOrderCancellation($clientReference: UUID!, $counterpartyMessage: String, $expectedOrderUpdatedAt: DateTime!, $message: String, $orderId: ID!, $reason: String!, $shareWithCounterparties: Boolean, $storeId: ID!) {
  requestMySellerOrderCancellation(
    clientReference: $clientReference
    counterpartyMessage: $counterpartyMessage
    expectedOrderUpdatedAt: $expectedOrderUpdatedAt
    message: $message
    orderId: $orderId
    reason: $reason
    shareWithCounterparties: $shareWithCounterparties
    storeId: $storeId
  ) {
    ok
    changed
    request {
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

## requestMySimulatedBidWithdrawal

`mutation` → `WithdrawalOperation` · resolver: `apps.auctions.withdrawal_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `bidId` | `ID!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `details` | `String!` | req | `—` |  |
| `evidenceReference` | `UUID` | opt | `—` |  |
| `expectedSessionRevision` | `Int!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |

```graphql
mutation RequestMySimulatedBidWithdrawal($bidId: ID!, $clientReference: UUID!, $demoAccepted: Boolean!, $details: String!, $evidenceReference: UUID, $expectedSessionRevision: Int!, $reason: String!) {
  requestMySimulatedBidWithdrawal(
    bidId: $bidId
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    details: $details
    evidenceReference: $evidenceReference
    expectedSessionRevision: $expectedSessionRevision
    reason: $reason
  ) {
    ok
    changed
    request {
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

## requestMyStorageExtension

`mutation` → `HoldingOperation` · resolver: `apps.warehouse.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `acceptedFee` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `days` | `Int!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation RequestMyStorageExtension($acceptedFee: String!, $clientReference: UUID!, $days: Int!, $expectedRevision: Int!, $id: ID!, $operationsConfirmed: Boolean!) {
  requestMyStorageExtension(
    acceptedFee: $acceptedFee
    clientReference: $clientReference
    days: $days
    expectedRevision: $expectedRevision
    id: $id
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    holding {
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

## requestMyStorageHolding

`mutation` → `HoldingOperation` · resolver: `apps.warehouse.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedSubmissionRevision` | `Int!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `submissionId` | `ID!` | req | `—` |  |
| `termsDigest` | `String!` | req | `—` |  |

```graphql
mutation RequestMyStorageHolding($clientReference: UUID!, $expectedSubmissionRevision: Int!, $operationsConfirmed: Boolean!, $submissionId: ID!, $termsDigest: String!) {
  requestMyStorageHolding(
    clientReference: $clientReference
    expectedSubmissionRevision: $expectedSubmissionRevision
    operationsConfirmed: $operationsConfirmed
    submissionId: $submissionId
    termsDigest: $termsDigest
  ) {
    ok
    changed
    holding {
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

## requestPasswordRecovery

`mutation` → `Result` · resolver: `apps.accounts.schema`.

Accept an email address without exposing account existence.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `email` | `String!` | req | `—` |  |

```graphql
mutation RequestPasswordRecovery($email: String!) {
  requestPasswordRecovery(email: $email) {
    ok
    user {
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

## requestSignInEmailVerification

`mutation` → `Result` · resolver: `apps.accounts.schema`.

Send a mailbox proof after checking credentials, without a login session.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `identifier` | `String!` | req | `—` |  |
| `password` | `String!` | req | `—` |  |

```graphql
mutation RequestSignInEmailVerification($identifier: String!, $password: String!) {
  requestSignInEmailVerification(identifier: $identifier, password: $password) {
    ok
    user {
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

## resetPassword

`mutation` → `Result` · resolver: `apps.accounts.schema`.

Set a validated password using an unexpired recovery proof.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `newPassword` | `String!` | req | `—` |  |
| `token` | `String!` | req | `—` |  |

```graphql
mutation ResetPassword($newPassword: String!, $token: String!) {
  resetPassword(newPassword: $newPassword, token: $token) {
    ok
    user {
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

## respondMyCarrierChange

`mutation` → `CarrierChangeResult` · resolver: `apps.commerce.carrier_change_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `accept` | `Boolean!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation RespondMyCarrierChange($accept: Boolean!, $clientReference: UUID!, $expectedRevision: Int!, $id: ID!) {
  respondMyCarrierChange(
    accept: $accept
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    recorded
    change {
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

## respondMyProductReview

`mutation` → `ProductReviewResult` · resolver: `apps.catalog.product_review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `body` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation RespondMyProductReview($body: String!, $clientReference: UUID!, $expectedRevision: Int!, $id: ID!) {
  respondMyProductReview(
    body: $body
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    recorded
    review {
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

## resubmitMyIdentity

`mutation` → `IdentityOperation` · resolver: `apps.accounts.identity_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `country` | `String!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `legalName` | `String!` | req | `—` |  |

```graphql
mutation ResubmitMyIdentity($clientReference: UUID!, $country: String!, $evidenceReference: UUID!, $expectedRevision: Int!, $id: UUID!, $legalName: String!) {
  resubmitMyIdentity(
    clientReference: $clientReference
    country: $country
    evidenceReference: $evidenceReference
    expectedRevision: $expectedRevision
    id: $id
    legalName: $legalName
  ) {
    ok
    changed
    submission {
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

## reviewAuctionPlan

`mutation` → `PlanOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `decision` | `String!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `message` | `String!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation ReviewAuctionPlan($clientReference: UUID!, $decision: String!, $expectedRevision: Int!, $id: ID!, $message: String!, $operationsConfirmed: Boolean!) {
  reviewAuctionPlan(
    clientReference: $clientReference
    decision: $decision
    expectedRevision: $expectedRevision
    id: $id
    message: $message
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    plan {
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

## reviewDemoAuctionPlan

`mutation` → `PlanOperation` · resolver: `apps.auctions.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `decision` | `String!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `message` | `String!` | req | `—` |  |

```graphql
mutation ReviewDemoAuctionPlan($clientReference: UUID!, $decision: String!, $demoAccepted: Boolean!, $expectedRevision: Int!, $id: ID!, $message: String!) {
  reviewDemoAuctionPlan(
    clientReference: $clientReference
    decision: $decision
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    id: $id
    message: $message
  ) {
    ok
    changed
    plan {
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

## reviewGradingCase

`mutation` → `AdminGradingCaseResult` · resolver: `apps.grading.case_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `internalNote` | `String` | def | `""` |  |
| `message` | `String!` | req | `—` |  |
| `nextUpdateAt` | `DateTime` | opt | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |

```graphql
mutation ReviewGradingCase($expectedRevision: Int!, $id: ID!, $internalNote: String, $message: String!, $nextUpdateAt: DateTime, $reason: String!, $status: String!) {
  reviewGradingCase(
    expectedRevision: $expectedRevision
    id: $id
    internalNote: $internalNote
    message: $message
    nextUpdateAt: $nextUpdateAt
    reason: $reason
    status: $status
  ) {
    ok
    changed
    case {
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

## reviewGradingSubmission

`mutation` → `AdminSubmissionResult` · resolver: `apps.grading.submission_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `message` | `String` | def | `""` |  |
| `reason` | `String!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |

```graphql
mutation ReviewGradingSubmission($expectedRevision: Int!, $id: ID!, $message: String, $reason: String!, $status: String!) {
  reviewGradingSubmission(
    expectedRevision: $expectedRevision
    id: $id
    message: $message
    reason: $reason
    status: $status
  ) {
    ok
    changed
    submission {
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

## reviewIdentitySubmission

`mutation` → `IdentityOperation` · resolver: `apps.accounts.identity_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `decision` | `String!` | req | `—` |  |
| `evidenceChecked` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `message` | `String!` | req | `—` |  |

```graphql
mutation ReviewIdentitySubmission($clientReference: UUID!, $decision: String!, $evidenceChecked: Boolean!, $expectedRevision: Int!, $id: UUID!, $message: String!) {
  reviewIdentitySubmission(
    clientReference: $clientReference
    decision: $decision
    evidenceChecked: $evidenceChecked
    expectedRevision: $expectedRevision
    id: $id
    message: $message
  ) {
    ok
    changed
    submission {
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

## reviewMarketplaceOffer

`mutation` → `MarketplaceAuctionResult` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `action` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `compensationAmount` | `String` | def | `"0"` |  |
| `evidenceIds` | `[ID!]!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `offerId` | `UUID!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `verified` | `Boolean!` | req | `—` |  |

```graphql
mutation ReviewMarketplaceOffer($action: String!, $clientReference: UUID!, $compensationAmount: String, $evidenceIds: [ID!]!, $expectedRevision: Int!, $offerId: UUID!, $reason: String!, $verified: Boolean!) {
  reviewMarketplaceOffer(
    action: $action
    clientReference: $clientReference
    compensationAmount: $compensationAmount
    evidenceIds: $evidenceIds
    expectedRevision: $expectedRevision
    offerId: $offerId
    reason: $reason
    verified: $verified
  ) {
    ok
    auction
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

## reviewSellerApplication

`mutation` → `Result` · resolver: `apps.stores.schema`.

Approve, reject or request additional evidence; self-review is forbidden.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `decision` | `String!` | req | `—` |  |
| `id` | `Int!` | req | `—` |  |
| `reason` | `String` | def | `""` |  |

```graphql
mutation ReviewSellerApplication($decision: String!, $id: Int!, $reason: String) {
  reviewSellerApplication(decision: $decision, id: $id, reason: $reason) {
    ok
    user {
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

## reviewSellerApplicationVersion

`mutation` → `SellerApplicationVersionResult` · resolver: `apps.stores.onboarding_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `decision` | `String!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |

```graphql
mutation ReviewSellerApplicationVersion($clientReference: UUID!, $decision: String!, $expectedRevision: Int!, $id: ID!, $reason: String!) {
  reviewSellerApplicationVersion(
    clientReference: $clientReference
    decision: $decision
    expectedRevision: $expectedRevision
    id: $id
    reason: $reason
  ) {
    ok
    changed
    application {
      id
      status
      revision
      submissionVersion
      updatedAt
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

## reviewSimulatedBidWithdrawal

`mutation` → `AdminWithdrawalOperation` · resolver: `apps.auctions.withdrawal_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `decision` | `String!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `expectedSessionRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `message` | `String!` | req | `—` |  |
| `policyChecked` | `Boolean!` | req | `—` |  |

```graphql
mutation ReviewSimulatedBidWithdrawal($clientReference: UUID!, $decision: String!, $demoAccepted: Boolean!, $expectedRevision: Int!, $expectedSessionRevision: Int!, $id: UUID!, $message: String!, $policyChecked: Boolean!) {
  reviewSimulatedBidWithdrawal(
    clientReference: $clientReference
    decision: $decision
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    expectedSessionRevision: $expectedSessionRevision
    id: $id
    message: $message
    policyChecked: $policyChecked
  ) {
    ok
    changed
    request {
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

## reviewViolationReport

`mutation` → `ViolationReportResult` · resolver: `apps.moderation.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |

```graphql
mutation ReviewViolationReport($expectedRevision: Int!, $id: ID!, $reason: String!, $status: String!) {
  reviewViolationReport(
    expectedRevision: $expectedRevision
    id: $id
    reason: $reason
    status: $status
  ) {
    ok
    changed
    report {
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

## saveAddress

`mutation` → `Result` · resolver: `apps.accounts.address_schema`.

Create without id, or patch a private entry when id is supplied.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedUpdatedAt` | `DateTime` | opt | `—` |  |
| `id` | `Int` | opt | `—` |  |
| `input` | `AddressInput!` | req | `—` |  |

```graphql
mutation SaveAddress($expectedUpdatedAt: DateTime, $id: Int, $input: AddressInput!) {
  saveAddress(expectedUpdatedAt: $expectedUpdatedAt, id: $id, input: $input) {
    ok
    user {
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

## saveGradingPackage

`mutation` → `SaveGradingPackage` · resolver: `apps.grading.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `code` | `String!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `input` | `GradingPackageInput!` | req | `—` |  |

```graphql
mutation SaveGradingPackage($code: String!, $expectedRevision: Int!, $input: GradingPackageInput!) {
  saveGradingPackage(
    code: $code
    expectedRevision: $expectedRevision
    input: $input
  ) {
    ok
    changed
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

## saveManagedProduct

`mutation` → `ManagementResult` · resolver: `apps.catalog.management_schema`.

Save a draft/patch without claiming the upstream synchronization succeeded.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int` | opt | `—` |  |
| `id` | `UUID` | opt | `—` |  |
| `input` | `ProductInput!` | req | `—` |  |
| `storeId` | `Int` | opt | `—` |  |

```graphql
mutation SaveManagedProduct($expectedRevision: Int, $id: UUID, $input: ProductInput!, $storeId: Int) {
  saveManagedProduct(
    expectedRevision: $expectedRevision
    id: $id
    input: $input
    storeId: $storeId
  ) {
    ok
    product {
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

## saveMyDeliveryOption

`mutation` → `Result` · resolver: `apps.commerce.seller_delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `code` | `String!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `input` | `SellerDeliveryInput!` | req | `—` |  |

```graphql
mutation SaveMyDeliveryOption($code: String!, $expectedRevision: Int!, $input: SellerDeliveryInput!) {
  saveMyDeliveryOption(
    code: $code
    expectedRevision: $expectedRevision
    input: $input
  ) {
    ok
    user {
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

## saveMyStore

`mutation` → `Result` · resolver: `apps.stores.browsing`.

Owner-only profile command.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `input` | `StoreInput!` | req | `—` |  |

```graphql
mutation SaveMyStore($input: StoreInput!) {
  saveMyStore(input: $input) {
    ok
    user {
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

## selectMyCheckoutDelivery

`mutation` → `CheckoutResult` · resolver: `apps.commerce.checkout_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `auctionOfferId` | `UUID` | opt | `—` |  |
| `expectedUpdatedAt` | `DateTime!` | req | `—` |  |
| `optionId` | `ID!` | req | `—` |  |

```graphql
mutation SelectMyCheckoutDelivery($auctionOfferId: UUID, $expectedUpdatedAt: DateTime!, $optionId: ID!) {
  selectMyCheckoutDelivery(
    auctionOfferId: $auctionOfferId
    expectedUpdatedAt: $expectedUpdatedAt
    optionId: $optionId
  ) {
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

## selectMySellerDelivery

`mutation` → `Result` · resolver: `apps.commerce.seller_delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `auctionOfferId` | `UUID` | opt | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `optionId` | `ID!` | req | `—` |  |

```graphql
mutation SelectMySellerDelivery($auctionOfferId: UUID, $expectedRevision: Int!, $optionId: ID!) {
  selectMySellerDelivery(
    auctionOfferId: $auctionOfferId
    expectedRevision: $expectedRevision
    optionId: $optionId
  ) {
    ok
    user {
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

## sendMyDirectMessage

`mutation` → `DirectResult` · resolver: `apps.conversations.direct_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `accountScope` | `String!` | req | `—` |  |
| `attachmentIds` | `[UUID!]` | opt | `—` |  |
| `body` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `replyToId` | `ID` | opt | `—` |  |

```graphql
mutation SendMyDirectMessage($accountScope: String!, $attachmentIds: [UUID!], $body: String!, $clientReference: UUID!, $id: UUID!, $replyToId: ID) {
  sendMyDirectMessage(
    accountScope: $accountScope
    attachmentIds: $attachmentIds
    body: $body
    clientReference: $clientReference
    id: $id
    replyToId: $replyToId
  ) {
    ok
    recorded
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

## setAccountActive

`mutation` → `SetAccountActive` · resolver: `apps.accounts.administration`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `active` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |

```graphql
mutation SetAccountActive($active: Boolean!, $expectedRevision: Int!, $id: ID!, $reason: String!) {
  setAccountActive(
    active: $active
    expectedRevision: $expectedRevision
    id: $id
    reason: $reason
  ) {
    ok
    changed
    account {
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

## setCartLine

`mutation` → `CartResult` · resolver: `apps.commerce.schema`.

Add, update or remove a line with an absolute quantity; zero removes.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedOwnerScope` | `String` | opt | `—` |  |
| `expectedUpdatedAt` | `DateTime` | opt | `—` |  |
| `quantity` | `Int!` | req | `—` |  |
| `variantId` | `ID!` | req | `—` |  |

```graphql
mutation SetCartLine($expectedOwnerScope: String, $expectedUpdatedAt: DateTime, $quantity: Int!, $variantId: ID!) {
  setCartLine(
    expectedOwnerScope: $expectedOwnerScope
    expectedUpdatedAt: $expectedUpdatedAt
    quantity: $quantity
    variantId: $variantId
  ) {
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

## setDefaultAddress

`mutation` → `Result` · resolver: `apps.accounts.address_schema`.

Select an owned default; never replace a checkout or historical snapshot.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedUpdatedAt` | `DateTime` | opt | `—` |  |
| `id` | `Int!` | req | `—` |  |

```graphql
mutation SetDefaultAddress($expectedUpdatedAt: DateTime, $id: Int!) {
  setDefaultAddress(expectedUpdatedAt: $expectedUpdatedAt, id: $id) {
    ok
    user {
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

## setFavorite

`mutation` → `Result` · resolver: `apps.catalog.favorites`.

Set desired bookmark state; expected errors use the common Result payload.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `productId` | `ID!` | req | `—` |  |
| `saved` | `Boolean!` | req | `—` |  |

```graphql
mutation SetFavorite($productId: ID!, $saved: Boolean!) {
  setFavorite(productId: $productId, saved: $saved) {
    ok
    user {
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

## setManagedStock

`mutation` → `ManagementResult` · resolver: `apps.catalog.management_schema`.

Owner-scoped absolute quantity in an allowlisted shared warehouse.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `quantity` | `Int!` | req | `—` |  |
| `warehouseId` | `ID!` | req | `—` |  |

```graphql
mutation SetManagedStock($expectedRevision: Int!, $id: UUID!, $quantity: Int!, $warehouseId: ID!) {
  setManagedStock(
    expectedRevision: $expectedRevision
    id: $id
    quantity: $quantity
    warehouseId: $warehouseId
  ) {
    ok
    product {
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

## setMyCheckoutAddress

`mutation` → `CheckoutResult` · resolver: `apps.commerce.checkout_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `addressId` | `ID!` | req | `—` |  |
| `auctionOfferId` | `UUID` | opt | `—` |  |
| `expectedUpdatedAt` | `DateTime!` | req | `—` |  |
| `firstName` | `String!` | req | `—` |  |
| `kind` | `String!` | req | `—` |  |
| `lastName` | `String!` | req | `—` |  |

```graphql
mutation SetMyCheckoutAddress($addressId: ID!, $auctionOfferId: UUID, $expectedUpdatedAt: DateTime!, $firstName: String!, $kind: String!, $lastName: String!) {
  setMyCheckoutAddress(
    addressId: $addressId
    auctionOfferId: $auctionOfferId
    expectedUpdatedAt: $expectedUpdatedAt
    firstName: $firstName
    kind: $kind
    lastName: $lastName
  ) {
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

## setMyCheckoutEmail

`mutation` → `CheckoutResult` · resolver: `apps.commerce.checkout_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `auctionOfferId` | `UUID` | opt | `—` |  |
| `email` | `String!` | req | `—` |  |
| `expectedUpdatedAt` | `DateTime!` | req | `—` |  |

```graphql
mutation SetMyCheckoutEmail($auctionOfferId: UUID, $email: String!, $expectedUpdatedAt: DateTime!) {
  setMyCheckoutEmail(
    auctionOfferId: $auctionOfferId
    email: $email
    expectedUpdatedAt: $expectedUpdatedAt
  ) {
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

## setMyConversationState

`mutation` → `DirectResult` · resolver: `apps.conversations.direct_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `accountScope` | `String!` | req | `—` |  |
| `action` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int` | opt | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `throughMessageId` | `ID` | opt | `—` |  |

```graphql
mutation SetMyConversationState($accountScope: String!, $action: String!, $clientReference: UUID!, $expectedRevision: Int, $id: UUID!, $throughMessageId: ID) {
  setMyConversationState(
    accountScope: $accountScope
    action: $action
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    throughMessageId: $throughMessageId
  ) {
    ok
    recorded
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

## setMyStoreAvailability

`mutation` → `StoreStatusResult` · resolver: `apps.stores.status_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `active` | `Boolean!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |

```graphql
mutation SetMyStoreAvailability($active: Boolean!, $clientReference: UUID!, $expectedRevision: Int!) {
  setMyStoreAvailability(
    active: $active
    clientReference: $clientReference
    expectedRevision: $expectedRevision
  ) {
    ok
    changed
    status {
      id
      active
      suspended
      revision
      locallyAvailable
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

## setNotificationPreference

`mutation` → `Result` · resolver: `apps.notifications.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `category` | `String!` | req | `—` |  |
| `enabled` | `Boolean!` | req | `—` |  |

```graphql
mutation SetNotificationPreference($category: String!, $enabled: Boolean!) {
  setNotificationPreference(category: $category, enabled: $enabled) {
    ok
    user {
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

## setNotificationSubscription

`mutation` → `Result` · resolver: `apps.notifications.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `followed` | `Boolean!` | req | `—` |  |
| `kind` | `SubscriptionKind!` | req | `—` |  |
| `objectId` | `ID!` | req | `—` |  |

```graphql
mutation SetNotificationSubscription($followed: Boolean!, $kind: SubscriptionKind!, $objectId: ID!) {
  setNotificationSubscription(
    followed: $followed
    kind: $kind
    objectId: $objectId
  ) {
    ok
    user {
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

## setStoreModerationStatus

`mutation` → `StoreStatusResult` · resolver: `apps.stores.status_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `storeId` | `ID!` | req | `—` |  |
| `suspended` | `Boolean!` | req | `—` |  |

```graphql
mutation SetStoreModerationStatus($clientReference: UUID!, $expectedRevision: Int!, $reason: String!, $storeId: ID!, $suspended: Boolean!) {
  setStoreModerationStatus(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    reason: $reason
    storeId: $storeId
    suspended: $suspended
  ) {
    ok
    changed
    status {
      id
      active
      suspended
      revision
      locallyAvailable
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

## setStoreSuspended

`mutation` → `Result` · resolver: `apps.stores.browsing`.

Moderate a store separately from its owner's active toggle.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `Int!` | req | `—` |  |
| `suspended` | `Boolean!` | req | `—` |  |

```graphql
mutation SetStoreSuspended($id: Int!, $suspended: Boolean!) {
  setStoreSuspended(id: $id, suspended: $suspended) {
    ok
    user {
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

## settleAdminWalletOrder

`mutation` → `WalletPaymentResult` · resolver: `apps.commerce.wallet_payment_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `action` | `String!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation SettleAdminWalletOrder($action: String!, $clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $operationsConfirmed: Boolean!) {
  settleAdminWalletOrder(
    action: $action
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    recorded
    payment {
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

## startMyVnpaySandboxPayment

`mutation` → `StartVnpaySandboxPayment` · resolver: `apps.commerce.sandbox_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedOrderUpdatedAt` | `DateTime!` | req | `—` |  |
| `orderId` | `ID!` | req | `—` |  |

```graphql
mutation StartMyVnpaySandboxPayment($clientReference: UUID!, $demoAccepted: Boolean!, $expectedOrderUpdatedAt: DateTime!, $orderId: ID!) {
  startMyVnpaySandboxPayment(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedOrderUpdatedAt: $expectedOrderUpdatedAt
    orderId: $orderId
  ) {
    ok
    changed
    payment {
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

## submitAdminFuzcakeGrading

`mutation` → `GradeSubmitOperation` · resolver: `apps.grading.journey_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `acceptedTerms` | `Boolean!` | req | `—` |  |
| `cards` | `[SubmissionCardInput!]!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedPackageRevision` | `Int!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `ownerId` | `ID!` | req | `—` |  |
| `packageCode` | `String!` | req | `—` |  |
| `termsVersion` | `String!` | req | `—` |  |

```graphql
mutation SubmitAdminFuzcakeGrading($acceptedTerms: Boolean!, $cards: [SubmissionCardInput!]!, $clientReference: UUID!, $expectedPackageRevision: Int!, $operationsConfirmed: Boolean!, $ownerId: ID!, $packageCode: String!, $termsVersion: String!) {
  submitAdminFuzcakeGrading(
    acceptedTerms: $acceptedTerms
    cards: $cards
    clientReference: $clientReference
    expectedPackageRevision: $expectedPackageRevision
    operationsConfirmed: $operationsConfirmed
    ownerId: $ownerId
    packageCode: $packageCode
    termsVersion: $termsVersion
  ) {
    ok
    recorded
    commandId
    affected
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

## submitBuyingProposal

`mutation` → `BuyingWriteResult` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `body` | `String!` | req | `—` |  |
| `requestId` | `ID!` | req | `—` |  |

```graphql
mutation SubmitBuyingProposal($body: String!, $requestId: ID!) {
  submitBuyingProposal(body: $body, requestId: $requestId) {
    ok
    changed
    post {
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
    proposal {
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

## submitMarketplaceOfferEvidence

`mutation` → `MarketplaceAuctionResult` · resolver: `apps.auctions.marketplace_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `offerId` | `UUID!` | req | `—` |  |
| `statement` | `String!` | req | `—` |  |

```graphql
mutation SubmitMarketplaceOfferEvidence($clientReference: UUID!, $offerId: UUID!, $statement: String!) {
  submitMarketplaceOfferEvidence(
    clientReference: $clientReference
    offerId: $offerId
    statement: $statement
  ) {
    ok
    auction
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

## submitMyAuctionPlan

`mutation` → `PlanOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation SubmitMyAuctionPlan($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $operationsConfirmed: Boolean!) {
  submitMyAuctionPlan(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    plan {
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

## submitMyDemoAuctionPlan

`mutation` → `PlanOperation` · resolver: `apps.auctions.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation SubmitMyDemoAuctionPlan($clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $id: ID!) {
  submitMyDemoAuctionPlan(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    changed
    plan {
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

## submitMyGradingSubmission

`mutation` → `SubmissionResult` · resolver: `apps.grading.submission_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `acceptedTerms` | `Boolean!` | req | `—` |  |
| `cards` | `[SubmissionCardInput!]!` | req | `—` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedPackageRevision` | `Int!` | req | `—` |  |
| `packageCode` | `String!` | req | `—` |  |
| `termsVersion` | `String!` | req | `—` |  |

```graphql
mutation SubmitMyGradingSubmission($acceptedTerms: Boolean!, $cards: [SubmissionCardInput!]!, $clientReference: UUID!, $expectedPackageRevision: Int!, $packageCode: String!, $termsVersion: String!) {
  submitMyGradingSubmission(
    acceptedTerms: $acceptedTerms
    cards: $cards
    clientReference: $clientReference
    expectedPackageRevision: $expectedPackageRevision
    packageCode: $packageCode
    termsVersion: $termsVersion
  ) {
    ok
    changed
    submission {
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

## submitMyIdentity

`mutation` → `IdentityOperation` · resolver: `apps.accounts.identity_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `consent` | `Boolean!` | req | `—` |  |
| `country` | `String!` | req | `—` |  |
| `evidenceReference` | `UUID!` | req | `—` |  |
| `legalName` | `String!` | req | `—` |  |

```graphql
mutation SubmitMyIdentity($clientReference: UUID!, $consent: Boolean!, $country: String!, $evidenceReference: UUID!, $legalName: String!) {
  submitMyIdentity(
    clientReference: $clientReference
    consent: $consent
    country: $country
    evidenceReference: $evidenceReference
    legalName: $legalName
  ) {
    ok
    changed
    submission {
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

## submitSellerApplication

`mutation` → `Result` · resolver: `apps.stores.schema`.

Send an application for human identity review.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `input` | `SellerInput!` | req | `—` |  |

```graphql
mutation SubmitSellerApplication($input: SellerInput!) {
  submitSellerApplication(input: $input) {
    ok
    user {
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

## submitSellerApplicationVersion

`mutation` → `SellerApplicationVersionResult` · resolver: `apps.stores.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `input` | `SellerInput!` | req | `—` |  |

```graphql
mutation SubmitSellerApplicationVersion($clientReference: UUID!, $expectedRevision: Int!, $input: SellerInput!) {
  submitSellerApplicationVersion(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    input: $input
  ) {
    ok
    changed
    application {
      id
      status
      revision
      submissionVersion
      updatedAt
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

## submitViolationReport

`mutation` → `ViolationReportResult` · resolver: `apps.moderation.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `details` | `String!` | req | `—` |  |
| `reason` | `String!` | req | `—` |  |
| `targetKind` | `String!` | req | `—` |  |
| `targetReference` | `ID!` | req | `—` |  |

```graphql
mutation SubmitViolationReport($clientReference: UUID!, $details: String!, $reason: String!, $targetKind: String!, $targetReference: ID!) {
  submitViolationReport(
    clientReference: $clientReference
    details: $details
    reason: $reason
    targetKind: $targetKind
    targetReference: $targetReference
  ) {
    ok
    changed
    report {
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

## syncManagedProduct

`mutation` → `ManagementResult` · resolver: `apps.catalog.management_schema`.

Apply a stable desired revision to Saleor, or return an explicit failure.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |

```graphql
mutation SyncManagedProduct($expectedRevision: Int!, $id: UUID!) {
  syncManagedProduct(expectedRevision: $expectedRevision, id: $id) {
    ok
    product {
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

## unblockProductCommentAuthor

`mutation` → `CommentBlockOperation` · resolver: `apps.conversations.blocking_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation UnblockProductCommentAuthor($expectedRevision: Int!, $id: ID!) {
  unblockProductCommentAuthor(expectedRevision: $expectedRevision, id: $id) {
    ok
    changed
    block {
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

## unfollowMyAuctionPreview

`mutation` → `FollowOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
mutation UnfollowMyAuctionPreview($id: ID!) {
  unfollowMyAuctionPreview(id: $id) {
    ok
    changed
    follow {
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

## unfollowMyDemoAuctionPreview

`mutation` → `FollowOperation` · resolver: `apps.auctions.preview_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
mutation UnfollowMyDemoAuctionPreview($id: ID!) {
  unfollowMyDemoAuctionPreview(id: $id) {
    ok
    changed
    follow {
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

## updateAdminFuzcakeDelivery

`mutation` → `OperatorFuzcakeDeliveryResult` · resolver: `apps.commerce.fuzcake_delivery_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `correction` | `Boolean` | def | `false` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `fee` | `Decimal` | opt | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `location` | `String` | def | `""` |  |
| `message` | `String` | def | `""` |  |
| `occurredAt` | `DateTime` | opt | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |
| `status` | `String!` | req | `—` |  |

```graphql
mutation UpdateAdminFuzcakeDelivery($clientReference: UUID!, $correction: Boolean, $expectedRevision: Int!, $fee: Decimal, $id: ID!, $location: String, $message: String, $occurredAt: DateTime, $operationsConfirmed: Boolean!, $status: String!) {
  updateAdminFuzcakeDelivery(
    clientReference: $clientReference
    correction: $correction
    expectedRevision: $expectedRevision
    fee: $fee
    id: $id
    location: $location
    message: $message
    occurredAt: $occurredAt
    operationsConfirmed: $operationsConfirmed
    status: $status
  ) {
    ok
    recorded
    delivery {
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

## updateProfile

`mutation` → `Result` · resolver: `apps.accounts.schema`.

Patch optional descriptive fields; omitted fields are preserved.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `bio` | `String` | opt | `—` |  |
| `displayName` | `String` | opt | `—` |  |
| `firstName` | `String` | opt | `—` |  |
| `lastName` | `String` | opt | `—` |  |
| `locale` | `String` | opt | `—` |  |

```graphql
mutation UpdateProfile($bio: String, $displayName: String, $firstName: String, $lastName: String, $locale: String) {
  updateProfile(
    bio: $bio
    displayName: $displayName
    firstName: $firstName
    lastName: $lastName
    locale: $locale
  ) {
    ok
    user {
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

## uploadGradingBatchProof

`mutation` → `UploadGradingBatchProof` · resolver: `apps.grading.batch_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `imageBase64` | `String!` | req | `—` |  |
| `ownerVisible` | `Boolean` | def | `false` |  |

```graphql
mutation UploadGradingBatchProof($clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $imageBase64: String!, $ownerVisible: Boolean) {
  uploadGradingBatchProof(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    imageBase64: $imageBase64
    ownerVisible: $ownerVisible
  ) {
    ok
    changed
    proof {
      id
      url
      ownerVisible
      size
      createdAt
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

## uploadGradingIntakeImage

`mutation` → `UploadGradingIntakeImage` · resolver: `apps.grading.receipt_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `cardReference` | `String` | def | `""` |  |
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `imageBase64` | `String!` | req | `—` |  |
| `kind` | `String!` | req | `—` |  |

```graphql
mutation UploadGradingIntakeImage($cardReference: String, $clientReference: UUID!, $expectedRevision: Int!, $id: ID!, $imageBase64: String!, $kind: String!) {
  uploadGradingIntakeImage(
    cardReference: $cardReference
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    imageBase64: $imageBase64
    kind: $kind
  ) {
    ok
    changed
    image {
      id
      kind
      cardReference
      url
      size
      createdAt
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

## uploadManagedImage

`mutation` → `ManagementResult` · resolver: `apps.catalog.management_schema`.

Bounded image bytes; server paths and image source URLs are not accepted.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `alt` | `String` | def | `""` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `imageBase64` | `String!` | req | `—` |  |

```graphql
mutation UploadManagedImage($alt: String, $expectedRevision: Int!, $id: UUID!, $imageBase64: String!) {
  uploadManagedImage(
    alt: $alt
    expectedRevision: $expectedRevision
    id: $id
    imageBase64: $imageBase64
  ) {
    ok
    product {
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

## uploadMyIdentityEvidence

`mutation` → `UploadIdentityEvidence` · resolver: `apps.accounts.identity_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `consent` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `imageBase64` | `String!` | req | `—` |  |
| `kind` | `String!` | req | `—` |  |

```graphql
mutation UploadMyIdentityEvidence($clientReference: UUID!, $consent: Boolean!, $expectedRevision: Int!, $id: UUID!, $imageBase64: String!, $kind: String!) {
  uploadMyIdentityEvidence(
    clientReference: $clientReference
    consent: $consent
    expectedRevision: $expectedRevision
    id: $id
    imageBase64: $imageBase64
    kind: $kind
  ) {
    ok
    changed
    image {
      id
      evidenceReference
      kind
      size
      createdRevision
      createdAt
      url
    }
    submissionRevision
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

## uploadMyStoreLogo

`mutation` → `StoreLogoResult` · resolver: `apps.stores.browsing`.

Strict base64 JPEG/PNG input; no store ID or arbitrary URL accepted.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `alt` | `String` | def | `""` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `imageBase64` | `String!` | req | `—` |  |

```graphql
mutation UploadMyStoreLogo($alt: String, $expectedRevision: Int!, $imageBase64: String!) {
  uploadMyStoreLogo(
    alt: $alt
    expectedRevision: $expectedRevision
    imageBase64: $imageBase64
  ) {
    ok
    changed
    store {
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

## verifyEmail

`mutation` → `Result` · resolver: `apps.accounts.schema`.

Confirm a single-use proof for the authenticated owner.

| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `token` | `String!` | req | `—` |  |

```graphql
mutation VerifyEmail($token: String!) {
  verifyEmail(token: $token) {
    ok
    user {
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

## verifyMyDemoPhoneCode

`mutation` → `PhoneDemoOperation` · resolver: `apps.accounts.phone_demo_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `challengeId` | `UUID!` | req | `—` |  |
| `code` | `String!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |

```graphql
mutation VerifyMyDemoPhoneCode($challengeId: UUID!, $code: String!, $demoAccepted: Boolean!) {
  verifyMyDemoPhoneCode(
    challengeId: $challengeId
    code: $code
    demoAccepted: $demoAccepted
  ) {
    ok
    changed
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

## withdrawBuyingProposal

`mutation` → `BuyingWriteResult` · resolver: `apps.buying_requests.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation WithdrawBuyingProposal($expectedRevision: Int!, $id: ID!) {
  withdrawBuyingProposal(expectedRevision: $expectedRevision, id: $id) {
    ok
    changed
    post {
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
    proposal {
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

## withdrawMyAuctionPreview

`mutation` → `PublicationOperation` · resolver: `apps.core.manual_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation WithdrawMyAuctionPreview($clientReference: UUID!, $expectedRevision: Int!, $id: UUID!, $operationsConfirmed: Boolean!) {
  withdrawMyAuctionPreview(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    publication {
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

## withdrawMyDemoAuctionPreview

`mutation` → `PublicationOperation` · resolver: `apps.auctions.preview_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `demoAccepted` | `Boolean!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |

```graphql
mutation WithdrawMyDemoAuctionPreview($clientReference: UUID!, $demoAccepted: Boolean!, $expectedRevision: Int!, $id: UUID!) {
  withdrawMyDemoAuctionPreview(
    clientReference: $clientReference
    demoAccepted: $demoAccepted
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    changed
    publication {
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

## withdrawMyGradingCase

`mutation` → `GradingCaseResult` · resolver: `apps.grading.case_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `message` | `String` | def | `""` |  |

```graphql
mutation WithdrawMyGradingCase($expectedRevision: Int!, $id: ID!, $message: String) {
  withdrawMyGradingCase(
    expectedRevision: $expectedRevision
    id: $id
    message: $message
  ) {
    ok
    changed
    case {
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

## withdrawMyGradingListingRequest

`mutation` → `ListingOperation` · resolver: `apps.grading.listing_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |
| `message` | `String` | def | `""` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation WithdrawMyGradingListingRequest($clientReference: UUID!, $expectedRevision: Int!, $id: UUID!, $message: String, $operationsConfirmed: Boolean!) {
  withdrawMyGradingListingRequest(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
    message: $message
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    request {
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

## withdrawMyIdentity

`mutation` → `IdentityOperation` · resolver: `apps.accounts.identity_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `UUID!` | req | `—` |  |

```graphql
mutation WithdrawMyIdentity($clientReference: UUID!, $expectedRevision: Int!, $id: UUID!) {
  withdrawMyIdentity(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    changed
    submission {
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

## withdrawMyOrderCancellation

`mutation` → `CancellationResult` · resolver: `apps.commerce.cancellation_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation WithdrawMyOrderCancellation($clientReference: UUID!, $expectedRevision: Int!, $id: ID!) {
  withdrawMyOrderCancellation(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    changed
    request {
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

## withdrawMySellerCarrierChange

`mutation` → `CarrierChangeResult` · resolver: `apps.commerce.carrier_change_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation WithdrawMySellerCarrierChange($clientReference: UUID!, $expectedRevision: Int!, $id: ID!) {
  withdrawMySellerCarrierChange(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    recorded
    change {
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

## withdrawMySellerReview

`mutation` → `ReviewOperation` · resolver: `apps.catalog.review_schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |

```graphql
mutation WithdrawMySellerReview($clientReference: UUID!, $expectedRevision: Int!, $id: ID!) {
  withdrawMySellerReview(
    clientReference: $clientReference
    expectedRevision: $expectedRevision
    id: $id
  ) {
    ok
    changed
    review {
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

## withdrawMyStorageExtension

`mutation` → `HoldingOperation` · resolver: `apps.warehouse.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `clientReference` | `UUID!` | req | `—` |  |
| `expectedExtensionRevision` | `Int!` | req | `—` |  |
| `expectedRevision` | `Int!` | req | `—` |  |
| `extensionId` | `UUID!` | req | `—` |  |
| `id` | `ID!` | req | `—` |  |
| `operationsConfirmed` | `Boolean!` | req | `—` |  |

```graphql
mutation WithdrawMyStorageExtension($clientReference: UUID!, $expectedExtensionRevision: Int!, $expectedRevision: Int!, $extensionId: UUID!, $id: ID!, $operationsConfirmed: Boolean!) {
  withdrawMyStorageExtension(
    clientReference: $clientReference
    expectedExtensionRevision: $expectedExtensionRevision
    expectedRevision: $expectedRevision
    extensionId: $extensionId
    id: $id
    operationsConfirmed: $operationsConfirmed
  ) {
    ok
    changed
    holding {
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

## withdrawMyStoreNews

`mutation` → `Result` · resolver: `apps.notifications.schema`.



| Argument | GraphQL type | req/opt/def | Default | Description |
|---|---|---|---|---|
| `id` | `ID!` | req | `—` |  |

```graphql
mutation WithdrawMyStoreNews($id: ID!) {
  withdrawMyStoreNews(id: $id) {
    ok
    user {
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

[🧭 Navigation](../NAVIGATION.md)
