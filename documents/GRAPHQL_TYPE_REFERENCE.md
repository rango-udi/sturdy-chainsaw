[🧭 Navigation](../NAVIGATION.md)

# GraphQL objects, inputs, enums and scalars

All types in the fuzzy-pancake schema, distinct from the native Saleor schema. Send ID and exact Decimal values as strings, UUID in UUID format, and DateTime as timezone-aware ISO-8601. GenericScalar/JSONString must follow the module JSON contract. GraphQL type validation does not replace domain validation.

## AccountStatusHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `actorId` | `ID!` | — |  |
| `targetId` | `ID!` | — |  |
| `previousActive` | `Boolean!` | — |  |
| `active` | `Boolean!` | — |  |
| `revision` | `Int!` | — |  |
| `reason` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## AccountStatusPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `events` | `[AccountStatusHistory!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## ActOnHeldFunds



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `funds` | `HeldOrderFunds` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## ActivityAccess

The authenticated caller's eligibility, distinct from data availability.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `role` | `String!` | — |  |
| `allowed` | `Boolean!` | — |  |
| `collectionEnabled` | `Boolean!` | — |  |
| `statisticsAvailable` | `Boolean!` | — |  |

## ActivityMetrics

Nullable metric schema; absent data must never be represented by fake zeroes.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `interactionCount` | `Int` | — |  |
| `searchCount` | `Int` | — |  |
| `productViewCount` | `Int` | — |  |
| `productViewSeconds` | `Decimal` | — |  |

## ActivityStatisticsResult

No available metrics implies ok=false and a stable explanation code.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `metrics` | `ActivityMetrics` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## AddressBookOrder

An enumeration.

`DEFAULT_FIRST`, `NEWEST`, `OLDEST`

## AddressBookPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `addresses` | `[AddressType!]!` | — |  |
| `defaultAddress` | `AddressType` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endCursor` | `String` | — |  |

## AddressInput

Patch fields are optional; creation requires recipient, line1, city and country.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `label` | `String` | — |  |
| `recipient` | `String` | — |  |
| `phoneNumber` | `String` | — |  |
| `company` | `String` | — |  |
| `streetLine1` | `String` | — |  |
| `streetLine2` | `String` | — |  |
| `city` | `String` | — |  |
| `district` | `String` | — |  |
| `region` | `String` | — |  |
| `postalCode` | `String` | — |  |
| `country` | `String` | — |  |
| `deliveryNote` | `String` | — |  |
| `isDefault` | `Boolean` | — |  |

## AddressType

Private address representation with explicit field exposure.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `label` | `String!` | — |  |
| `recipient` | `String!` | — |  |
| `phoneNumber` | `String!` | — |  |
| `company` | `String!` | — |  |
| `streetLine1` | `String!` | — |  |
| `streetLine2` | `String!` | — |  |
| `city` | `String!` | — |  |
| `district` | `String!` | — |  |
| `region` | `String!` | — |  |
| `postalCode` | `String!` | — |  |
| `country` | `String!` | — |  |
| `deliveryNote` | `String!` | — |  |
| `isDefault` | `Boolean!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## AdminAccount

Administrative summary; private contacts are masked unless explicitly allowed.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `username` | `String!` | — |  |
| `displayName` | `String!` | — |  |
| `role` | `String!` | — |  |
| `isActive` | `Boolean!` | — |  |
| `revision` | `Int!` | — |  |
| `emailVerified` | `Boolean!` | — |  |
| `phoneVerified` | `Boolean!` | — |  |
| `dateJoined` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `contactsVisible` | `Boolean!` | — |  |
| `email` | `String` | — |  |
| `phoneNumber` | `String` | — |  |

## AdminAccountPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `accounts` | `[AdminAccount!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminBatchEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `observedAt` | `DateTime!` | — |  |
| `publicMessage` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `source` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `actorId` | `ID!` | — |  |
| `internalNote` | `String!` | — |  |

## AdminBatchHistoryPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AdminBatchEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminBatchMember



| Field | Type | Default for input | Description |
|---|---|---|---|
| `submissionId` | `ID!` | — |  |
| `receiptId` | `ID!` | — |  |
| `cards` | `GenericScalar!` | — |  |
| `active` | `Boolean!` | — |  |
| `ownerId` | `ID!` | — |  |

## AdminBidWithdrawal



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `sessionId` | `UUID!` | — |  |
| `bidId` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `reason` | `String!` | — |  |
| `details` | `String!` | — |  |
| `evidenceReference` | `UUID` | — |  |
| `context` | `GenericScalar!` | — |  |
| `decisionMessage` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `closedAt` | `DateTime` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `realBidWithdrawn` | `Boolean!` | — |  |
| `realGuaranteeReleased` | `Boolean!` | — |  |
| `demoBidWithdrawn` | `Boolean!` | — |  |
| `events` | `[WithdrawalEvent!]!` | — |  |
| `requesterUserId` | `ID!` | — |  |

## AdminCancellation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `requesterKind` | `String!` | — |  |
| `storeId` | `ID` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `reason` | `String!` | — |  |
| `message` | `String!` | — |  |
| `context` | `GenericScalar!` | — |  |
| `nativeStatus` | `String!` | — |  |
| `nativeUpdatedAt` | `DateTime!` | — |  |
| `observedAt` | `DateTime!` | — |  |
| `attentionReasons` | `[String!]!` | — |  |
| `source` | `String!` | — |  |
| `nativeWritePerformed` | `Boolean!` | — |  |
| `executionState` | `String!` | — |  |
| `closedAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `requesterId` | `ID!` | — |  |

## AdminCancellationEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `reason` | `String!` | — |  |
| `source` | `String!` | — |  |
| `message` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `actorId` | `ID!` | — |  |
| `internalNote` | `String!` | — |  |

## AdminCancellationHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AdminCancellationEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminCancellationPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AdminCancellation!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminCodCashEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `amount` | `Money!` | — |  |
| `collectedAt` | `DateTime!` | — |  |
| `message` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `source` | `String!` | — |  |
| `actorId` | `ID!` | — |  |
| `evidenceReference` | `UUID!` | — |  |
| `internalNote` | `String!` | — |  |
| `nativeUpdatedAt` | `DateTime!` | — |  |

## AdminCodCashHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AdminCodCashEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminCodCashPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AdminCodCashRecord!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminCodCashRecord



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `amount` | `Money!` | — |  |
| `collectedAt` | `DateTime!` | — |  |
| `message` | `String!` | — |  |
| `voidedAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `nativePaymentUpdated` | `Boolean!` | — |  |
| `recordedById` | `ID!` | — |  |
| `evidenceReference` | `UUID!` | — |  |
| `receiptId` | `ID!` | — |  |
| `nativeUpdatedAt` | `DateTime!` | — |  |

## AdminCodPosting



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `state` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `source` | `String!` | — |  |
| `confirmationSource` | `String` | — |  |
| `confirmedAt` | `DateTime` | — |  |
| `lastObservedAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `actorId` | `ID!` | — |  |
| `collectionId` | `ID!` | — |  |
| `collectionRevision` | `Int!` | — |  |
| `evidenceReference` | `UUID!` | — |  |
| `internalNote` | `String!` | — |  |
| `transactionReference` | `String!` | — |  |

## AdminDemoAuctionParticipant



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `sessionId` | `UUID!` | — |  |
| `guaranteeRevision` | `Int!` | — |  |
| `guaranteeStatus` | `String!` | — |  |
| `confirmedDemoAmount` | `String!` | — |  |
| `guaranteeExpiresAt` | `DateTime` | — |  |
| `requiredForNextBid` | `String!` | — |  |
| `sufficientForNextBid` | `Boolean!` | — |  |
| `localWindowOpen` | `Boolean!` | — |  |
| `bidCount` | `Int!` | — |  |
| `acceptedTermsDigest` | `String!` | — |  |
| `source` | `String!` | — |  |
| `pspVerified` | `Boolean!` | — |  |
| `realFundsHeld` | `Boolean!` | — |  |
| `guaranteeEvents` | `[DemoGuaranteeEvent!]!` | — |  |
| `userId` | `ID!` | — |  |

## AdminGradeSubmitEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `kind` | `String!` | — |  |
| `milestone` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `cardReferences` | `[String!]!` | — |  |
| `occurredAt` | `DateTime!` | — |  |
| `recordedAt` | `DateTime!` | — |  |
| `publicMessage` | `String!` | — |  |
| `isRedacted` | `Boolean!` | — |  |
| `privateExpiresAt` | `DateTime!` | — |  |
| `sourceKind` | `String!` | — |  |
| `sourceId` | `ID!` | — |  |
| `capacity` | `String!` | — |  |
| `actorId` | `ID!` | — |  |
| `internalNote` | `String!` | — |  |
| `reason` | `String!` | — |  |
| `evidenceReference` | `UUID` | — |  |
| `before` | `GenericScalar!` | — |  |
| `after` | `GenericScalar!` | — |  |
| `source` | `GenericScalar!` | — |  |

## AdminGradeSubmitHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AdminGradeSubmitEvent!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminGradingBatch



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `code` | `String!` | — |  |
| `organization` | `String!` | — |  |
| `serviceName` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `packageCode` | `String!` | — |  |
| `packageRevision` | `Int!` | — |  |
| `members` | `[AdminBatchMember!]!` | — |  |
| `carrier` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `dispatchedAt` | `DateTime` | — |  |
| `lastObservedAt` | `DateTime` | — |  |
| `source` | `String!` | — |  |
| `proofUrl` | `String` | — |  |
| `cardCount` | `Int!` | — |  |
| `destination` | `String!` | — |  |
| `handoverNote` | `String!` | — |  |
| `packageSnapshot` | `GenericScalar!` | — |  |

## AdminGradingCase



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `submissionId` | `ID!` | — |  |
| `kind` | `String!` | — |  |
| `shipmentLeg` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `nextUpdateAt` | `DateTime` | — |  |
| `closedAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `details` | `String!` | — |  |
| `context` | `GenericScalar!` | — |  |
| `ownerId` | `ID!` | — |  |

## AdminGradingCaseEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `reason` | `String!` | — |  |
| `message` | `String!` | — |  |
| `nextUpdateAt` | `DateTime` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `actorId` | `ID!` | — |  |
| `internalNote` | `String!` | — |  |

## AdminGradingCaseHistoryPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AdminGradingCaseEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminGradingCasePage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AdminGradingCaseSummary!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminGradingCaseResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `case` | `AdminGradingCase` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## AdminGradingCaseSummary



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `submissionId` | `ID!` | — |  |
| `kind` | `String!` | — |  |
| `shipmentLeg` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `nextUpdateAt` | `DateTime` | — |  |
| `closedAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `ownerId` | `ID!` | — |  |

## AdminGradingListingRequest



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `submissionId` | `ID!` | — |  |
| `resultId` | `ID!` | — |  |
| `sourceRevision` | `Int!` | — |  |
| `storeId` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `title` | `String!` | — |  |
| `price` | `String!` | — |  |
| `currency` | `String!` | — |  |
| `condition` | `String!` | — |  |
| `language` | `String!` | — |  |
| `productId` | `UUID` | — |  |
| `draftCreated` | `Boolean!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `nativeWritePerformed` | `Boolean!` | — |  |
| `publicationPerformed` | `Boolean!` | — |  |
| `inventoryReserved` | `Boolean!` | — |  |
| `certificateVerified` | `Boolean!` | — |  |
| `card` | `ListingCard` | — |  |
| `terms` | `ListingTerms` | — |  |
| `sellerNote` | `String` | — |  |
| `events` | `[AdminListingEvent!]` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `closedAt` | `DateTime` | — |  |
| `privateExpiresAt` | `DateTime` | — |  |
| `ownerId` | `ID!` | — |  |

## AdminGradingResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `submissionId` | `ID!` | — |  |
| `batchId` | `ID!` | — |  |
| `version` | `Int!` | — |  |
| `recordedSubmissionRevision` | `Int!` | — |  |
| `submissionRevision` | `Int!` | — |  |
| `submissionStatus` | `String!` | — |  |
| `isLatest` | `Boolean!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `certificateVerified` | `Boolean!` | — |  |
| `recordsChecked` | `Boolean!` | — |  |
| `organization` | `String!` | — |  |
| `receivedAt` | `DateTime!` | — |  |
| `carrier` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `publicMessage` | `String!` | — |  |
| `cards` | `[ResultCard!]!` | — |  |
| `unresolvedIssues` | `[ResultIssue!]!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `canConfirm` | `Boolean!` | — |  |
| `ownerDecision` | `ResultDecision` | — |  |
| `evidenceReference` | `UUID` | — |  |
| `internalNote` | `String!` | — |  |
| `recordedById` | `ID!` | — |  |

## AdminGradingReturnBatchEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `observedAt` | `DateTime!` | — |  |
| `location` | `String!` | — |  |
| `publicMessage` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `actorId` | `ID!` | — |  |
| `internalNote` | `String!` | — |  |
| `evidenceReference` | `UUID` | — |  |

## AdminGradingReturnBatchHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AdminGradingReturnBatchEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminGradingSubmission



| Field | Type | Default for input | Description |
|---|---|---|---|
| `resultIsDemo` | `Boolean!` | — |  |
| `id` | `ID!` | — |  |
| `cards` | `[SubmissionCard!]!` | — |  |
| `packageSnapshot` | `GenericScalar!` | — |  |
| `policySnapshot` | `GenericScalar!` | — |  |
| `feeTotal` | `GradingFeeTotal!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `canCancel` | `Boolean!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `ownerId` | `ID!` | — |  |

## AdminGradingSubmissionPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AdminGradingSubmissionSummary!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminGradingSubmissionSummary



