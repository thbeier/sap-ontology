# Fields: One Value or Several

The domain decides, never the data held today. The machine-readable declaration is `sap:multiValued` in `schema/` (several) or `sh:maxCount 1` in `shapes/` (one). `tests/test_field_cardinality.py` checks that every field is declared and that this page agrees.

Fields of `Provenance`, `Scenario` and `TransportImport` hold one value and are declared in the shapes of these classes; the reason is the same for all of them: one record states one fact at one time.

## Several values

| Field | Reason |
|---|---|
| `acceptanceCriteria` | A requirement is accepted on several criteria. |
| `alias` | A thing has several alternative names. |
| `altLabel` | A thing has several alternative labels. |
| `approvedBy` | A change can need several approvals. |
| `authorizationCheck` | A step can test several objects. |
| `format` | The same document exists on paper, as PDF and as an electronic message. |
| `functionalArea` | A component can support several functional areas. |
| `grantsAuthorizations` | A business role needs several authorization objects. |
| `hasValue` | Retired. Counted as several so that nothing is dropped before it is converted. |
| `influencingFactor` | A rule reads several factors. |
| `jurisdiction` | A unit can operate under several legal systems. |
| `kpiMetrics` | A process is measured by several indicators. |
| `lookupLocation` | The data can lie in several tables. |
| `possibleOutcome` | A rule can end in several ways. |
| `processVariant` | A rule can have several variants. |
| `scope` | A setting can vary by several levels at once, e.g. company code and plant. |
| `targetSystem` | One transport goes to several systems. |
| `transactionCode` | One step can run in several transactions or apps (MIGO, MB01). |
| `typicalSymptom` | One cause shows in several ways. |
| `valueStream` | A shared process serves several value streams. |

## One value

| Field | Reason |
|---|---|
| `automated` | Yes or no. |
| `averageDuration` | One duration. Value of one organization, no longer filled in the reference twin. |
| `bpmnType` | A process is modelled in one way. |
| `businessCriticality` | One rating. |
| `changeStatus` | One current status. |
| `classification` | Master, transactional or reference. |
| `configurationTransaction` | The main maintenance transaction. |
| `decisionRule` | A decision has one rule; its results are possible outcomes. |
| `deployment` | One deployment form. |
| `description` | One explanation per entry. |
| `direction` | One value; bidirectional is a value of its own. |
| `displayName` | One display name. |
| `domain` | The one business domain that owns the entry. |
| `employmentStatus` | One current status. |
| `eventType` | An event has one type. |
| `externalId` | Identity key: two different values mean two different things. |
| `frequency` | An interface has one rhythm. |
| `functionalFit` | One rating. |
| `integrationType` | An interface uses one technology. |
| `isAutomated` | Yes or no. |
| `lastExecutionResult` | Only the latest result. |
| `lastLogin` | One point in time. |
| `legalStatus` | A document has one legal status. |
| `lifecycleState` | One current state. |
| `masterSystem` | There is one leading system. |
| `maturityLevel` | One current level. |
| `mutability` | One rating. |
| `name` | The entry's one official name; others are alternative names. |
| `objectId` | Identity key. |
| `priority` | One current priority. |
| `processId` | Identity key. |
| `processLevel` | A process sits on exactly one level. |
| `product` | A component belongs to one product. |
| `projectLink` | One owning project. |
| `releaseStatus` | One current status. |
| `reportedAt` | One point in time. |
| `requestedBy` | One accountable requester. |
| `resolvedAt` | One point in time. |
| `responsibilityLevel` | A role has one level. |
| `ricefwType` | A development object has one type. |
| `sapCompanyCode` | Identity key of a company code. Value of one organization, no longer filled in the reference twin. |
| `severity` | One current severity. |
| `source` | The one origin of the record. |
| `sourceSystemRef` | A transport is released from one system. |
| `status` | One current status. |
| `systemRole` | A system has one role. |
| `technicalFit` | One rating. |
| `testType` | A test case has one type. |
| `ticketId` | Identity key. |
| `tier` | One tier. |
| `title` | One title. |
| `transportId` | Identity key. |
| `type` | An entry has one type. |
| `userId` | Identity key. |
| `validUntil` | One point in time. |
| `vendor` | A product has one vendor. |
| `version` | One version per entry. |
| `volume` | One number. Value of one organization, no longer filled in the reference twin. |