| Field | Type | Default for input | Description |
|---|---|---|---|
| `resultIsDemo` | `Boolean!` | — |  |
| `id` | `ID!` | — |  |
| `packageCode` | `String!` | — |  |
| `cardCount` | `Int!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `ownerId` | `ID!` | — |  |

## AdminHoldingOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `holding` | `AdminStorageHolding` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## AdminListingEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `message` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `actorId` | `ID!` | — |  |
| `internalNote` | `String!` | — |  |
| `evidenceReference` | `UUID` | — |  |

## AdminListingOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `request` | `AdminGradingListingRequest` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## AdminListingPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AdminGradingListingRequest!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `UUID` | — |  |

## AdminProduct

Minimal privileged catalog identity, including unassigned and draft products.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `name` | `String!` | — |  |
| `slug` | `String!` | — |  |
| `description` | `String` | — |  |

## AdminProductInput

Allowlisted platform edits; no ownership, custom token or arbitrary upstream input.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `name` | `String` | — |  |
| `description` | `String` | — |  |
| `desiredPublished` | `Boolean` | — |  |
| `lowStockThreshold` | `Int` | — |  |

## AdminProductPage

Keyset-compatible Saleor connection projected without private metadata.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `products` | `[AdminProduct!]!` | — |  |
| `endCursor` | `String` | — |  |
| `hasNextPage` | `Boolean!` | — |  |

## AdminSellerApplicationHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `application` | `SellerApplicationState!` | — |  |
| `events` | `[AdminSellerApplicationHistoryEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminSellerApplicationHistoryEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `action` | `String!` | — |  |
| `previousStatus` | `String!` | — |  |
| `status` | `String!` | — |  |
| `message` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `submissionVersion` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `actorId` | `ID!` | — |  |

## AdminStorageEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `action` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `extensionId` | `UUID` | — |  |
| `endsAt` | `DateTime` | — |  |
| `agreedFeeTotal` | `String!` | — |  |
| `occurredAt` | `DateTime!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `message` | `String!` | — |  |
| `actorId` | `ID!` | — |  |
| `internalNote` | `String!` | — |  |
| `evidenceReference` | `UUID` | — |  |

## AdminStorageHolding



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `submissionId` | `ID!` | — |  |
| `resultId` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `currency` | `String!` | — |  |
| `agreedFeeTotal` | `String!` | — |  |
| `totalDays` | `Int!` | — |  |
| `storedAt` | `DateTime` | — |  |
| `endsAt` | `DateTime` | — |  |
| `lastObservedAt` | `DateTime` | — |  |
| `overdue` | `Boolean!` | — |  |
| `closedAt` | `DateTime` | — |  |
| `privateExpiresAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `paymentCollected` | `Boolean!` | — |  |
| `automaticOverdueFee` | `Boolean!` | — |  |
| `contract` | `StorageContract` | — |  |
| `cards` | `[StorageCard!]` | — |  |
| `extensions` | `[StorageExtension!]` | — |  |
| `events` | `[AdminStorageEvent!]` | — |  |
| `ownerId` | `ID!` | — |  |
| `internalLocation` | `String!` | — |  |

## AdminStoragePage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AdminStorageHolding!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminStoreStatusEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `source` | `String!` | — |  |
| `reason` | `String!` | — |  |
| `previousActive` | `Boolean!` | — |  |
| `previousSuspended` | `Boolean!` | — |  |
| `active` | `Boolean!` | — |  |
| `suspended` | `Boolean!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `actorId` | `ID!` | — |  |

## AdminStoreStatusHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `status` | `StoreStatus!` | — |  |
| `events` | `[AdminStoreStatusEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminSubmissionResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `submission` | `AdminGradingSubmission` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## AdminViolationReportPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `reports` | `[AdminViolationReportType!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AdminViolationReportType



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `sourceContext` | `GenericScalar!` | — |  |
| `privateExpiresAt` | `DateTime` | — |  |
| `targetKind` | `String!` | — |  |
| `targetReference` | `ID!` | — |  |
| `reason` | `String!` | — |  |
| `details` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `decisionReason` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `sourceActorId` | `ID` | — |  |
| `reporterId` | `ID!` | — |  |
| `subjectId` | `ID` | — |  |

## AdminWithdrawalOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `request` | `AdminBidWithdrawal` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## AuctionConfiguration



| Field | Type | Default for input | Description |
|---|---|---|---|
| `title` | `String!` | — |  |
| `participationTerms` | `String!` | — |  |
| `feeNotice` | `String!` | — |  |
| `cancellationRules` | `String!` | — |  |
| `withdrawalRules` | `String!` | — |  |
| `compensationRules` | `String!` | — |  |
| `scoRules` | `String!` | — |  |
| `currency` | `String!` | — |  |
| `startingPrice` | `String!` | — |  |
| `bidIncrement` | `String!` | — |  |
| `buyerFee` | `String!` | — |  |
| `depositMinimum` | `String!` | — |  |
| `depositPercent` | `String!` | — |  |
| `settlementMode` | `String!` | — |  |
| `maxBids` | `Int!` | — |  |
| `paymentHours` | `Int!` | — |  |
| `startsAt` | `DateTime!` | — |  |
| `endsAt` | `DateTime!` | — |  |

## AuctionConfigurationInput



| Field | Type | Default for input | Description |
|---|---|---|---|
| `title` | `String!` | — |  |
| `participationTerms` | `String!` | — |  |
| `feeNotice` | `String!` | — |  |
| `cancellationRules` | `String!` | — |  |
| `withdrawalRules` | `String!` | — |  |
| `compensationRules` | `String!` | — |  |
| `scoRules` | `String!` | — |  |
| `currency` | `String!` | — |  |
| `startingPrice` | `String!` | — |  |
| `bidIncrement` | `String!` | — |  |
| `buyerFee` | `String!` | — |  |
| `depositMinimum` | `String!` | — |  |
| `depositPercent` | `String!` | — |  |
| `settlementMode` | `String!` | — |  |
| `maxBids` | `Int!` | — |  |
| `paymentHours` | `Int!` | — |  |
| `startsAt` | `DateTime!` | — |  |
| `endsAt` | `DateTime!` | — |  |

## AuctionCreditPolicy



`PARTICIPATION`, `BID_TOTAL`, `PREFUNDED_LIMIT`

## AuctionFollowPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AuctionPreviewFollow!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## AuctionPlan



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `title` | `String!` | — |  |
| `currency` | `String!` | — |  |
| `startsAt` | `DateTime!` | — |  |
| `endsAt` | `DateTime!` | — |  |
| `productId` | `UUID!` | — |  |
| `productName` | `String!` | — |  |
| `ownerId` | `ID` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `biddingEnabled` | `Boolean!` | — |  |
| `publiclyListed` | `Boolean!` | — |  |
| `inventoryReserved` | `Boolean!` | — |  |
| `approvalScope` | `String!` | — |  |
| `previewReference` | `UUID` | — |  |
| `configuration` | `AuctionConfiguration` | — |  |
| `productSnapshot` | `GenericScalar` | — |  |
| `events` | `[PlanEvent!]` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `closedAt` | `DateTime` | — |  |
| `expiresAt` | `DateTime` | — |  |

## AuctionPlanPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxOpen` | `Int!` | — |  |
| `maxRetained` | `Int!` | — |  |
| `maxEvents` | `Int!` | — |  |
| `textMaxLength` | `Int!` | — |  |
| `maxScheduleDays` | `Int!` | — |  |
| `maxDurationHours` | `Int!` | — |  |
| `closedRetentionDays` | `Int!` | — |  |
| `biddingEnabled` | `Boolean!` | — |  |
| `isDemo` | `Boolean!` | — |  |

## AuctionPreviewFollow



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `previewId` | `UUID!` | — |  |
| `active` | `Boolean!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `withdrawnAt` | `DateTime` | — |  |
| `expiresAt` | `DateTime` | — |  |
| `available` | `Boolean` | — |  |
| `preview` | `PublicPreviewSummary` | — |  |

## AuctionPreviewPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `scanLimit` | `Int!` | — |  |
| `maxFollows` | `Int!` | — |  |
| `maxRetainedFollows` | `Int!` | — |  |
| `unfollowedRetentionDays` | `Int!` | — |  |
| `biddingEnabled` | `Boolean!` | — |  |
| `isDemo` | `Boolean!` | — |  |

## AuctionSimulationPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `maxWithdrawalRequests` | `Int!` | — |  |
| `maxWithdrawalsPerUser` | `Int!` | — |  |
| `withdrawalTextMaxLength` | `Int!` | — |  |
| `enabled` | `Boolean!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `realBiddingEnabled` | `Boolean!` | — |  |
| `maxParticipants` | `Int!` | — |  |
| `maxBidsPerSession` | `Int!` | — |  |
| `maxBidsPerParticipant` | `Int!` | — |  |

## AvailabilityStatus

An enumeration.

`IN_STOCK`, `LOW_STOCK`, `OUT_OF_STOCK`

## BatchCandidate



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `ownerId` | `ID!` | — |  |
| `receiptId` | `ID!` | — |  |
| `cardCount` | `Int!` | — |  |
| `packageCode` | `String!` | — |  |
| `packageRevision` | `Int!` | — |  |
| `organization` | `String!` | — |  |
| `currency` | `String!` | — |  |

## BatchCandidatePage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[BatchCandidate!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## BatchEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `observedAt` | `DateTime!` | — |  |
| `publicMessage` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `source` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## BatchHistoryPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[BatchEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## BatchMember



| Field | Type | Default for input | Description |
|---|---|---|---|
| `submissionId` | `ID!` | — |  |
| `receiptId` | `ID!` | — |  |
| `cards` | `GenericScalar!` | — |  |
| `active` | `Boolean!` | — |  |

## BatchProof



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `url` | `String!` | — |  |
| `ownerVisible` | `Boolean!` | — |  |
| `size` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## BatchResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `batch` | `AdminGradingBatch` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## BidOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `bid` | `DemoAuctionBid` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## BidWithdrawal



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `sessionId` | `UUID!` | — |  |
| `bidId` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `reason` | `String!` | — |  |
| `details` | `String!` | — |  |
| `evidenceReference` | `UUID` | — |  |
| `context` | `GenericScalar!` | — |  |
| `decisionMessage` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `closedAt` | `DateTime` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `realBidWithdrawn` | `Boolean!` | — |  |
| `realGuaranteeReleased` | `Boolean!` | — |  |
| `demoBidWithdrawn` | `Boolean!` | — |  |
| `events` | `[WithdrawalEvent!]!` | — |  |

## BigInt

The `BigInt` scalar type represents non-fractional whole numeric values. `BigInt` is not constrained to 32-bit like the `Int` type and thus is a less compatible type.

## Boolean

The `Boolean` scalar type represents `true` or `false`.

## BuyerOrder



| Field | Type | Default for input | Description |
|---|---|---|---|
| `paymentMethod` | `String!` | — |  |
| `id` | `ID!` | — |  |
| `number` | `String!` | — |  |
| `status` | `String!` | — |  |
| `created` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `observedAt` | `DateTime!` | — |  |
| `isPaid` | `Boolean!` | — |  |
| `chargeStatus` | `String!` | — |  |
| `totalCharged` | `Money!` | — |  |
| `email` | `String` | — |  |
| `shippingRequired` | `Boolean!` | — |  |
| `shippingMethod` | `String` | — |  |
| `shippingAddress` | `CheckoutAddress` | — |  |
| `billingAddress` | `CheckoutAddress` | — |  |
| `subtotal` | `TaxedAmount!` | — |  |
| `shippingPrice` | `TaxedAmount!` | — |  |
| `total` | `TaxedAmount!` | — |  |
| `lines` | `[BuyerOrderLine!]!` | — |  |
| `attentionReasons` | `[String!]!` | — |  |

## BuyerOrderDelivery



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `revision` | `Int!` | — |  |
| `orderStatus` | `String!` | — |  |
| `orderUpdatedAt` | `DateTime!` | — |  |
| `shippingMethod` | `String` | — |  |
| `source` | `String!` | — |  |
| `observedAt` | `DateTime!` | — |  |
| `canConfirmReceipt` | `Boolean!` | — |  |
| `confirmationIssues` | `[String!]!` | — |  |
| `shipments` | `[OrderShipment!]!` | — |  |

## BuyerOrderHistoryFilter



| Field | Type | Default for input | Description |
|---|---|---|---|
| `search` | `String` | — |  |
| `statuses` | `[BuyerOrderStatus!]` | — |  |
| `isPaid` | `Boolean` | — |  |
| `needsAttention` | `Boolean` | — |  |
| `placedFrom` | `DateTime` | — |  |
| `placedUntil` | `DateTime` | — |  |

## BuyerOrderHistoryOrder



`NEWEST`, `OLDEST`

## BuyerOrderLine



| Field | Type | Default for input | Description |
|---|---|---|---|
| `productName` | `String!` | — |  |
| `variantName` | `String!` | — |  |
| `sku` | `String` | — |  |
| `quantity` | `Int!` | — |  |
| `unitPrice` | `TaxedAmount!` | — |  |
| `totalPrice` | `TaxedAmount!` | — |  |

## BuyerOrderPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[BuyerOrderSummary!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |
| `endCursor` | `String` | — |  |
| `totalCount` | `Int!` | — |  |

## BuyerOrderPlacement



| Field | Type | Default for input | Description |
|---|---|---|---|
| `clientReference` | `UUID!` | — |  |
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `paymentMethod` | `String!` | — |  |
| `failureCode` | `String` | — |  |
| `order` | `BuyerOrder` | — |  |
| `termsSnapshot` | `GenericScalar!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## BuyerOrderReceipt



| Field | Type | Default for input | Description |
|---|---|---|---|
| `source` | `String!` | — |  |
| `id` | `ID!` | — |  |
| `clientReference` | `UUID!` | — |  |
| `deliveryRevision` | `Int!` | — |  |
| `confirmedAt` | `DateTime!` | — |  |
| `orderStatusAtConfirmation` | `String!` | — |  |
| `orderUpdatedAt` | `DateTime!` | — |  |

## BuyerOrderStatus

An enumeration.

`DRAFT`, `UNCONFIRMED`, `UNFULFILLED`, `PARTIALLY_FULFILLED`, `PARTIALLY_RETURNED`, `RETURNED`, `FULFILLED`, `CANCELED`, `EXPIRED`

## BuyerOrderSummary



| Field | Type | Default for input | Description |
|---|---|---|---|
| `paymentMethod` | `String!` | — |  |
| `id` | `ID!` | — |  |
| `number` | `String!` | — |  |
| `status` | `String!` | — |  |
| `isPaid` | `Boolean!` | — |  |
| `total` | `TaxedAmount!` | — |  |
| `attentionReasons` | `[String!]!` | — |  |
| `observedAt` | `DateTime!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## BuyerSellerProgress



| Field | Type | Default for input | Description |
|---|---|---|---|
| `carrierFeeExternal` | `Boolean!` | — |  |
| `trackingUrl` | `String` | — |  |
| `carrier` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `displayStatus` | `String!` | — |  |
| `shippingFee` | `Decimal` | — |  |
| `shippingCurrency` | `String!` | — |  |
| `storeId` | `ID!` | — |  |
| `storeName` | `String!` | — |  |
| `status` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `source` | `String!` | — |  |
| `shipmentId` | `ID` | — |  |
| `events` | `[BuyerSellerProgressEvent!]!` | — |  |

## BuyerSellerProgressEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `status` | `String!` | — |  |
| `message` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## BuyingModerationEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `actorId` | `ID!` | — |  |
| `previousHidden` | `Boolean!` | — |  |
| `hidden` | `Boolean!` | — |  |
| `reason` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## BuyingModerationHistoryPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `target` | `BuyingModerationTarget!` | — |  |
| `items` | `[BuyingModerationEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## BuyingModerationResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `target` | `BuyingModerationTarget` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## BuyingModerationTarget



| Field | Type | Default for input | Description |
|---|---|---|---|
| `isHidden` | `Boolean!` | — |  |
| `moderationRevision` | `Int!` | — |  |
| `moderationReason` | `String!` | — |  |
| `id` | `ID!` | — |  |
| `kind` | `String!` | — |  |
| `status` | `String!` | — |  |

## BuyingPost



| Field | Type | Default for input | Description |
|---|---|---|---|
| `isHidden` | `Boolean!` | — |  |
| `moderationRevision` | `Int!` | — |  |
| `moderationReason` | `String!` | — |  |
| `id` | `ID!` | — |  |
| `title` | `String!` | — |  |
| `body` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## BuyingPostPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[BuyingPost!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## BuyingProposal



| Field | Type | Default for input | Description |
|---|---|---|---|
| `isHidden` | `Boolean!` | — |  |
| `moderationRevision` | `Int!` | — |  |
| `moderationReason` | `String!` | — |  |
| `id` | `ID!` | — |  |
| `requestId` | `ID!` | — |  |
| `storeId` | `ID!` | — |  |
| `body` | `String` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## BuyingProposalPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[BuyingProposal!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## BuyingRequestPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `moderationEnabled` | `Boolean!` | — |  |
| `moderationRetentionDays` | `Int!` | — |  |
| `enabled` | `Boolean!` | — |  |
| `titleMaxLength` | `Int!` | — |  |
| `bodyMaxLength` | `Int!` | — |  |
| `maxOpenPosts` | `Int!` | — |  |
| `postsPerWindow` | `Int!` | — |  |
| `windowSeconds` | `Int!` | — |  |
| `pageSize` | `Int!` | — |  |

## BuyingWriteResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `post` | `BuyingPost` | — |  |
| `proposal` | `BuyingProposal` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## Cancellation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `requesterKind` | `String!` | — |  |
| `storeId` | `ID` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `reason` | `String!` | — |  |
| `message` | `String!` | — |  |
| `context` | `GenericScalar!` | — |  |
| `nativeStatus` | `String!` | — |  |
| `nativeUpdatedAt` | `DateTime!` | — |  |
| `observedAt` | `DateTime!` | — |  |
| `attentionReasons` | `[String!]!` | — |  |
| `source` | `String!` | — |  |
| `nativeWritePerformed` | `Boolean!` | — |  |
| `executionState` | `String!` | — |  |
| `closedAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## CancellationAgreement



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `revision` | `Int!` | — |  |
| `status` | `String!` | — |  |
| `requesterKind` | `String!` | — |  |
| `reason` | `String!` | — |  |
| `message` | `String!` | — |  |
| `requiredCount` | `Int!` | — |  |
| `acceptedCount` | `Int!` | — |  |
| `allAccepted` | `Boolean!` | — |  |
| `myDecision` | `String!` | — |  |

## CancellationEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `reason` | `String!` | — |  |
| `source` | `String!` | — |  |
| `message` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## CancellationHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[CancellationEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## CancellationPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[Cancellation!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## CancellationResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `request` | `Cancellation` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## CardCondition

An enumeration.

`NEAR_MINT`, `EXCELLENT`, `GOOD`, `PLAYED`

## CarrierChange



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `entitlementId` | `ID!` | — |  |
| `storeId` | `ID!` | — |  |
| `storeName` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `baseDeliveryRevision` | `Int!` | — |  |
| `appliedDeliveryRevision` | `Int` | — |  |
| `reason` | `String!` | — |  |
| `previous` | `CarrierChangeArrangement!` | — |  |
| `proposed` | `CarrierChangeArrangement!` | — |  |
| `requestedBy` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `decidedAt` | `DateTime` | — |  |
| `events` | `[CarrierChangeEvent!]!` | — |  |

## CarrierChangeArrangement



| Field | Type | Default for input | Description |
|---|---|---|---|
| `optionName` | `String!` | — |  |
| `carrierCode` | `String!` | — |  |
| `carrierName` | `String!` | — |  |
| `feePayer` | `String!` | — |  |
| `feeNotice` | `String!` | — |  |
| `instructions` | `String!` | — |  |

## CarrierChangeEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `status` | `String!` | — |  |
| `displayName` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## CarrierChangePage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[CarrierChange!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## CarrierChangeResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `recorded` | `Boolean!` | — |  |
| `change` | `CarrierChange` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## CarrierChangesPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxRequests` | `Int!` | — |  |
| `reasonMaxLength` | `Int!` | — |  |

## Cart

Saleor-calculated cart snapshot; totals are estimates before final checkout.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `lines` | `[CartLine!]!` | — |  |
| `subtotalPrice` | `TaxedAmount!` | — |  |
| `shippingPrice` | `TaxedAmount!` | — |  |
| `totalPrice` | `TaxedAmount!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## CartContext

Private presentation boundary and limits; never authorizes a supplied owner.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `ownerScope` | `String!` | — |  |
| `displayName` | `String!` | — |  |
| `maxQuantityPerLine` | `Int!` | — |  |
| `maxLines` | `Int!` | — |  |
| `writesBlocked` | `Boolean!` | — |  |

## CartLine

Public line fields; variantId identifies mutation targets, quantity is absolute.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `variantId` | `ID!` | — |  |
| `quantity` | `Int!` | — |  |
| `name` | `String!` | — |  |
| `sku` | `String` | — |  |
| `quantityAvailable` | `Int` | — |  |
| `localPurchaseAllowed` | `Boolean` | — |  |
| `productId` | `ID!` | — |  |
| `productName` | `String!` | — |  |
| `productSlug` | `String!` | — |  |
| `thumbnailUrl` | `String` | — |  |
| `unitPrice` | `TaxedAmount!` | — |  |
| `totalPrice` | `TaxedAmount!` | — |  |

## CartPolicy

Safe client guidance; server still enforces every cart mutation.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `maxLines` | `Int!` | — |  |
| `maxQuantityPerLine` | `Int!` | — |  |

## CartResult

Business errors, optional cart and warnings; no checkout capability is exposed.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `cart` | `Cart` | — |  |
| `errors` | `[IssueType!]!` | — |  |
| `warnings` | `[IssueType!]!` | — |  |
| `context` | `CartContext` | — |  |

## CashPaymentSource



| Field | Type | Default for input | Description |
|---|---|---|---|
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `availability` | `String!` | — |  |
| `id` | `ID` | — |  |
| `status` | `String` | — |  |
| `revision` | `Int` | — |  |
| `amount` | `Money` | — |  |
| `collectedAt` | `DateTime` | — |  |
| `updatedAt` | `DateTime` | — |  |
| `voidedAt` | `DateTime` | — |  |
| `postingState` | `String` | — |  |
| `postingConfirmedAt` | `DateTime` | — |  |
| `postingMatchesObservation` | `Boolean` | — |  |

## CatalogBrowsingPolicy

Public read bounds only; no channel, credential or permission selectors.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `defaultPageSize` | `Int!` | — |  |
| `maxPageSize` | `Int!` | — |  |
| `searchMaxLength` | `Int!` | — |  |
| `priceDigits` | `Int!` | — |  |
| `priceDecimals` | `Int!` | — |  |

## CatalogOption

A global type/warehouse reference without private operational fields.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `name` | `String!` | — |  |

## Category

Optional Saleor category reference.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `name` | `String!` | — |  |
| `slug` | `String!` | — |  |

## CategoryEdge

Opaque category cursor and public identity.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `cursor` | `String!` | — |  |
| `node` | `Category!` | — |  |

## CategoryPage

Bounded category connection; root and child levels are fetched explicitly.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `edges` | `[CategoryEdge!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endCursor` | `String` | — |  |

## CheckoutAddress



| Field | Type | Default for input | Description |
|---|---|---|---|
| `firstName` | `String!` | — |  |
| `lastName` | `String!` | — |  |
| `companyName` | `String!` | — |  |
| `streetAddress1` | `String!` | — |  |
| `streetAddress2` | `String!` | — |  |
| `city` | `String!` | — |  |
| `cityArea` | `String!` | — |  |
| `postalCode` | `String!` | — |  |
| `country` | `String!` | — |  |
| `countryArea` | `String!` | — |  |
| `phone` | `String` | — |  |

## CheckoutDeliveryOption



| Field | Type | Default for input | Description |
|---|---|---|---|
| `optionId` | `ID!` | — |  |
| `name` | `String!` | — |  |
| `quotedPrice` | `Money!` | — |  |
| `minimumDeliveryDays` | `Int` | — |  |
| `maximumDeliveryDays` | `Int` | — |  |

## CheckoutDeliveryOptionsResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `options` | `[CheckoutDeliveryOption!]` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## CheckoutPreparationPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `emailMaxLength` | `Int!` | — |  |
| `nameMaxLength` | `Int!` | — |  |
| `maxDeliveryOptions` | `Int!` | — |  |

## CheckoutResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `checkout` | `CheckoutSnapshot` | — |  |
| `errors` | `[IssueType!]!` | — |  |
| `warnings` | `[IssueType!]!` | — |  |

## CheckoutSnapshot



| Field | Type | Default for input | Description |
|---|---|---|---|
| `cart` | `Cart!` | — |  |
| `email` | `String` | — |  |
| `shippingRequired` | `Boolean!` | — |  |
| `shippingAddress` | `CheckoutAddress` | — |  |
| `billingAddress` | `CheckoutAddress` | — |  |
| `selectedOptionId` | `ID` | — |  |
| `selectedOptionName` | `String` | — |  |
| `detailsComplete` | `Boolean!` | — |  |
| `missingFields` | `[String!]!` | — |  |
| `preparationIssues` | `[String!]!` | — |  |

## CloseComplaint



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `complaint` | `Complaint` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## CodCashEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `amount` | `Money!` | — |  |
| `collectedAt` | `DateTime!` | — |  |
| `message` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `source` | `String!` | — |  |

## CodCashHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[CodCashEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## CodCashRecord



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `amount` | `Money!` | — |  |
| `collectedAt` | `DateTime!` | — |  |
| `message` | `String!` | — |  |
| `voidedAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `nativePaymentUpdated` | `Boolean!` | — |  |

## CodCashResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `collection` | `AdminCodCashRecord` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## CodPosting



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `state` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `source` | `String!` | — |  |
| `confirmationSource` | `String` | — |  |
| `confirmedAt` | `DateTime` | — |  |
| `lastObservedAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## CodPostingQuote



| Field | Type | Default for input | Description |
|---|---|---|---|
| `orderId` | `ID!` | — |  |
| `collectionId` | `ID!` | — |  |
| `collectionRevision` | `Int!` | — |  |
| `amount` | `Money!` | — |  |
| `orderUpdatedAt` | `DateTime!` | — |  |
| `observedAt` | `DateTime!` | — |  |

## CodPostingResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `posting` | `AdminCodPosting` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## CommentBlock



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `sourceCommentId` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `authorLabel` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `withdrawnAt` | `DateTime` | — |  |
| `expiresAt` | `DateTime` | — |  |
| `scope` | `String!` | — |  |
| `isAccountSuspension` | `Boolean!` | — |  |

## CommentBlockOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `block` | `CommentBlock` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## CommentBlockPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[CommentBlock!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## CommentBlockingPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxActive` | `Int!` | — |  |
| `maxRetained` | `Int!` | — |  |
| `blocksPerWindow` | `Int!` | — |  |
| `windowSeconds` | `Int!` | — |  |
| `withdrawnRetentionDays` | `Int!` | — |  |
| `existingBlocksEnforced` | `Boolean!` | — |  |

## CommentResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `comment` | `ProductCommentType` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## Complaint



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `entitlementId` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `category` | `String!` | — |  |
| `details` | `String!` | — |  |
| `resolution` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `closedAt` | `DateTime` | — |  |

## ConfirmMyOrderReceived



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `receipt` | `BuyerOrderReceipt` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## ConfirmOrderShopReceipt



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `recorded` | `Boolean!` | — |  |
| `receipt` | `ShopReceipt` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## Date

The `Date` scalar type represents a Date value as specified by [iso8601](https://en.wikipedia.org/wiki/ISO_8601).

## DateTime

The `DateTime` scalar type represents a DateTime value as specified by [iso8601](https://en.wikipedia.org/wiki/ISO_8601).

## DecideCancellation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `agreement` | `CancellationAgreement` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## DecideGradingResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `decision` | `ResultDecision` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## DecideManualGradingResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `decision` | `ResultDecision` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## Decimal

The `Decimal` scalar type represents a python Decimal.

## DemoAuctionBid



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `sessionId` | `UUID!` | — |  |
| `sessionRevision` | `Int!` | — |  |
| `sequence` | `Int!` | — |  |
| `amount` | `String!` | — |  |
| `participantAlias` | `UUID!` | — |  |
| `withdrawn` | `Boolean!` | — |  |
| `withdrawnAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |

## DemoAuctionParticipant



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `sessionId` | `UUID!` | — |  |
| `guaranteeRevision` | `Int!` | — |  |
| `guaranteeStatus` | `String!` | — |  |
| `confirmedDemoAmount` | `String!` | — |  |
| `guaranteeExpiresAt` | `DateTime` | — |  |
| `requiredForNextBid` | `String!` | — |  |
| `sufficientForNextBid` | `Boolean!` | — |  |
| `localWindowOpen` | `Boolean!` | — |  |
| `bidCount` | `Int!` | — |  |
| `acceptedTermsDigest` | `String!` | — |  |
| `source` | `String!` | — |  |
| `pspVerified` | `Boolean!` | — |  |
| `realFundsHeld` | `Boolean!` | — |  |
| `guaranteeEvents` | `[DemoGuaranteeEvent!]!` | — |  |

## DemoAuctionSession



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `previewId` | `UUID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `currency` | `String!` | — |  |
| `configuration` | `AuctionConfiguration!` | — |  |
| `limits` | `GenericScalar!` | — |  |
| `termsDigest` | `String!` | — |  |
| `startsAt` | `DateTime!` | — |  |
| `endsAt` | `DateTime!` | — |  |
| `expiresAt` | `DateTime!` | — |  |
| `bidCount` | `Int!` | — |  |
| `activeBidCount` | `Int!` | — |  |
| `demoLeaderAlias` | `UUID` | — |  |
| `currentDemoAmount` | `String` | — |  |
| `nextMinimum` | `String!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `realBiddingEnabled` | `Boolean!` | — |  |
| `pspVerified` | `Boolean!` | — |  |
| `realFundsHeld` | `Boolean!` | — |  |
| `inventoryReserved` | `Boolean!` | — |  |
| `realWinnerSelected` | `Boolean!` | — |  |
| `orderCreated` | `Boolean!` | — |  |

## DemoGuaranteeEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `status` | `String!` | — |  |
| `amount` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## DemoOrderPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[DemoOrderSummary!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## DemoOrderSummary



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `number` | `String!` | — |  |
| `status` | `String!` | — |  |
| `total` | `Money!` | — |  |

## DemoShipmentEventType



| Field | Type | Default for input | Description |
|---|---|---|---|
| `evidenceReference` | `UUID` | — |  |
| `id` | `ID!` | — |  |
| `revision` | `Int!` | — |  |
| `status` | `String!` | — |  |
| `location` | `String!` | — |  |
| `message` | `String!` | — |  |
| `occurredAt` | `DateTime!` | — |  |
| `recordedAt` | `DateTime!` | — |  |
| `actorId` | `ID` | — |  |

## DemoShipmentResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `shipment` | `DemoShipmentType` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## DemoShipmentType



| Field | Type | Default for input | Description |
|---|---|---|---|
| `carrierVerified` | `Boolean!` | — |  |
| `nativeFulfillmentCreated` | `Boolean!` | — |  |
| `storeId` | `ID` | — |  |
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `carrier` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `events` | `[DemoShipmentEventType!]!` | — |  |

## DemoShippingPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `maxShipments` | `Int!` | — |  |
| `maxEvents` | `Int!` | — |  |

## DemoSmsMessage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `challengeId` | `UUID!` | — |  |
| `phoneMasked` | `String!` | — |  |
| `code` | `String!` | — |  |
| `message` | `String!` | — |  |
| `expiresAt` | `DateTime!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `realSmsSent` | `Boolean!` | — |  |

## DirectAccess



| Field | Type | Default for input | Description |
|---|---|---|---|
| `accountScope` | `String!` | — |  |
| `enabled` | `Boolean!` | — |  |
| `uploadsEnabled` | `Boolean!` | — |  |
| `maxFileBytes` | `BigInt!` | — |  |
| `mediaRetentionDays` | `Int!` | — |  |

## DirectActionStatus



| Field | Type | Default for input | Description |
|---|---|---|---|
| `kind` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `conversation` | `DirectConversationView!` | — |  |
| `message` | `DirectMessageView` | — |  |
| `attachment` | `DirectAttachmentView` | — |  |

## DirectAttachmentView



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `state` | `String!` | — |  |
| `contentType` | `String!` | — |  |
| `size` | `BigInt!` | — |  |
| `width` | `Int!` | — |  |
| `height` | `Int!` | — |  |
| `duration` | `Decimal` | — |  |
| `expiresAt` | `DateTime!` | — |  |
| `url` | `String` | — |  |
| `createdAt` | `DateTime!` | — |  |

## DirectConversationPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[DirectConversationView!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `String` | — |  |

## DirectConversationView



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `displayName` | `String!` | — |  |
| `role` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `blockedByMe` | `Boolean!` | — |  |
| `canSend` | `Boolean!` | — |  |
| `unreadCount` | `Int!` | — |  |
| `lastMessage` | `DirectMessageView` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## DirectMessagePage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[DirectMessageView!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## DirectMessageView



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `conversationId` | `UUID!` | — |  |
| `body` | `String` | — |  |
| `displayName` | `String!` | — |  |
| `role` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `editedAt` | `DateTime` | — |  |
| `deletedAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `quote` | `DirectQuote` | — |  |
| `attachments` | `[DirectAttachmentView!]!` | — |  |

## DirectMessagingPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `uploadsEnabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `bodyMaxLength` | `Int!` | — |  |
| `messagesPerHour` | `Int!` | — |  |
| `uploadsPerHour` | `Int!` | — |  |
| `maxAttachments` | `Int!` | — |  |
| `maxLiveBytesMb` | `Int!` | — |  |
| `stagingHours` | `Int!` | — |  |
| `videoMaxSeconds` | `Int!` | — |  |
| `imageMaxPixels` | `Int!` | — |  |
| `cleanupBatchSize` | `Int!` | — |  |
| `maxConversations` | `Int!` | — |  |

## DirectQuote



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `body` | `String` | — |  |
| `displayName` | `String!` | — |  |
| `editedAt` | `DateTime` | — |  |
| `deletedAt` | `DateTime` | — |  |

## DirectResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `recorded` | `Boolean!` | — |  |
| `conversation` | `DirectConversationView` | — |  |
| `message` | `DirectMessageView` | — |  |
| `attachment` | `DirectAttachmentView` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## DirectUploadPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[DirectAttachmentView!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `UUID` | — |  |

## FavoriteType

Stable bookmark identity; product is resolved against public Saleor access.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `Int!` | — |  |
| `productId` | `ID!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `product` | `Product` | — |  |

## FollowOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `follow` | `AuctionPreviewFollow` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## FuzcakeDeliveryEventView



| Field | Type | Default for input | Description |
|---|---|---|---|
| `status` | `String!` | — |  |
| `kind` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `displayName` | `String!` | — |  |
| `fee` | `Money!` | — |  |
| `feeFinalized` | `Boolean!` | — |  |
| `location` | `String!` | — |  |
| `message` | `String!` | — |  |
| `occurredAt` | `DateTime!` | — |  |
| `recordedAt` | `DateTime!` | — |  |

## FuzcakeDeliveryPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[FuzcakeDeliveryView!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## FuzcakeDeliveryPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxRequests` | `Int!` | — |  |
| `maxEvents` | `Int!` | — |  |
| `baseFeeVnd` | `Int!` | — |  |
| `additionalItemFeeVnd` | `Int!` | — |  |
| `maxFeeVnd` | `Int!` | — |  |

## FuzcakeDeliveryResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `recorded` | `Boolean!` | — |  |
| `delivery` | `SellerFuzcakeDelivery` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## FuzcakeDeliverySummary



| Field | Type | Default for input | Description |
|---|---|---|---|
| `total` | `Int!` | — |  |
| `requested` | `Int!` | — |  |
| `active` | `Int!` | — |  |
| `exceptions` | `Int!` | — |  |
| `delivered` | `Int!` | — |  |
| `returned` | `Int!` | — |  |
| `canceled` | `Int!` | — |  |

## FuzcakeDeliveryView



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `entitlementId` | `ID!` | — |  |
| `storeName` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `deliveryRevision` | `Int!` | — |  |
| `fee` | `Money!` | — |  |
| `feeFinalized` | `Boolean!` | — |  |
| `feePayer` | `String!` | — |  |
| `feeNotice` | `String!` | — |  |
| `source` | `String!` | — |  |
| `isFuzcake` | `Boolean!` | — |  |
| `carrierVerified` | `Boolean!` | — |  |
| `nativeFulfillmentCreated` | `Boolean!` | — |  |
| `shipmentId` | `ID` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `events` | `[FuzcakeDeliveryEventView!]!` | — |  |

## GenericScalar

The `GenericScalar` scalar type represents a generic GraphQL scalar value that could be: String, Boolean, Int, Float, List or Object.

## GovernanceEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `kind` | `String!` | — |  |
| `actorKind` | `String!` | — |  |
| `message` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `evidenceReference` | `UUID` | — |  |

## GovernancePolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `heldTransferEnabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `messageMaxLength` | `Int!` | — |  |
| `maxCasesPerOrder` | `Int!` | — |  |
| `maxEventsPerOrder` | `Int!` | — |  |
| `transferInstructions` | `String!` | — |  |

## GradeSubmitAffected



| Field | Type | Default for input | Description |
|---|---|---|---|
| `canRecord` | `Boolean!` | — |  |
| `blockers` | `[IssueType!]!` | — |  |
| `submissionId` | `ID!` | — |  |
| `submissionRevision` | `Int!` | — |  |
| `journeyRevision` | `Int!` | — |  |
| `cardReferences` | `[String!]!` | — |  |

## GradeSubmitCard



| Field | Type | Default for input | Description |
|---|---|---|---|
| `reference` | `String!` | — |  |
| `milestone` | `String!` | — |  |
| `currentMilestone` | `String!` | — |  |
| `checkRequired` | `Boolean!` | — |  |
| `listingState` | `String` | — |  |
| `publicationObservedAt` | `DateTime` | — |  |

## GradeSubmitCommandProof



| Field | Type | Default for input | Description |
|---|---|---|---|
| `commandId` | `ID!` | — |  |
| `operation` | `String!` | — |  |
| `capacity` | `String!` | — |  |
| `affected` | `[ID!]!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## GradeSubmitConfig



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `fuzcakeDelegationEnabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxAffected` | `Int!` | — |  |
| `maxEvents` | `Int!` | — |  |
| `detailRetentionDays` | `Int!` | — |  |
| `lookbackDays` | `Int!` | — |  |
| `textMaxLength` | `Int!` | — |  |
| `milestones` | `[GradeSubmitMilestone!]!` | — |  |
| `ownerOperations` | `[String!]!` | — |  |

## GradeSubmitEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `kind` | `String!` | — |  |
| `milestone` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `cardReferences` | `[String!]!` | — |  |
| `occurredAt` | `DateTime!` | — |  |
| `recordedAt` | `DateTime!` | — |  |
| `publicMessage` | `String!` | — |  |
| `isRedacted` | `Boolean!` | — |  |
| `privateExpiresAt` | `DateTime!` | — |  |
| `sourceKind` | `String!` | — |  |
| `sourceId` | `ID!` | — |  |
| `capacity` | `String!` | — |  |

## GradeSubmitHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[GradeSubmitEvent!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## GradeSubmitJourney



| Field | Type | Default for input | Description |
|---|---|---|---|
| `submissionId` | `ID!` | — |  |
| `submissionStatus` | `String!` | — |  |
| `submissionRevision` | `Int!` | — |  |
| `revision` | `Int!` | — |  |
| `status` | `String!` | — |  |
| `cards` | `[GradeSubmitCard!]!` | — |  |
| `completedAt` | `DateTime` | — |  |
| `hasOpenCase` | `Boolean` | — |  |
| `source` | `String!` | — |  |
| `providerVerified` | `Boolean!` | — |  |

## GradeSubmitMilestone



| Field | Type | Default for input | Description |
|---|---|---|---|
| `code` | `String!` | — |  |
| `number` | `String!` | — |  |
| `label` | `String!` | — |  |
| `scopes` | `[String!]!` | — |  |

## GradeSubmitOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `recorded` | `Boolean!` | — |  |
| `commandId` | `ID` | — |  |
| `affected` | `[ID!]` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## GradeSubmitPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[GradeSubmitJourney!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `nextCursor` | `String` | — |  |

## GradeSubmitPreview



| Field | Type | Default for input | Description |
|---|---|---|---|
| `canRecord` | `Boolean!` | — |  |
| `previewDigest` | `String!` | — |  |
| `scopeKind` | `String!` | — |  |
| `scopeId` | `ID!` | — |  |
| `milestone` | `String!` | — |  |
| `affected` | `[GradeSubmitAffected!]!` | — |  |

## GradingBatch



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `code` | `String!` | — |  |
| `organization` | `String!` | — |  |
| `serviceName` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `packageCode` | `String!` | — |  |
| `packageRevision` | `Int!` | — |  |
| `members` | `[BatchMember!]!` | — |  |
| `carrier` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `dispatchedAt` | `DateTime` | — |  |
| `lastObservedAt` | `DateTime` | — |  |
| `source` | `String!` | — |  |
| `proofUrl` | `String` | — |  |

## GradingBatchPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[GradingBatchSummary!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## GradingBatchPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `minimumCards` | `Int!` | — |  |
| `maxCards` | `Int!` | — |  |
| `maxSubmissions` | `Int!` | — |  |
| `pageSize` | `Int!` | — |  |
| `textMaxLength` | `Int!` | — |  |
| `lookbackDays` | `Int!` | — |  |
| `maxProofs` | `Int!` | — |  |
| `proofTotalMaxBytes` | `Int!` | — |  |
| `imageInputMaxBytes` | `Int!` | — |  |
| `imageMaxPixels` | `Int!` | — |  |
| `imageMaxSide` | `Int!` | — |  |
| `imageMaxBytes` | `Int!` | — |  |

## GradingBatchSummary



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `code` | `String!` | — |  |
| `organization` | `String!` | — |  |
| `serviceName` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## GradingCase



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `submissionId` | `ID!` | — |  |
| `kind` | `String!` | — |  |
| `shipmentLeg` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `nextUpdateAt` | `DateTime` | — |  |
| `closedAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `details` | `String!` | — |  |
| `context` | `GenericScalar!` | — |  |

## GradingCaseEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `reason` | `String!` | — |  |
| `message` | `String!` | — |  |
| `nextUpdateAt` | `DateTime` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## GradingCaseHistoryPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[GradingCaseEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## GradingCasePage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[GradingCaseSummary!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## GradingCasePolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `detailsMaxLength` | `Int!` | — |  |
| `messageMaxLength` | `Int!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxOpenCases` | `Int!` | — |  |
| `casesPerWindow` | `Int!` | — |  |
| `messagesPerWindow` | `Int!` | — |  |
| `maxUpdates` | `Int!` | — |  |
| `windowSeconds` | `Int!` | — |  |
| `closedRetentionDays` | `Int!` | — |  |
| `maxFollowupDays` | `Int!` | — |  |

## GradingCaseResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `case` | `GradingCase` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## GradingCaseSummary



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `submissionId` | `ID!` | — |  |
| `kind` | `String!` | — |  |
| `shipmentLeg` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `nextUpdateAt` | `DateTime` | — |  |
| `closedAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## GradingComparison



| Field | Type | Default for input | Description |
|---|---|---|---|
| `cards` | `Int!` | — |  |
| `currency` | `String!` | — |  |
| `comparedAt` | `DateTime!` | — |  |
| `items` | `[GradingComparisonItem!]!` | — |  |

## GradingComparisonItem



| Field | Type | Default for input | Description |
|---|---|---|---|
| `package` | `GradingPackage!` | — |  |
| `eligible` | `Boolean!` | — |  |
| `eligibilityIssues` | `[String!]!` | — |  |
| `listedFeeTotal` | `GradingFeeTotal` | — |  |

## GradingFeeTotal



| Field | Type | Default for input | Description |
|---|---|---|---|
| `amount` | `Decimal!` | — |  |
| `currency` | `String!` | — |  |

## GradingGuidePolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `textMaxLength` | `Int!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxCompare` | `Int!` | — |  |
| `maxCards` | `Int!` | — |  |
| `maxValidityDays` | `Int!` | — |  |
| `currencies` | `[String!]!` | — |  |

## GradingListingPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `termsVersion` | `String!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxRequestsPerCard` | `Int!` | — |  |

## GradingListingRequest



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `submissionId` | `ID!` | — |  |
| `resultId` | `ID!` | — |  |
| `sourceRevision` | `Int!` | — |  |
| `storeId` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `title` | `String!` | — |  |
| `price` | `String!` | — |  |
| `currency` | `String!` | — |  |
| `condition` | `String!` | — |  |
| `language` | `String!` | — |  |
| `productId` | `UUID` | — |  |
| `draftCreated` | `Boolean!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `nativeWritePerformed` | `Boolean!` | — |  |
| `publicationPerformed` | `Boolean!` | — |  |
| `inventoryReserved` | `Boolean!` | — |  |
| `certificateVerified` | `Boolean!` | — |  |
| `card` | `ListingCard` | — |  |
| `terms` | `ListingTerms` | — |  |
| `sellerNote` | `String` | — |  |
| `events` | `[ListingEvent!]` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `closedAt` | `DateTime` | — |  |
| `privateExpiresAt` | `DateTime` | — |  |

## GradingPackage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `code` | `String!` | — |  |
| `organization` | `String!` | — |  |
| `name` | `String!` | — |  |
| `description` | `String!` | — |  |
| `currency` | `String!` | — |  |
| `feePerCard` | `Decimal!` | — |  |
| `handlingFee` | `Decimal!` | — |  |
| `minimumCards` | `Int!` | — |  |
| `maximumDeclaredValue` | `Decimal` | — |  |
| `businessDaysMin` | `Int!` | — |  |
| `businessDaysMax` | `Int!` | — |  |
| `timelineNote` | `String!` | — |  |
| `delayNotice` | `String!` | — |  |
| `includedFees` | `String!` | — |  |
| `excludedFees` | `String!` | — |  |
| `sourceNote` | `String!` | — |  |
| `validFrom` | `DateTime!` | — |  |
| `validUntil` | `DateTime!` | — |  |
| `published` | `Boolean!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## GradingPackageHistoryPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[GradingPackageRevision!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## GradingPackageInput



| Field | Type | Default for input | Description |
|---|---|---|---|
| `organization` | `String!` | — |  |
| `name` | `String!` | — |  |
| `description` | `String` | "" |  |
| `currency` | `String!` | — |  |
| `feePerCard` | `Decimal!` | — |  |
| `handlingFee` | `Decimal!` | — |  |
| `minimumCards` | `Int` | 1 |  |
| `maximumDeclaredValue` | `Decimal` | — |  |
| `businessDaysMin` | `Int!` | — |  |
| `businessDaysMax` | `Int!` | — |  |
| `timelineNote` | `String!` | — |  |
| `delayNotice` | `String` | "" |  |
| `includedFees` | `String!` | — |  |
| `excludedFees` | `String!` | — |  |
| `sourceNote` | `String!` | — |  |
| `validFrom` | `DateTime!` | — |  |
| `validUntil` | `DateTime!` | — |  |
| `published` | `Boolean` | false |  |

## GradingPackagePage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[GradingPackage!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## GradingPackageRevision



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `actorId` | `ID!` | — |  |
| `revision` | `Int!` | — |  |
| `snapshot` | `GenericScalar!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## GradingProgress



| Field | Type | Default for input | Description |
|---|---|---|---|
| `journey` | `GradeSubmitJourney` | — |  |
| `submissionId` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `observedAt` | `DateTime!` | — |  |
| `components` | `[GradingProgressComponent!]!` | — |  |

## GradingProgressComponent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `key` | `String!` | — |  |
| `availability` | `String!` | — |  |
| `coverage` | `String!` | — |  |
| `totalCount` | `Int` | — |  |
| `latest` | `GradingProgressRecord` | — |  |
| `statusCounts` | `[GradingProgressStatusCount!]` | — |  |

## GradingProgressRecord



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int` | — |  |
| `version` | `Int` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean` | — |  |
| `updatedAt` | `DateTime` | — |  |
| `requestedAction` | `String` | — |  |

## GradingProgressStatusCount



| Field | Type | Default for input | Description |
|---|---|---|---|
| `status` | `String!` | — |  |
| `count` | `Int!` | — |  |

## GradingReceiptPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `maxCards` | `Int!` | — |  |
| `maxImages` | `Int!` | — |  |
| `maxVersions` | `Int!` | — |  |
| `textMaxLength` | `Int!` | — |  |
| `receiptLookbackDays` | `Int!` | — |  |
| `imageInputMaxBytes` | `Int!` | — |  |
| `imageMaxPixels` | `Int!` | — |  |
| `imageMaxSide` | `Int!` | — |  |
| `imageMaxBytes` | `Int!` | — |  |
| `submissionMaxBytes` | `Int!` | — |  |

## GradingResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `submissionId` | `ID!` | — |  |
| `batchId` | `ID!` | — |  |
| `version` | `Int!` | — |  |
| `recordedSubmissionRevision` | `Int!` | — |  |
| `submissionRevision` | `Int!` | — |  |
| `submissionStatus` | `String!` | — |  |
| `isLatest` | `Boolean!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `certificateVerified` | `Boolean!` | — |  |
| `recordsChecked` | `Boolean!` | — |  |
| `organization` | `String!` | — |  |
| `receivedAt` | `DateTime!` | — |  |
| `carrier` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `publicMessage` | `String!` | — |  |
| `cards` | `[ResultCard!]!` | — |  |
| `unresolvedIssues` | `[ResultIssue!]!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `canConfirm` | `Boolean!` | — |  |
| `ownerDecision` | `ResultDecision` | — |  |

## GradingResultInput



| Field | Type | Default for input | Description |
|---|---|---|---|
| `receivedAt` | `DateTime!` | — |  |
| `cards` | `[ResultCardInput!]!` | — |  |
| `carrier` | `String` | "" |  |
| `trackingNumber` | `String` | "" |  |
| `publicMessage` | `String` | "" |  |

## GradingResultPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `manualRecordingEnabled` | `Boolean!` | — |  |
| `supportedSources` | `[String!]!` | — |  |
| `enabled` | `Boolean!` | — |  |
| `isDemo` | `Boolean!` | — | Legacy demo API availability; inspect each report source and isDemo for provenance. |
| `maxCards` | `Int!` | — |  |
| `maxVersions` | `Int!` | — |  |

## GradingReturn



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `submissionId` | `ID!` | — |  |
| `resultId` | `ID!` | — |  |
| `decisionId` | `ID!` | — |  |
| `ownerId` | `ID` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `realShipmentCreated` | `Boolean!` | — |  |
| `physicalReceiptConfirmed` | `Boolean!` | — |  |
| `ownerConfirmedDemo` | `Boolean!` | — |  |
| `cardCount` | `Int!` | — |  |
| `cardReferences` | `[String!]` | — |  |
| `address` | `ReturnAddress` | — |  |
| `carrier` | `String` | — |  |
| `trackingNumber` | `String` | — |  |
| `events` | `[ReturnEvent!]` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `lastObservedAt` | `DateTime!` | — |  |
| `closedAt` | `DateTime` | — |  |
| `privateExpiresAt` | `DateTime` | — |  |

## GradingReturnBatch



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `outboundBatchId` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `carrier` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `dispatchedAt` | `DateTime!` | — |  |
| `lastObservedAt` | `DateTime!` | — |  |
| `privateExpiresAt` | `DateTime` | — |  |
| `cardCount` | `Int!` | — |  |
| `submissionCount` | `Int!` | — |  |
| `members` | `GenericScalar` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## GradingReturnBatchEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `observedAt` | `DateTime!` | — |  |
| `location` | `String!` | — |  |
| `publicMessage` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## GradingReturnBatchHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[GradingReturnBatchEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## GradingReturnBatchPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[GradingReturnBatch!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## GradingReturnBatchPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxEvents` | `Int!` | — |  |
| `closedRetentionDays` | `Int!` | — |  |
| `messageMaxLength` | `Int!` | — |  |

## GradingReturnBatchResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `batch` | `GradingReturnBatch` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## GradingReturnPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxRequestsPerSubmission` | `Int!` | — |  |
| `maxEvents` | `Int!` | — |  |
| `messageMaxLength` | `Int!` | — |  |
| `closedRetentionDays` | `Int!` | — |  |
| `isDemo` | `Boolean!` | — |  |

## GradingSubmission



| Field | Type | Default for input | Description |
|---|---|---|---|
| `resultIsDemo` | `Boolean!` | — |  |
| `id` | `ID!` | — |  |
| `cards` | `[SubmissionCard!]!` | — |  |
| `packageSnapshot` | `GenericScalar!` | — |  |
| `policySnapshot` | `GenericScalar!` | — |  |
| `feeTotal` | `GradingFeeTotal!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `canCancel` | `Boolean!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## GradingSubmissionEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `resultIsDemo` | `Boolean!` | — |  |
| `resultId` | `ID` | — |  |
| `receiptId` | `ID` | — |  |
| `batchId` | `ID` | — |  |
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `reason` | `String!` | — |  |
| `message` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## GradingSubmissionHistoryPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[GradingSubmissionEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## GradingSubmissionPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[GradingSubmissionSummary!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## GradingSubmissionPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `termsVersion` | `String!` | — |  |
| `intakeInstructions` | `String!` | — |  |
| `responsibilityNotice` | `String!` | — |  |
| `maxCards` | `Int!` | — |  |
| `maxOpenSubmissions` | `Int!` | — |  |
| `submissionsPerWindow` | `Int!` | — |  |
| `windowSeconds` | `Int!` | — |  |
| `pageSize` | `Int!` | — |  |
| `messageMaxLength` | `Int!` | — |  |

## GradingSubmissionSummary



| Field | Type | Default for input | Description |
|---|---|---|---|
| `resultIsDemo` | `Boolean!` | — |  |
| `id` | `ID!` | — |  |
| `packageCode` | `String!` | — |  |
| `cardCount` | `Int!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## HeldOrderFunds



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID` | — |  |
| `allocationId` | `ID` | — |  |
| `storeId` | `ID` | — |  |
| `orderId` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `amount` | `Decimal` | — |  |
| `currency` | `String!` | — |  |
| `buyerCompleted` | `Boolean!` | — |  |
| `sellersCompleted` | `Int!` | — |  |
| `sellersRequired` | `Int!` | — |  |
| `source` | `String!` | — |  |
| `bankTransferPerformed` | `Boolean!` | — |  |
| `pspHoldVerified` | `Boolean!` | — |  |
| `instructions` | `String!` | — |  |

## HoldingOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `holding` | `StorageHolding` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## ID

The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID.

## IdentityEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `revision` | `Int!` | — |  |
| `action` | `String!` | — |  |
| `status` | `String!` | — |  |
| `legalName` | `String!` | — |  |
| `country` | `String!` | — |  |
| `evidenceReference` | `UUID!` | — |  |
| `message` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `actorId` | `ID` | — |  |
| `evidenceImages` | `[IdentityEvidenceImage!]!` | — |  |

## IdentityEvidenceImage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `evidenceReference` | `UUID!` | — |  |
| `kind` | `String!` | — |  |
| `size` | `Int!` | — |  |
| `createdRevision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `url` | `String!` | — |  |

## IdentityImagesPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `uploadsEnabled` | `Boolean!` | — |  |
| `maxImages` | `Int!` | — |  |
| `submissionMaxBytes` | `Int!` | — |  |
| `imageInputMaxBytes` | `Int!` | — |  |
| `imageMaxPixels` | `Int!` | — |  |
| `imageMaxSide` | `Int!` | — |  |
| `imageMaxBytes` | `Int!` | — |  |

## IdentityOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `submission` | `IdentitySubmission` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## IdentityPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `submissions` | `[IdentitySubmission!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `UUID` | — |  |

## IdentityReviewPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxSubmissionsPerUser` | `Int!` | — |  |
| `maxUpdates` | `Int!` | — |  |
| `retentionDays` | `Int!` | — |  |
| `messageMaxLength` | `Int!` | — |  |

## IdentitySubmission



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `ownerId` | `ID` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `expiresAt` | `DateTime!` | — |  |
| `source` | `String!` | — |  |
| `officialIdentityVerified` | `Boolean!` | — |  |
| `legalName` | `String` | — |  |
| `country` | `String` | — |  |
| `evidenceReference` | `UUID` | — |  |
| `events` | `[IdentityEvent!]` | — |  |
| `evidenceImages` | `[IdentityEvidenceImage!]` | — |  |

## Int

The `Int` scalar type represents non-fractional signed whole numeric values. Int can represent values between -(2^31) and 2^31 - 1.

## IntakeImage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `kind` | `String!` | — |  |
| `cardReference` | `String!` | — |  |
| `url` | `String!` | — |  |
| `size` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## IntakeReceipt



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `submissionId` | `ID!` | — |  |
| `payload` | `GenericScalar!` | — |  |
| `observedIssues` | `[String!]!` | — |  |
| `unresolvedIssues` | `[String!]!` | — |  |
| `images` | `[IntakeImage!]!` | — |  |
| `recordedRevision` | `Int!` | — |  |
| `submissionRevision` | `Int!` | — |  |
| `submissionStatus` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## IntakeReceiptInput



| Field | Type | Default for input | Description |
|---|---|---|---|
| `handoverMethod` | `String!` | — |  |
| `receivedAt` | `DateTime!` | — |  |
| `packageCondition` | `String!` | — |  |
| `labelNote` | `String` | "" |  |
| `packingListPresent` | `Boolean!` | — |  |
| `documentNotes` | `String` | "" |  |
| `packageImageId` | `ID!` | — |  |
| `labelImageId` | `ID` | — |  |
| `packingListImageId` | `ID` | — |  |
| `cards` | `[ReceivedCardInput!]!` | — |  |
| `resolvedIssues` | `[String!]` | [] |  |
| `resolutionNote` | `String` | "" |  |

## IntakeReceiptPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[IntakeReceipt!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## IssueType

Stable issue code, severity, safe message and field-relative location.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `code` | `String!` | — |  |
| `severity` | `String!` | — |  |
| `field` | `String` | — |  |
| `message` | `String!` | — |  |
| `params` | `GenericScalar` | — |  |

## LengthPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `minLength` | `Int!` | — |  |
| `maxLength` | `Int!` | — |  |

## ListingCard



| Field | Type | Default for input | Description |
|---|---|---|---|
| `reference` | `String!` | — |  |
| `name` | `String!` | — |  |
| `outcome` | `String!` | — |  |
| `grade` | `String!` | — |  |
| `certificateNumber` | `String!` | — |  |
| `organization` | `String` | — |  |
| `certificateVerified` | `Boolean!` | — |  |

## ListingEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `message` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## ListingOffer



| Field | Type | Default for input | Description |
|---|---|---|---|
| `submissionId` | `ID!` | — |  |
| `resultId` | `ID!` | — |  |
| `submissionRevision` | `Int!` | — |  |
| `storeId` | `ID!` | — |  |
| `currency` | `String!` | — |  |
| `termsVersion` | `String!` | — |  |
| `terms` | `String!` | — |  |
| `offerDigest` | `String!` | — |  |
| `cards` | `[ListingCard!]!` | — |  |
| `conditions` | `[String!]!` | — |  |
| `languages` | `[String!]!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `publicationPerformed` | `Boolean!` | — |  |

## ListingOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `request` | `GradingListingRequest` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## ListingPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[GradingListingRequest!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `UUID` | — |  |

## ListingTerms



| Field | Type | Default for input | Description |
|---|---|---|---|
| `version` | `String!` | — |  |
| `notice` | `String!` | — |  |

## ManagedProductType

Desired state and synchronization status; desiredPrice is not a checkout quote.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `saleorId` | `ID` | — |  |
| `variantId` | `ID` | — |  |
| `name` | `String!` | — |  |
| `slug` | `String!` | — |  |
| `description` | `String!` | — |  |
| `productTypeId` | `String!` | — |  |
| `categoryId` | `String!` | — |  |
| `sku` | `String!` | — |  |
| `expectedCurrency` | `String` | — |  |
| `kind` | `String!` | — |  |
| `condition` | `String!` | — |  |
| `language` | `String!` | — |  |
| `tags` | `[String!]!` | — |  |
| `lowStockThreshold` | `Int` | — |  |
| `desiredPublished` | `Boolean!` | — |  |
| `syncStatus` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `desiredPrice` | `Decimal!` | — |  |
| `storeId` | `Int!` | — |  |

## ManagementAccess

Only permitted admins receive the external staff Dashboard URL.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `canManageStore` | `Boolean!` | — |  |
| `canManagePlatform` | `Boolean!` | — |  |
| `saleorDashboardUrl` | `String` | — |  |
| `sellerPublication` | `String!` | — |  |
| `allowedWarehouseIds` | `[ID!]!` | — |  |

## ManagementResult

An explicit desired-state save or sync result with safe errors.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `product` | `ManagedProductType` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## ManualOperationsPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |

## MarketplaceAuctionAction



`BID`, `REGISTER_LIMIT`, `RESOLVE_FAILURE`, `INVITE_SCO`, `CLOSE_UNSOLD`, `ACCEPT_SCO`, `DECLINE_SCO`, `PAY_SIMULATED`, `DISPUTE_PAYMENT`

## MarketplaceAuctionInput



| Field | Type | Default for input | Description |
|---|---|---|---|
| `title` | `String!` | — |  |
| `terms` | `String!` | — |  |
| `currency` | `String!` | — |  |
| `startingPrice` | `String!` | — |  |
| `bidIncrement` | `String!` | — |  |
| `buyerFee` | `String!` | — |  |
| `guaranteeAmount` | `String!` | — |  |
| `startsAt` | `String!` | — |  |
| `endsAt` | `String!` | — |  |
| `paymentHours` | `Int!` | — |  |

## MarketplaceAuctionResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `auction` | `GenericScalar` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## MemberOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `participant` | `DemoAuctionParticipant` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## MessageComplaint



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `complaint` | `Complaint` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## ModerationEventType



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `actorId` | `ID!` | — |  |
| `previousStatus` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `reason` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## ModerationHistoryPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `events` | `[ModerationEventType!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## Money

Exact decimal amount and ISO currency from Saleor.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `amount` | `Decimal!` | — |  |
| `currency` | `String!` | — |  |

## MultiShopPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `maxShops` | `Int!` | — |  |
| `quoteMinutes` | `Int!` | — |  |
| `termsVersion` | `String!` | — |  |
| `instructions` | `String!` | — |  |
| `currencies` | `[String!]!` | — |  |
| `allocationMethod` | `String!` | — |  |

## MultiShopQuote



| Field | Type | Default for input | Description |
|---|---|---|---|
| `paymentMethod` | `String!` | — |  |
| `expectedUpdatedAt` | `DateTime!` | — |  |
| `currency` | `String!` | — |  |
| `total` | `Money!` | — |  |
| `termsVersion` | `String!` | — |  |
| `instructions` | `String!` | — |  |
| `allocationMethod` | `String!` | — |  |
| `quoteDigest` | `String!` | — |  |
| `expiresAt` | `DateTime!` | — |  |
| `shops` | `[ShopQuotePart!]!` | — |  |

## MyProductReviewPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[MyPurchaseProductReview!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## MyProductReviewResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `recorded` | `Boolean!` | — |  |
| `review` | `MyPurchaseProductReview` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## MyPurchaseProductReview



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `productId` | `ID!` | — |  |
| `displayName` | `String!` | — |  |
| `stars` | `Int!` | — |  |
| `body` | `String!` | — |  |
| `verifiedPurchase` | `Boolean!` | — |  |
| `source` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `reply` | `ProductReviewResponse` | — |  |
| `orderId` | `ID!` | — |  |

## MyViolationReportPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `reports` | `[ViolationReportType!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## NativePaymentSource



| Field | Type | Default for input | Description |
|---|---|---|---|
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `availability` | `String!` | — |  |
| `isPaid` | `Boolean` | — |  |
| `chargeStatus` | `String` | — |  |
| `orderStatus` | `String` | — |  |
| `total` | `Money` | — |  |
| `totalCharged` | `Money` | — |  |
| `observedAt` | `DateTime` | — |  |
| `nativeUpdatedAt` | `DateTime` | — |  |

## NotificationCategory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `String!` | — |  |
| `label` | `String!` | — |  |
| `description` | `String!` | — |  |
| `totalCount` | `Int!` | — |  |
| `unreadCount` | `Int!` | — |  |
| `enabled` | `Boolean!` | — |  |

## NotificationPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[NotificationType!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endCursor` | `String` | — |  |
| `latestId` | `ID` | — |  |

## NotificationSort



`NEWEST`, `OLDEST`, `UNREAD_FIRST`

## NotificationSubscription



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `kind` | `String!` | — |  |
| `objectId` | `ID!` | — |  |
| `label` | `String!` | — |  |
| `target` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## NotificationSummary



| Field | Type | Default for input | Description |
|---|---|---|---|
| `unreadCount` | `Int!` | — |  |
| `latestId` | `ID` | — |  |
| `categories` | `[NotificationCategory!]!` | — |  |

## NotificationType



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `category` | `String!` | — |  |
| `kind` | `String!` | — |  |
| `title` | `String!` | — |  |
| `body` | `String!` | — |  |
| `target` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `readAt` | `DateTime` | — |  |

## OpenComplaint



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `complaint` | `Complaint` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## OperatorFuzcakeDelivery



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `entitlementId` | `ID!` | — |  |
| `storeName` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `deliveryRevision` | `Int!` | — |  |
| `fee` | `Money!` | — |  |
| `feeFinalized` | `Boolean!` | — |  |
| `feePayer` | `String!` | — |  |
| `feeNotice` | `String!` | — |  |
| `source` | `String!` | — |  |
| `isFuzcake` | `Boolean!` | — |  |
| `carrierVerified` | `Boolean!` | — |  |
| `nativeFulfillmentCreated` | `Boolean!` | — |  |
| `shipmentId` | `ID` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `events` | `[FuzcakeDeliveryEventView!]!` | — |  |
| `pickupAddress` | `GenericScalar!` | — |  |
| `destination` | `GenericScalar!` | — |  |
| `tariff` | `GenericScalar!` | — |  |

## OperatorFuzcakeDeliveryPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[OperatorFuzcakeDelivery!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## OperatorFuzcakeDeliveryResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `recorded` | `Boolean!` | — |  |
| `delivery` | `OperatorFuzcakeDelivery` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## OrderCancellationPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `messageMaxLength` | `Int!` | — |  |
| `maxOpenRequests` | `Int!` | — |  |
| `closedRetentionDays` | `Int!` | — |  |

## OrderOverview



| Field | Type | Default for input | Description |
|---|---|---|---|
| `scope` | `String!` | — |  |
| `storeId` | `ID` | — |  |
| `dateFrom` | `Date!` | — |  |
| `dateTo` | `Date!` | — |  |
| `timeZone` | `String!` | — |  |
| `timeBasis` | `String!` | — |  |
| `source` | `String!` | — |  |
| `grossValueBasis` | `String!` | — |  |
| `generatedAt` | `DateTime!` | — |  |
| `observedFrom` | `DateTime` | — |  |
| `observedTo` | `DateTime` | — |  |
| `orderCount` | `Int!` | — |  |
| `intentCount` | `Int` | — |  |
| `unresolvedIntentCount` | `Int` | — |  |
| `rejectedIntentCount` | `Int` | — |  |
| `demoHandoverCount` | `Int!` | — |  |
| `sandboxSucceededAttemptCount` | `Int` | — |  |
| `ordersOnCancellationHold` | `Int!` | — |  |
| `coverageComplete` | `Boolean!` | — |  |
| `warnings` | `[String!]!` | — |  |
| `currencyGroups` | `[ReportCurrencyGroup!]!` | — |  |
| `daily` | `[ReportDay!]!` | — |  |
| `settlementVerified` | `Boolean!` | — |  |

## OrderParticipant



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `storeId` | `ID!` | — |  |
| `storeName` | `String!` | — |  |

## OrderPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `deliveryEnabled` | `Boolean!` | — |  |
| `receiptEnabled` | `Boolean!` | — |  |
| `maxShipments` | `Int!` | — |  |
| `trackingMaxLength` | `Int!` | — |  |
| `codEnabled` | `Boolean!` | — |  |
| `historyEnabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxOrderLines` | `Int!` | — |  |
| `termsVersion` | `String!` | — |  |
| `codInstructions` | `String!` | — |  |

## OrderReportingPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `maxDays` | `Int!` | — |  |
| `maxOrders` | `Int!` | — |  |
| `maxSnapshotAgeHours` | `Int!` | — |  |
| `timeZone` | `String!` | — |  |

## OrderShipment



| Field | Type | Default for input | Description |
|---|---|---|---|
| `reference` | `String!` | — |  |
| `status` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `lines` | `[OrderShipmentLine!]!` | — |  |

## OrderShipmentLine



| Field | Type | Default for input | Description |
|---|---|---|---|
| `productName` | `String!` | — |  |
| `variantName` | `String!` | — |  |
| `sku` | `String` | — |  |
| `quantity` | `Int!` | — |  |
| `shippingRequired` | `Boolean!` | — |  |

## OrderShopPurchase



| Field | Type | Default for input | Description |
|---|---|---|---|
| `orderId` | `ID!` | — |  |
| `allocationId` | `ID` | — |  |
| `entitlementId` | `ID` | — |  |
| `storeId` | `ID!` | — |  |
| `storeName` | `String!` | — |  |
| `currency` | `String!` | — |  |
| `amount` | `Money` | — |  |
| `allocationSource` | `String!` | — |  |
| `paymentMethod` | `String!` | — |  |
| `placementState` | `String!` | — |  |
| `preparationStatus` | `String` | — |  |
| `deliveryStatus` | `String` | — |  |
| `shipmentRevision` | `Int` | — |  |
| `receipt` | `ShopReceipt` | — |  |
| `walletPayment` | `WalletOrderPaymentView` | — |  |
| `heldFunds` | `HeldOrderFunds` | — |  |

## OwnerPaymentOverview



| Field | Type | Default for input | Description |
|---|---|---|---|
| `walletAllocations` | `[WalletOrderPaymentView!]` | — |  |
| `walletCredit` | `WalletOrderPaymentView` | — |  |
| `orderId` | `ID!` | — |  |
| `placementState` | `String!` | — |  |
| `originalTotal` | `Money!` | — |  |
| `source` | `String!` | — |  |
| `asOf` | `DateTime!` | — |  |
| `native` | `NativePaymentSource!` | — |  |
| `codCash` | `CashPaymentSource!` | — |  |
| `vnpaySandbox` | `SandboxPaymentSource!` | — |  |
| `requiresReview` | `Boolean!` | — |  |
| `reviewReasons` | `[String!]!` | — |  |
| `attentionReasons` | `[String!]!` | — |  |
| `refreshRecommended` | `Boolean!` | — |  |

## PaymentOverviewResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `overview` | `OwnerPaymentOverview` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## PhoneDemoChallenge



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `clientReference` | `UUID!` | — |  |
| `status` | `String!` | — |  |
| `phoneMasked` | `String!` | — |  |
| `expiresAt` | `DateTime!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `verifiedAt` | `DateTime` | — |  |
| `attemptsRemaining` | `Int!` | — |  |
| `digits` | `Int!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `realSmsSent` | `Boolean!` | — |  |

## PhoneDemoOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `challenge` | `PhoneDemoChallenge` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## PhoneDemoPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `realSmsEnabled` | `Boolean!` | — |  |
| `digits` | `Int!` | — |  |
| `codeSeconds` | `Int!` | — |  |
| `proofSeconds` | `Int!` | — |  |
| `cooldownSeconds` | `Int!` | — |  |

## PhoneDemoState



| Field | Type | Default for input | Description |
|---|---|---|---|
| `phonePresent` | `Boolean!` | — |  |
| `realPhoneVerified` | `Boolean!` | — |  |
| `demoPhoneVerified` | `Boolean!` | — |  |
| `demoVerifiedAt` | `DateTime` | — |  |
| `demoExpiresAt` | `DateTime` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `challenge` | `PhoneDemoChallenge` | — |  |

## PlaceOrderResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `placement` | `BuyerOrderPlacement` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## PlanEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `action` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `configuration` | `AuctionConfiguration!` | — |  |
| `productSnapshot` | `GenericScalar!` | — |  |
| `message` | `String!` | — |  |
| `actorId` | `ID` | — |  |
| `createdAt` | `DateTime!` | — |  |

## PlanOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `plan` | `AuctionPlan` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## PlanPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[AuctionPlan!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## PlatformOrder



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `number` | `String` | — |  |
| `state` | `String!` | — |  |
| `nativeStatus` | `String` | — |  |
| `paymentMethod` | `String!` | — |  |
| `isPaid` | `Boolean` | — |  |
| `total` | `Money!` | — |  |
| `buyerName` | `String!` | — |  |
| `buyerUsername` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `observedAt` | `DateTime` | — |  |
| `attentionReasons` | `[String!]!` | — |  |
| `clientReference` | `UUID!` | — |  |
| `failureCode` | `String!` | — |  |
| `order` | `BuyerOrder` | — |  |
| `sellers` | `[PlatformOrderSeller!]!` | — |  |
| `canManageCancellations` | `Boolean!` | — |  |
| `canManageShipments` | `Boolean!` | — |  |

## PlatformOrderCounts



| Field | Type | Default for input | Description |
|---|---|---|---|
| `total` | `Int!` | — |  |
| `pending` | `Int!` | — |  |
| `reviewRequired` | `Int!` | — |  |
| `unconfirmed` | `Int!` | — |  |
| `canceled` | `Int!` | — |  |

## PlatformOrderPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[PlatformOrderSummary!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## PlatformOrderSeller



| Field | Type | Default for input | Description |
|---|---|---|---|
| `isDemo` | `Boolean!` | — |  |
| `source` | `String!` | — |  |
| `id` | `ID!` | — |  |
| `storeName` | `String!` | — |  |
| `sellerName` | `String!` | — |  |
| `status` | `String!` | — |  |
| `quantity` | `Int!` | — |  |
| `carrier` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `lines` | `[BuyerOrderLine!]!` | — |  |

## PlatformOrderSummary



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `number` | `String` | — |  |
| `state` | `String!` | — |  |
| `nativeStatus` | `String` | — |  |
| `paymentMethod` | `String!` | — |  |
| `isPaid` | `Boolean` | — |  |
| `total` | `Money!` | — |  |
| `buyerName` | `String!` | — |  |
| `buyerUsername` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `observedAt` | `DateTime` | — |  |
| `attentionReasons` | `[String!]!` | — |  |

## PreviewHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `status` | `String!` | — |  |
| `reason` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `actorId` | `ID` | — |  |
| `createdAt` | `DateTime!` | — |  |

## PreviewProduct



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `name` | `String!` | — |  |
| `slug` | `String!` | — |  |
| `thumbnailUrl` | `String` | — |  |

## PreviewResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `quote` | `CodPostingQuote` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## PreviewStore



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `name` | `String!` | — |  |
| `slug` | `String!` | — |  |

## PrivateAuctionPreview



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `planId` | `ID!` | — |  |
| `planRevision` | `Int!` | — |  |
| `ownerId` | `ID` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `configuration` | `AuctionConfiguration!` | — |  |
| `productSnapshot` | `GenericScalar!` | — |  |
| `events` | `[PreviewHistory!]!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `biddingEnabled` | `Boolean!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## PrivateProductReviewPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[PurchaseProductReview!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## Product

Published channel product with optional image, category and price range.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `name` | `String!` | — |  |
| `slug` | `String!` | — |  |
| `description` | `String` | — |  |
| `category` | `Category` | — |  |
| `media` | `[ProductMedia!]` | — |  |
| `thumbnailUrl` | `String` | — |  |
| `thumbnailAlt` | `String` | — |  |
| `priceFrom` | `Money` | — |  |
| `priceTo` | `Money` | — |  |
| `variants` | `[Variant!]` | — |  |
| `availability` | `AvailabilityStatus` | — |  |
| `store` | `ProductStore` | — |  |

## ProductCommentPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `comments` | `[ProductCommentType!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## ProductCommentPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `moderationRequired` | `Boolean!` | — |  |
| `bodyMaxLength` | `Int!` | — |  |
| `postsPerWindow` | `Int!` | — |  |
| `windowSeconds` | `Int!` | — |  |

## ProductCommentType



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `productId` | `ID!` | — |  |
| `parentId` | `ID` | — |  |
| `body` | `String` | — |  |
| `authorLabel` | `String!` | — |  |
| `sellerReply` | `Boolean!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## ProductEdge

Opaque Saleor cursor and normalized product.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `cursor` | `String!` | — |  |
| `node` | `Product!` | — |  |

## ProductInput

Optional patch fields; create requires name, productTypeId, sku and price.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `name` | `String` | — |  |
| `slug` | `String` | — |  |
| `description` | `String` | — |  |
| `productTypeId` | `ID` | — |  |
| `categoryId` | `ID` | — |  |
| `sku` | `String` | — |  |
| `price` | `Decimal` | — |  |
| `kind` | `ProductKind` | — |  |
| `condition` | `CardCondition` | — |  |
| `language` | `ProductLanguage` | — |  |
| `tags` | `[String!]` | — |  |
| `desiredPublished` | `Boolean` | — |  |
| `lowStockThreshold` | `Int` | — |  |

## ProductKind

An enumeration.

`SINGLE`, `SEALED`, `ACCESSORY`

## ProductLanguage

An enumeration.

`ENGLISH`, `JAPANESE`, `KOREAN`, `CHINESE`, `OTHER`

## ProductManagementPolicy

Read-only client guidance; permission and ownership are always checked again.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `nameMaxLength` | `Int!` | — |  |
| `descriptionMaxLength` | `Int!` | — |  |
| `maxTags` | `Int!` | — |  |
| `tagMaxLength` | `Int!` | — |  |
| `maxImages` | `Int!` | — |  |
| `imageMaxBytes` | `Int!` | — |  |
| `defaultKind` | `String!` | — |  |
| `defaultCondition` | `String!` | — |  |
| `defaultLanguage` | `String!` | — |  |
| `kinds` | `[String!]!` | — |  |
| `conditions` | `[String!]!` | — |  |
| `languages` | `[String!]!` | — |  |

## ProductMedia

Public product gallery entry, with optional accessibility text.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `url` | `String!` | — |  |
| `alt` | `String` | — |  |
| `contentType` | `String` | — |  |

## ProductOrder

Allowlisted native channel sorting; no invented popularity ranking.

`NAME_ASC`, `NAME_DESC`, `PRICE_ASC`, `PRICE_DESC`, `RECENTLY_PUBLISHED`

## ProductPage

Cursor pagination without relying on expensive total counts.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `edges` | `[ProductEdge!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `totalCount` | `Int` | — |  |
| `endCursor` | `String` | — |  |

## ProductRatingBucket



| Field | Type | Default for input | Description |
|---|---|---|---|
| `stars` | `Int!` | — |  |
| `count` | `Int!` | — |  |

## ProductReviewAudit



| Field | Type | Default for input | Description |
|---|---|---|---|
| `revision` | `Int!` | — |  |
| `kind` | `String!` | — |  |
| `reason` | `String!` | — |  |
| `displayName` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## ProductReviewEligibility



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[ReviewableProduct!]!` | — |  |
| `deadline` | `DateTime` | — |  |
| `expired` | `Boolean!` | — |  |
| `receiptRequired` | `Boolean!` | — |  |

## ProductReviewPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[PurchaseProductReview!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `page` | `Int!` | — |  |
| `pageSize` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |

## ProductReviewResponse



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `displayName` | `String!` | — |  |
| `body` | `String!` | — |  |
| `status` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## ProductReviewResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `recorded` | `Boolean!` | — |  |
| `review` | `PurchaseProductReview` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## ProductReviewSummary



| Field | Type | Default for input | Description |
|---|---|---|---|
| `productId` | `ID!` | — |  |
| `reviewCount` | `Int!` | — |  |
| `averageStars` | `Decimal` | — |  |
| `distribution` | `[ProductRatingBucket!]!` | — |  |
| `source` | `String!` | — |  |

## ProductReviewsPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `bodyMaxLength` | `Int!` | — |  |
| `replyMaxLength` | `Int!` | — |  |
| `maxEvents` | `Int!` | — |  |

## ProductSeller

Public seller identity only; no email, phone or private account state.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `displayName` | `String!` | — |  |
| `username` | `String!` | — |  |

## ProductStockFilter

An enumeration.

`IN_STOCK`, `OUT_OF_STOCK`

## ProductStore

Authoritative active storefront attached to a published managed product.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `name` | `String!` | — |  |
| `slug` | `String!` | — |  |
| `description` | `String!` | — |  |
| `seller` | `ProductSeller!` | — |  |

## PublicAuctionPreview



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `title` | `String!` | — |  |
| `currency` | `String!` | — |  |
| `startsAt` | `DateTime!` | — |  |
| `endsAt` | `DateTime!` | — |  |
| `store` | `PreviewStore!` | — |  |
| `product` | `PreviewProduct!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `biddingEnabled` | `Boolean!` | — |  |
| `inventoryReserved` | `Boolean!` | — |  |
| `guaranteeVerified` | `Boolean!` | — |  |
| `approvalScope` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `configuration` | `AuctionConfiguration!` | — |  |

## PublicConfig



| Field | Type | Default for input | Description |
|---|---|---|---|
| `directMessaging` | `DirectMessagingPolicy!` | — |  |
| `walletPayments` | `WalletPaymentsPolicy!` | — |  |
| `productReviews` | `ProductReviewsPolicy!` | — |  |
| `fuzcakeDelivery` | `FuzcakeDeliveryPolicy!` | — |  |
| `carrierChanges` | `CarrierChangesPolicy!` | — |  |
| `accountLabel` | `String!` | — |  |
| `catalogBrowsing` | `CatalogBrowsingPolicy!` | — |  |
| `sellerDelivery` | `ManualOperationsPolicy!` | — |  |
| `notifications` | `ManualOperationsPolicy!` | — |  |
| `marketplaceAuctions` | `ManualOperationsPolicy!` | — |  |
| `gradingListings` | `GradingListingPolicy!` | — |  |
| `warehouse` | `WarehousePolicy!` | — |  |
| `manualOperations` | `ManualOperationsPolicy!` | — |  |
| `commentBlocking` | `CommentBlockingPolicy!` | — |  |
| `gradingReturns` | `GradingReturnPolicy!` | — |  |
| `auctionSimulation` | `AuctionSimulationPolicy!` | — |  |
| `auctionPreviews` | `AuctionPreviewPolicy!` | — |  |
| `auctionPlans` | `AuctionPlanPolicy!` | — |  |
| `identityImages` | `IdentityImagesPolicy!` | — |  |
| `identityReview` | `IdentityReviewPolicy!` | — |  |
| `phoneDemo` | `PhoneDemoPolicy!` | — |  |
| `orderReporting` | `OrderReportingPolicy!` | — |  |
| `sellerOrders` | `SellerOrderPolicy!` | — |  |
| `orderCancellations` | `OrderCancellationPolicy!` | — |  |
| `sellerReviews` | `SellerReviewPolicy!` | — |  |
| `gradingResults` | `GradingResultPolicy!` | — |  |
| `demoShipping` | `DemoShippingPolicy!` | — |  |
| `vnpaySandbox` | `SandboxPaymentPolicy!` | — |  |
| `orders` | `OrderPolicy!` | — |  |
| `gradingCases` | `GradingCasePolicy!` | — |  |
| `gradingReturnBatches` | `GradingReturnBatchPolicy!` | — |  |
| `gradingBatches` | `GradingBatchPolicy!` | — |  |
| `gradingReceipts` | `GradingReceiptPolicy!` | — |  |
| `gradingSubmissions` | `GradingSubmissionPolicy!` | — |  |
| `gradingGuide` | `GradingGuidePolicy!` | — |  |
| `buyingRequests` | `BuyingRequestPolicy!` | — |  |
| `checkoutPreparation` | `CheckoutPreparationPolicy!` | — |  |
| `sellerOnboarding` | `SellerOnboardingPolicy!` | — |  |
| `storeStatus` | `StoreStatusPolicy!` | — |  |
| `storeLogos` | `StoreLogoPolicy!` | — |  |
| `reporting` | `ReportingPolicy!` | — |  |
| `version` | `String!` | — |  |
| `featuredProductsEnabled` | `Boolean!` | — |  |
| `productComments` | `ProductCommentPolicy!` | — |  |
| `productManagement` | `ProductManagementPolicy!` | — |  |
| `displayName` | `LengthPolicy!` | — |  |
| `username` | `LengthPolicy!` | — |  |
| `password` | `LengthPolicy!` | — |  |
| `registration` | `RegistrationPolicy!` | — |  |
| `cart` | `CartPolicy!` | — |  |
| `usernameGuidance` | `String!` | — |  |
| `usernamePresets` | `[String!]!` | — |  |

## PublicPreviewPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[PublicPreviewSummary!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `UUID` | — |  |

## PublicPreviewSummary



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `title` | `String!` | — |  |
| `currency` | `String!` | — |  |
| `startsAt` | `DateTime!` | — |  |
| `endsAt` | `DateTime!` | — |  |
| `store` | `PreviewStore!` | — |  |
| `product` | `PreviewProduct!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `biddingEnabled` | `Boolean!` | — |  |
| `inventoryReserved` | `Boolean!` | — |  |
| `guaranteeVerified` | `Boolean!` | — |  |
| `approvalScope` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## PublicationOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `publication` | `PrivateAuctionPreview` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## PublishStoreNewsResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `news` | `StoreNewsType` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## PurchaseProductReview



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `productId` | `ID!` | — |  |
| `displayName` | `String!` | — |  |
| `stars` | `Int!` | — |  |
| `body` | `String!` | — |  |
| `verifiedPurchase` | `Boolean!` | — |  |
| `source` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `reply` | `ProductReviewResponse` | — |  |

## ReceiptResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `receipt` | `IntakeReceipt` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## ReceivedCardInput



| Field | Type | Default for input | Description |
|---|---|---|---|
| `reference` | `String!` | — |  |
| `declaredReference` | `String` | — |  |
| `name` | `String!` | — |  |
| `setName` | `String` | "" |  |
| `number` | `String` | "" |  |
| `language` | `String` | "" |  |
| `notes` | `String` | "" |  |
| `condition` | `String!` | — |  |
| `identityMatches` | `Boolean!` | — |  |
| `frontImageId` | `ID!` | — |  |
| `backImageId` | `ID!` | — |  |

## RecordGradingResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `result` | `AdminGradingResult` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## RecordManualGradingResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `result` | `AdminGradingResult` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## RefreshMyOrder



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `order` | `BuyerOrder` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## RefreshMyOrderDelivery



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `delivery` | `BuyerOrderDelivery` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## RefreshPlatformOrder



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `order` | `PlatformOrder` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## RefreshSellerCancellationOrder



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `order` | `SellerCancellationOrder` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## RegistrationPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `emailRequired` | `Boolean!` | — |  |
| `emailEnabled` | `Boolean!` | — |  |
| `phoneEnabled` | `Boolean!` | — |  |
| `phoneRequired` | `Boolean!` | — |  |
| `emailVerificationRequired` | `Boolean!` | — |  |
| `phoneVerificationRequired` | `Boolean!` | — |  |

## ReportCurrencyGroup



| Field | Type | Default for input | Description |
|---|---|---|---|
| `currency` | `String!` | — |  |
| `orderCount` | `Int!` | — |  |
| `fullyPaidOrderCount` | `Int!` | — |  |
| `partiallyChargedOrderCount` | `Int!` | — |  |
| `returnedOrderCount` | `Int!` | — |  |
| `paymentReviewOrderCount` | `Int!` | — |  |
| `missingLineSnapshotCount` | `Int!` | — |  |
| `missingPaidLineSnapshotCount` | `Int!` | — |  |
| `staleOrderCount` | `Int!` | — |  |
| `observedGrossValue` | `Decimal` | — |  |
| `fullyPaidOrderGrossValue` | `Decimal` | — |  |
| `observedNativeChargedAmount` | `Decimal` | — |  |
| `lineQuantity` | `Int` | — |  |
| `statusCounts` | `[ReportStatusCount!]!` | — |  |

## ReportDay



| Field | Type | Default for input | Description |
|---|---|---|---|
| `date` | `Date!` | — |  |
| `currencyGroups` | `[ReportCurrencyGroup!]!` | — |  |

## ReportDecisionPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `events` | `[ReportDecisionType!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## ReportDecisionType



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `actorId` | `ID!` | — |  |
| `previousStatus` | `String!` | — |  |
| `status` | `String!` | — |  |
| `reason` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## ReportStatusCount



| Field | Type | Default for input | Description |
|---|---|---|---|
| `status` | `String!` | — |  |
| `count` | `Int!` | — |  |

## ReportingPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `proposalReportsEnabled` | `Boolean!` | — |  |
| `certificateReportsEnabled` | `Boolean!` | — |  |
| `enabled` | `Boolean!` | — |  |
| `detailsMaxLength` | `Int!` | — |  |
| `reportsPerWindow` | `Int!` | — |  |
| `windowSeconds` | `Int!` | — |  |
| `retentionDays` | `Int!` | — |  |

## ReputationBucket



| Field | Type | Default for input | Description |
|---|---|---|---|
| `stars` | `Int!` | — |  |
| `count` | `Int!` | — |  |

## Result

Expected failures return issues; successful commands return ok=true.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `user` | `UserType` | — |  |
| `errors` | `[IssueType!]!` | — |  |
| `warnings` | `[IssueType!]!` | — |  |

## ResultCard



| Field | Type | Default for input | Description |
|---|---|---|---|
| `reference` | `String!` | — |  |
| `name` | `String!` | — |  |
| `outcome` | `String!` | — |  |
| `grade` | `String!` | — |  |
| `certificateNumber` | `String!` | — |  |
| `identityMatches` | `Boolean!` | — |  |
| `reason` | `String!` | — |  |
| `notes` | `String!` | — |  |
| `received` | `Boolean!` | — |  |
| `certificateVerified` | `Boolean!` | — |  |

## ResultCardInput



| Field | Type | Default for input | Description |
|---|---|---|---|
| `reference` | `String!` | — |  |
| `outcome` | `String!` | — |  |
| `identityMatches` | `Boolean!` | — |  |
| `grade` | `String` | "" |  |
| `certificateNumber` | `String` | "" |  |
| `reason` | `String` | "" |  |
| `notes` | `String` | "" |  |

## ResultDecision



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `resultId` | `ID!` | — |  |
| `submissionId` | `ID!` | — |  |
| `decision` | `String!` | — |  |
| `requestedAction` | `String` | — |  |
| `actionExecuted` | `Boolean!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `message` | `String!` | — |  |
| `submissionRevision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## ResultIssue



| Field | Type | Default for input | Description |
|---|---|---|---|
| `reference` | `String!` | — |  |
| `code` | `String!` | — |  |

## ReturnAddress



| Field | Type | Default for input | Description |
|---|---|---|---|
| `recipient` | `String!` | — |  |
| `phoneNumber` | `String!` | — |  |
| `company` | `String!` | — |  |
| `streetLine1` | `String!` | — |  |
| `streetLine2` | `String!` | — |  |
| `city` | `String!` | — |  |
| `district` | `String!` | — |  |
| `region` | `String!` | — |  |
| `postalCode` | `String!` | — |  |
| `country` | `String!` | — |  |
| `deliveryNote` | `String!` | — |  |

## ReturnEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `evidenceReference` | `UUID` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `observedAt` | `DateTime!` | — |  |
| `location` | `String!` | — |  |
| `message` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `actorId` | `ID` | — |  |

## ReturnOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `request` | `GradingReturn` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## ReturnPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[GradingReturn!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## ReviewOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `review` | `TransactionSellerReview` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## ReviewResponse



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `body` | `String!` | — |  |
| `status` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## ReviewableProduct



| Field | Type | Default for input | Description |
|---|---|---|---|
| `productId` | `ID!` | — |  |
| `productName` | `String!` | — |  |
| `reviewed` | `Boolean!` | — |  |
| `deadline` | `DateTime` | — |  |
| `expired` | `Boolean` | — |  |

## ReviewableStore



| Field | Type | Default for input | Description |
|---|---|---|---|
| `storeId` | `ID!` | — |  |
| `storeName` | `String!` | — |  |
| `alreadyReviewed` | `Boolean!` | — |  |

## SandboxPaymentPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `expiryMinutes` | `Int!` | — |  |

## SandboxPaymentSource



| Field | Type | Default for input | Description |
|---|---|---|---|
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `availability` | `String!` | — |  |
| `attemptCount` | `Int` | — |  |
| `pendingCount` | `Int` | — |  |
| `expiredPendingCount` | `Int` | — |  |
| `succeededCount` | `Int` | — |  |
| `failedCount` | `Int` | — |  |
| `reviewRequiredCount` | `Int` | — |  |
| `latestId` | `ID` | — |  |
| `latestStatus` | `String` | — |  |
| `latestExpired` | `Boolean` | — |  |
| `latestAmount` | `Money` | — |  |
| `observedAt` | `DateTime` | — |  |

## SandboxPaymentType



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `reference` | `String!` | — |  |
| `provider` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `status` | `String!` | — |  |
| `amount` | `Money!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `expiresAt` | `DateTime!` | — |  |
| `expired` | `Boolean!` | — |  |
| `callbackAt` | `DateTime` | — |  |
| `paidAt` | `DateTime` | — |  |
| `responseCode` | `String` | — |  |
| `transactionStatus` | `String` | — |  |
| `bankCode` | `String` | — |  |
| `paymentUrl` | `String` | — |  |

## SaveGradingPackage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `package` | `GradingPackage` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## SellerApplicationHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `application` | `SellerApplicationState!` | — |  |
| `events` | `[SellerApplicationHistoryEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## SellerApplicationHistoryEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `action` | `String!` | — |  |
| `previousStatus` | `String!` | — |  |
| `status` | `String!` | — |  |
| `message` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `submissionVersion` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## SellerApplicationQueuePage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[SellerApplicationState!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## SellerApplicationState



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `submissionVersion` | `Int!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## SellerApplicationType

Private onboarding details visible to the owner or authorized reviewer.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `storeName` | `String!` | — |  |
| `legalName` | `String!` | — |  |
| `businessRegistration` | `String!` | — |  |
| `country` | `String!` | — |  |
| `description` | `String!` | — |  |
| `evidenceReference` | `String!` | — |  |
| `status` | `StoresSellerApplicationStatusChoices!` | — |  |
| `decisionReason` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `submissionVersion` | `Int!` | — |  |
| `reviewedAt` | `DateTime` | — |  |
| `submittedAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## SellerApplicationVersionResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `application` | `SellerApplicationState` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## SellerCancellationOrder



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `storeId` | `ID!` | — |  |
| `number` | `String!` | — |  |
| `nativeStatus` | `String!` | — |  |
| `orderUpdatedAt` | `DateTime!` | — |  |
| `observedAt` | `DateTime!` | — |  |
| `canRequest` | `Boolean!` | — |  |
| `source` | `String!` | — |  |

## SellerCancellationOrders



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[SellerCancellationOrder!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## SellerDeliveryInput



| Field | Type | Default for input | Description |
|---|---|---|---|
| `name` | `String!` | — |  |
| `carrierCode` | `String!` | — |  |
| `feePayer` | `String!` | — |  |
| `instructions` | `String!` | — |  |
| `active` | `Boolean!` | — |  |

## SellerFuzcakeDelivery



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `entitlementId` | `ID!` | — |  |
| `storeName` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `deliveryRevision` | `Int!` | — |  |
| `fee` | `Money!` | — |  |
| `feeFinalized` | `Boolean!` | — |  |
| `feePayer` | `String!` | — |  |
| `feeNotice` | `String!` | — |  |
| `source` | `String!` | — |  |
| `isFuzcake` | `Boolean!` | — |  |
| `carrierVerified` | `Boolean!` | — |  |
| `nativeFulfillmentCreated` | `Boolean!` | — |  |
| `shipmentId` | `ID` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `events` | `[FuzcakeDeliveryEventView!]!` | — |  |
| `pickupAddress` | `GenericScalar!` | — |  |

## SellerFuzcakeDeliveryPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[SellerFuzcakeDelivery!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## SellerInput

Required store and legal names; supporting identity evidence is optional.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `storeName` | `String!` | — |  |
| `legalName` | `String!` | — |  |
| `businessRegistration` | `String` | — |  |
| `country` | `String` | — |  |
| `description` | `String` | — |  |
| `evidenceReference` | `String` | — |  |

## SellerOnboardingPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `retentionDays` | `Int!` | — |  |
| `reviewsPerWindow` | `Int!` | — |  |
| `windowSeconds` | `Int!` | — |  |

## SellerOrder



| Field | Type | Default for input | Description |
|---|---|---|---|
| `deliveryRevision` | `Int!` | — |  |
| `selectedCarrierCode` | `String!` | — |  |
| `selectedCarrierName` | `String!` | — |  |
| `deliveryOptionName` | `String!` | — |  |
| `deliveryInstructions` | `String!` | — |  |
| `deliveryFeeNotice` | `String!` | — |  |
| `deliveryFeePayer` | `String!` | — |  |
| `handoverReference` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `itemCount` | `Int!` | — |  |
| `carrierFeeExternal` | `Boolean!` | — |  |
| `carrier` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `displayStatus` | `String!` | — |  |
| `shippingFee` | `Decimal` | — |  |
| `shippingCurrency` | `String!` | — |  |
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `storeId` | `ID!` | — |  |
| `number` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `snapshotRevision` | `Int!` | — |  |
| `hasSnapshot` | `Boolean!` | — |  |
| `lines` | `[BuyerOrderLine!]!` | — |  |
| `nativeStatus` | `String!` | — |  |
| `observedAt` | `DateTime` | — |  |
| `source` | `String!` | — |  |
| `lineSource` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `nativeWritePerformed` | `Boolean!` | — |  |
| `holdReasons` | `[String!]!` | — |  |
| `canAdvance` | `Boolean!` | — |  |
| `shipmentId` | `ID` | — |  |

## SellerOrderOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `order` | `SellerOrder` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## SellerOrderPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxLines` | `Int!` | — |  |
| `messageMaxLength` | `Int!` | — |  |

## SellerOrderSummary



| Field | Type | Default for input | Description |
|---|---|---|---|
| `total` | `Int!` | — |  |
| `new` | `Int!` | — |  |
| `preparing` | `Int!` | — |  |
| `ready` | `Int!` | — |  |
| `handedOver` | `Int!` | — |  |
| `reviewRequired` | `Int!` | — |  |

## SellerOrdersPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[SellerOrder!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## SellerReputation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `storeId` | `ID!` | — |  |
| `reviewCount` | `Int!` | — |  |
| `averageStars` | `Decimal` | — |  |
| `distribution` | `[ReputationBucket!]!` | — |  |
| `source` | `String!` | — |  |

## SellerReviewPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[TransactionSellerReview!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## SellerReviewPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `bodyMaxLength` | `Int!` | — |  |
| `pageSize` | `Int!` | — |  |
| `maxUpdates` | `Int!` | — |  |

## SellerWorkEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `snapshotRevision` | `Int!` | — |  |
| `snapshot` | `GenericScalar!` | — |  |
| `message` | `String!` | — |  |
| `internalNote` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## SessionOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `session` | `DemoAuctionSession` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## SetAccountActive



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `account` | `AdminAccount` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## ShipmentOrderPage

Minimal native-linked order discovery for operator recordkeeping.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[DemoOrderSummary!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## ShipmentRecord

Actual operator-reported events; never a carrier booking or native fulfillment assertion.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `carrierVerified` | `Boolean!` | — |  |
| `nativeFulfillmentCreated` | `Boolean!` | — |  |
| `storeId` | `ID` | — |  |
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `carrier` | `String!` | — |  |
| `trackingNumber` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `events` | `[ShipmentRecordEvent!]!` | — |  |
| `handoverReference` | `String` | — |  |

## ShipmentRecordEvent

Actual operator timeline with role-restricted audit references.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `evidenceReference` | `UUID` | — |  |
| `id` | `ID!` | — |  |
| `revision` | `Int!` | — |  |
| `status` | `String!` | — |  |
| `location` | `String!` | — |  |
| `message` | `String!` | — |  |
| `occurredAt` | `DateTime!` | — |  |
| `recordedAt` | `DateTime!` | — |  |
| `actorId` | `ID` | — |  |

## ShipmentRecordOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `shipment` | `ShipmentRecord` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## ShopQuotePart



| Field | Type | Default for input | Description |
|---|---|---|---|
| `storeId` | `ID!` | — |  |
| `storeName` | `String!` | — |  |
| `quantity` | `Int!` | — |  |
| `amount` | `Money!` | — |  |
| `merchandise` | `Money!` | — |  |
| `originalGross` | `Money!` | — |  |
| `adjustment` | `Money!` | — |  |
| `nativeShipping` | `Money!` | — |  |
| `deliveryName` | `String!` | — |  |
| `feePayer` | `String!` | — |  |

## ShopReceipt



| Field | Type | Default for input | Description |
|---|---|---|---|
| `orderId` | `ID!` | — |  |
| `entitlementId` | `ID!` | — |  |
| `storeId` | `ID!` | — |  |
| `confirmed` | `Boolean!` | — |  |
| `confirmedAt` | `DateTime` | — |  |
| `shipmentRevision` | `Int` | — |  |
| `reviewWindowDays` | `Int` | — |  |
| `source` | `String!` | — |  |

## StartVnpaySandboxPayment



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `payment` | `SandboxPaymentType` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## StorageCard



| Field | Type | Default for input | Description |
|---|---|---|---|
| `reference` | `String!` | — |  |
| `name` | `String!` | — |  |
| `outcome` | `String!` | — |  |
| `grade` | `String!` | — |  |
| `certificateNumber` | `String!` | — |  |
| `certificateVerified` | `Boolean!` | — |  |

## StorageContract



| Field | Type | Default for input | Description |
|---|---|---|---|
| `feeBasis` | `String!` | — |  |
| `termsVersion` | `String!` | — |  |
| `terms` | `String!` | — |  |
| `currency` | `String!` | — |  |
| `dailyFee` | `String!` | — |  |
| `initialDays` | `Int!` | — |  |
| `freeDays` | `Int!` | — |  |
| `initialFee` | `String!` | — |  |
| `maxExtensionDays` | `Int!` | — |  |
| `maxTotalDays` | `Int!` | — |  |
| `maxExtensions` | `Int!` | — |  |
| `maxEvents` | `Int!` | — |  |

## StorageEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `action` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `extensionId` | `UUID` | — |  |
| `endsAt` | `DateTime` | — |  |
| `agreedFeeTotal` | `String!` | — |  |
| `occurredAt` | `DateTime!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `message` | `String!` | — |  |

## StorageExtension



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `UUID!` | — |  |
| `days` | `Int!` | — |  |
| `fee` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `originalEndsAt` | `DateTime!` | — |  |
| `proposedEndsAt` | `DateTime!` | — |  |
| `message` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `closedAt` | `DateTime` | — |  |

## StorageHolding



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `submissionId` | `ID!` | — |  |
| `resultId` | `ID!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `currency` | `String!` | — |  |
| `agreedFeeTotal` | `String!` | — |  |
| `totalDays` | `Int!` | — |  |
| `storedAt` | `DateTime` | — |  |
| `endsAt` | `DateTime` | — |  |
| `lastObservedAt` | `DateTime` | — |  |
| `overdue` | `Boolean!` | — |  |
| `closedAt` | `DateTime` | — |  |
| `privateExpiresAt` | `DateTime` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `paymentCollected` | `Boolean!` | — |  |
| `automaticOverdueFee` | `Boolean!` | — |  |
| `contract` | `StorageContract` | — |  |
| `cards` | `[StorageCard!]` | — |  |
| `extensions` | `[StorageExtension!]` | — |  |
| `events` | `[StorageEvent!]` | — |  |

## StorageOffer



| Field | Type | Default for input | Description |
|---|---|---|---|
| `submissionId` | `ID!` | — |  |
| `resultId` | `ID!` | — |  |
| `submissionRevision` | `Int!` | — |  |
| `contract` | `StorageContract!` | — |  |
| `termsDigest` | `String!` | — |  |
| `source` | `String!` | — |  |
| `isDemo` | `Boolean!` | — |  |
| `paymentCollected` | `Boolean!` | — |  |

## StoragePage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[StorageHolding!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## StoreDirectoryOrder

An enumeration.

`DIRECTORY`, `NAME_ASC`, `NAME_DESC`, `NEWEST`

## StoreDirectoryPage

Bounded public directory with an actual lookahead, never a guessed count.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `stores` | `[StoreType!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `Int` | — |  |
| `endCursor` | `String` | — |  |
| `totalCount` | `Int` | — |  |

## StoreInput

Optional profile patch; name is required on first creation, null is rejected.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `name` | `String` | — |  |
| `description` | `String` | — |  |
| `shippingPolicy` | `String` | — |  |
| `returnPolicy` | `String` | — |  |
| `country` | `String` | — |  |
| `isActive` | `Boolean` | — |  |

## StoreLogoPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `uploadsEnabled` | `Boolean!` | — |  |
| `inputMaxBytes` | `Int!` | — |  |
| `maxPixels` | `Int!` | — |  |
| `maxSide` | `Int!` | — |  |
| `maxBytes` | `Int!` | — |  |
| `altMaxLength` | `Int!` | — |  |

## StoreLogoResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `store` | `StoreType` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## StoreNewsPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[StoreNewsType!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## StoreNewsType



| Field | Type | Default for input | Description |
|---|---|---|---|
| `published` | `Boolean!` | — |  |
| `id` | `ID!` | — |  |
| `title` | `String!` | — |  |
| `body` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## StoreProductPage

Local ownership cursor with a batch of anonymously visible Saleor products.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `products` | `[Product!]!` | — |  |
| `endId` | `UUID` | — |  |
| `hasNextPage` | `Boolean!` | — |  |

## StoreStatus



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `active` | `Boolean!` | — |  |
| `suspended` | `Boolean!` | — |  |
| `revision` | `Int!` | — |  |
| `locallyAvailable` | `Boolean!` | — |  |

## StoreStatusEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `source` | `String!` | — |  |
| `reason` | `String!` | — |  |
| `previousActive` | `Boolean!` | — |  |
| `previousSuspended` | `Boolean!` | — |  |
| `active` | `Boolean!` | — |  |
| `suspended` | `Boolean!` | — |  |
| `revision` | `Int!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## StoreStatusHistory



| Field | Type | Default for input | Description |
|---|---|---|---|
| `status` | `StoreStatus!` | — |  |
| `events` | `[StoreStatusEvent!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## StoreStatusPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `updatesEnabled` | `Boolean!` | — |  |
| `retentionDays` | `Int!` | — |  |
| `updatesPerWindow` | `Int!` | — |  |
| `windowSeconds` | `Int!` | — |  |

## StoreStatusResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `status` | `StoreStatus` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## StoreType

Allowlisted public store fields, excluding owner contact and onboarding evidence.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `name` | `String!` | — |  |
| `slug` | `String!` | — |  |
| `description` | `String!` | — |  |
| `shippingPolicy` | `String!` | — |  |
| `returnPolicy` | `String!` | — |  |
| `country` | `String!` | — |  |
| `isActive` | `Boolean!` | — |  |
| `isSuspended` | `Boolean!` | — |  |
| `statusRevision` | `Int!` | — |  |
| `logoRevision` | `Int!` | — |  |
| `logoAlt` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `logoUrl` | `String` | — |  |
| `sellerDisplayName` | `String!` | — |  |

## StoresSellerApplicationStatusChoices

An enumeration.

`PENDING`, `APPROVED`, `REJECTED`, `NEEDS_INFO`

## String

The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text.

## SubmissionCard



| Field | Type | Default for input | Description |
|---|---|---|---|
| `reference` | `String!` | — |  |
| `name` | `String!` | — |  |
| `declaredValue` | `Decimal!` | — |  |
| `setName` | `String!` | — |  |
| `number` | `String!` | — |  |
| `language` | `String!` | — |  |
| `notes` | `String!` | — |  |

## SubmissionCardInput



| Field | Type | Default for input | Description |
|---|---|---|---|
| `reference` | `String!` | — |  |
| `name` | `String!` | — |  |
| `declaredValue` | `Decimal!` | — |  |
| `setName` | `String` | "" |  |
| `number` | `String` | "" |  |
| `language` | `String` | "" |  |
| `notes` | `String` | "" |  |

## SubmissionResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `submission` | `GradingSubmission` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## SubscriptionKind



`STORE`, `PRODUCT`, `AUCTION`, `PREVIEW`

## SubscriptionPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[NotificationSubscription!]!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## TaxedAmount

Exact Saleor net/gross amounts in the checkout channel currency.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `net` | `Money!` | — |  |
| `gross` | `Money!` | — |  |

## TransactionSellerReview



| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `storeId` | `ID!` | — |  |
| `orderId` | `ID` | — |  |
| `buyerLabel` | `String!` | — |  |
| `verifiedPurchase` | `Boolean!` | — |  |
| `source` | `String!` | — |  |
| `stars` | `Int` | — |  |
| `body` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `reply` | `ReviewResponse` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## UUID

Leverages the internal Python implementation of UUID (uuid.UUID) to provide native UUID objects in fields, resolvers and input.

## UploadGradingBatchProof



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `proof` | `BatchProof` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## UploadGradingIntakeImage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `image` | `IntakeImage` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## UploadIdentityEvidence



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `image` | `IdentityEvidenceImage` | — |  |
| `submissionRevision` | `Int` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## UserType

Owner-visible account fields; password hashes are excluded.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `username` | `String!` | — |  |
| `displayName` | `String!` | — |  |
| `email` | `String` | — |  |
| `phoneNumber` | `String` | — |  |
| `emailVerified` | `Boolean!` | — |  |
| `phoneVerified` | `Boolean!` | — |  |
| `role` | `String!` | — |  |
| `firstName` | `String` | — |  |
| `lastName` | `String` | — |  |
| `bio` | `String` | — |  |
| `locale` | `String` | — |  |
| `dateJoined` | `DateTime` | — |  |
| `updatedAt` | `DateTime` | — |  |

## Variant

Public variant identity; stock changes remain Saleor's responsibility.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `name` | `String!` | — |  |
| `sku` | `String` | — |  |

## ViolationReportResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `report` | `ViolationReportType` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## ViolationReportType

Only the reporter and reviewers may read this payload; never public content.

| Field | Type | Default for input | Description |
|---|---|---|---|
| `id` | `ID!` | — |  |
| `sourceContext` | `GenericScalar!` | — |  |
| `privateExpiresAt` | `DateTime` | — |  |
| `targetKind` | `String!` | — |  |
| `targetReference` | `ID!` | — |  |
| `reason` | `String!` | — |  |
| `details` | `String!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `decisionReason` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |

## WalletOrderPaymentView



| Field | Type | Default for input | Description |
|---|---|---|---|
| `platformFeeCollected` | `Boolean!` | — |  |
| `platformFee` | `Money!` | — |  |
| `sellerAmount` | `Money!` | — |  |
| `id` | `ID!` | — |  |
| `orderId` | `ID!` | — |  |
| `storeName` | `String!` | — |  |
| `amount` | `Money!` | — |  |
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `releaseDays` | `Int!` | — |  |
| `releaseAt` | `DateTime` | — |  |
| `hasOpenCase` | `Boolean!` | — |  |
| `releaseReviewRequired` | `Boolean!` | — |  |
| `terms` | `GenericScalar!` | — |  |
| `source` | `String!` | — |  |
| `testCredit` | `Boolean!` | — |  |
| `nativePaymentCreated` | `Boolean!` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `updatedAt` | `DateTime!` | — |  |
| `completedAt` | `DateTime` | — |  |
| `events` | `[WalletPaymentTimeline!]!` | — |  |

## WalletPaymentPage



| Field | Type | Default for input | Description |
|---|---|---|---|
| `items` | `[WalletOrderPaymentView!]!` | — |  |
| `totalCount` | `Int!` | — |  |
| `hasNextPage` | `Boolean!` | — |  |
| `endId` | `ID` | — |  |

## WalletPaymentResult



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `recorded` | `Boolean!` | — |  |
| `payment` | `WalletOrderPaymentView` | — |  |
| `errors` | `[IssueType!]!` | — |  |

## WalletPaymentTimeline



| Field | Type | Default for input | Description |
|---|---|---|---|
| `revision` | `Int!` | — |  |
| `status` | `String!` | — |  |
| `kind` | `String!` | — |  |
| `displayName` | `String!` | — |  |
| `createdAt` | `DateTime!` | — |  |

## WalletPaymentsPolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `termsDigest` | `String!` | — |  |
| `enabled` | `Boolean!` | — |  |
| `autoReleaseEnabled` | `Boolean!` | — |  |
| `releaseDays` | `Int!` | — |  |
| `maxAmountVnd` | `Decimal!` | — |  |
| `pageSize` | `Int!` | — |  |
| `batchSize` | `Int!` | — |  |
| `termsVersion` | `String!` | — |  |
| `instructions` | `String!` | — |  |

## WarehousePolicy



| Field | Type | Default for input | Description |
|---|---|---|---|
| `enabled` | `Boolean!` | — |  |
| `termsVersion` | `String!` | — |  |
| `maxExtensionDays` | `Int!` | — |  |
| `pageSize` | `Int!` | — |  |

## WithdrawalEvent



| Field | Type | Default for input | Description |
|---|---|---|---|
| `status` | `String!` | — |  |
| `revision` | `Int!` | — |  |
| `sessionRevision` | `Int!` | — |  |
| `demoLeaderAlias` | `UUID` | — |  |
| `demoAmount` | `String` | — |  |
| `createdAt` | `DateTime!` | — |  |
| `actorId` | `ID` | — |  |

## WithdrawalOperation



| Field | Type | Default for input | Description |
|---|---|---|---|
| `ok` | `Boolean!` | — |  |
| `changed` | `Boolean!` | — |  |
| `request` | `BidWithdrawal` | — |  |
| `errors` | `[IssueType!]!` | — |  |

[🧭 Navigation](../NAVIGATION.md)
