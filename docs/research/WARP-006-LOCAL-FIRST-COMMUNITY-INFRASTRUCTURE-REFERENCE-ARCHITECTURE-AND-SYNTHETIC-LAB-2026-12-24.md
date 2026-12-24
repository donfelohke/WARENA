# WARP-006 — Local-First Community Infrastructure Reference Architecture and Synthetic Lab

**Date:** 24 December 2026  
**Status:** ARCHITECTURE PROPOSAL / TEST SPECIFICATION — NOT IMPLEMENTED  
**Parent:** WARP-000 African Digital Sovereignty Programme

## 1. Objective

Specify a local-first community infrastructure reference architecture that can be evaluated without operating a public telecom service, issuing monetary value or integrating live payment providers.

The prototype is a systems integration lab, not a financial product, community currency, PSP, wallet, production network or cooperative platform.

## 2. System boundary

### Included in the proposed lab
- Four isolated nodes representing hub, community node, second peer and observer.
- LAN and simulated intermittent WAN links.
- Local DNS/service registry and optionally one overlay candidate.
- Static local content and a simple service catalogue.
- Synthetic participants and non-redeemable test commitments.
- Append-only event records and derived accounting projections.
- Mock payment-provider adapter that accepts synthetic test events only.
- Backup, restore, export, audit and teardown procedures.

### Excluded
- Public Internet service to third parties.
- Real customer, merchant or bank accounts.
- KES-denominated redeemable balances or transferable monetary value.
- Real M-PESA, bank, PSP, PesaLink or PAPSS API credentials.
- Production identity verification, biometric processing or face recognition.
- Autonomous approval, credit, disbursement, settlement or governance.
- Field deployment or procurement.

## 3. Logical architecture

| Component | Responsibility | Data authority |
|---|---|---|
| Physical network | Link and power availability | Device/link observations |
| Network overlay (optional) | Peer reachability | Routing/peer state |
| Naming/service registry | Resolve local service names | Signed or locally administered registry records |
| Local service host | Static content, catalogue and API | Versioned service content |
| Event journal | Record observations, offers, commitments, fulfilment and disputes | Authoritative append-only event stream for the simulation |
| Accounting projection | Derive balances/obligations for reporting | Rebuildable projection, never source of truth |
| Sync/reconciliation worker | Exchange events and resolve duplicates/conflicts | Deterministic event reconciliation |
| Mock payment adapter | Simulate an external settlement callback | Synthetic provider fixture only |
| Operator console | Human inspection and approval of test actions | No autonomous authority |
| Backup/export | Preserve and restore lab state | Versioned, checksummed archives |

The event journal is authoritative only for synthetic simulation facts. It does not prove real-world goods, services, identity, payment or fulfilment.

## 4. Event model

Each event should contain:
- event_id: globally unique random identifier;
- event_type: participant_created, offer_published, commitment_created, commitment_accepted, fulfilment_recorded, dispute_opened, dispute_resolved, payment_fixture_received, reconciliation_completed;
- schema_version;
- occurred_at and recorded_at timestamps;
- actor_ref: synthetic participant or service identifier;
- subject_ref: offer, commitment or case identifier;
- causal_refs: parent/event dependencies;
- source_node and provenance;
- payload: typed and minimal;
- signature or integrity digest appropriate to the test;
- test_only=true.

Do not include real names, phone numbers, civil identity numbers, account numbers, secrets or private keys in committed fixtures.

## 5. State and consistency semantics

Distinguish:
- **Event creation:** a node records a locally observed action.
- **Replication:** another node receives a copy.
- **Deduplication:** duplicate event IDs are recognised.
- **Causal ordering:** dependencies are respected where possible.
- **Projection:** accounting/report views are recomputed from events.
- **Reconciliation:** divergent replicas exchange missing events and report conflicts.
- **Fulfilment:** a human records that a promised good/service was delivered; the system cannot independently infer truth.
- **Settlement:** deliberately absent from the synthetic commitment model; the mock adapter only simulates a provider message.

No automatic last-write-wins resolution should silently erase conflicting commitments or disputes. Conflict rules must preserve both records and route ambiguous cases to human review.

## 6. Offline and partition behaviour

Required scenarios:
1. Hub and peer connected; events replicate.
2. Peer disconnected; local records continue.
3. Two peers create independent events while partitioned.
4. Links return; duplicate and missing events are reconciled.
5. Conflicting fulfilment/dispute events are preserved and flagged.
6. One node is lost; restore from a verified backup.
7. Node key is rotated; stale identity and revocation behaviour is observed.
8. Upstream WAN is removed; local catalogue and content remain available.

A locally recorded commitment is not globally accepted until the system's explicit acceptance rules are satisfied. A local display must not misrepresent an unreplicated event as confirmed by all participants.

## 7. Synthetic data and accounting

Use random test identities and fictional offers. Example categories: 1 unit of produce, 1 hour of repair labour, 1 locally hosted service session. Do not attach monetary equivalence or redemption rights.

Accounting should be double-entry where applicable, with:
- explicit event-to-ledger mapping;
- balanced journal checks;
- correction entries rather than silent mutation;
- separate obligations, fulfilment and mock payment states;
- idempotent import;
- reproducible report generation.

The model must not present test units as KES, legal tender, deposit claims or real vouchers.

## 8. Security and privacy

Threat model:
- compromised node;
- malicious participant;
- duplicate/replayed event;
- forged event or invalid signature;
- local administrator abuse;
- compromised backup;
- metadata leakage;
- stale/revoked keys;
- malicious or malformed content;
- accidental exposure through an overlay network.

Controls to specify and test:
- least-privilege service accounts;
- host firewall and explicit listener inventory;
- signed software provenance where available;
- no secrets in repository or fixtures;
- authenticated administration;
- encrypted backups with keys stored separately;
- data minimisation and short retention for diagnostic logs;
- human review for disputed or irreversible actions;
- independent recovery procedure.

Encryption does not guarantee anonymity. The test should record which nodes and operators can observe participant references, timing, event volume and service usage.

## 9. API and integration boundaries

Define versioned local APIs for:
- service discovery;
- offer catalogue;
- event submission;
- event replication;
- status queries;
- report export;
- mock payment fixture ingress.

The mock payment adapter must reject non-test credentials and non-synthetic identifiers. It should never call a live provider endpoint. If a later authorised integration is studied, it must be a separate project with legal classification, partner agreement, threat model, data-protection review and deployment approval.

## 10. Acceptance criteria

| ID | Criterion | Evidence |
|---|---|---|
| ARC-01 | Local catalogue works without WAN | Recorded isolated test |
| ARC-02 | Events replicate between nodes | Raw event IDs and replication log |
| ARC-03 | Duplicate events do not double count | Idempotency test |
| ARC-04 | Partition/rejoin preserves records | Before/after event set comparison |
| ARC-05 | Conflicts remain visible | Conflict report and human resolution |
| ARC-06 | Accounting projection rebuilds deterministically | Matching hashes/reports from clean rebuild |
| ARC-07 | Mock adapter cannot reach production endpoints | Network policy and negative test |
| ARC-08 | Backup/restore returns to defined state | Checksums and restore log |
| ARC-09 | Node/key rotation is documented | Key lifecycle test record |
| ARC-10 | Operator can inspect and export data | Observed task and runbook |
| ARC-11 | No personal/financial data in fixtures | Fixture scan and review |
| ARC-12 | Teardown removes test routes/services | Cleanup evidence |

No acceptance criterion has been executed by authoring this specification.

## 11. Technology selection rules

Do not choose a database, event bus, overlay or ledger because it is fashionable. First test whether simple files, a local database and deterministic export satisfy the bounded workload.

Candidate implementation components may include:
- Guile or another WARENA-supported systems language for orchestration and typed tooling;
- SQLite for rebuildable local projections, not as the sole distributed truth;
- Org/Markdown/YAML or a documented structured format for human-readable records;
- Git for versioned source/configuration, not as a substitute for transactional replication;
- WireGuard as conventional tunnel baseline;
- Yggdrasil or GNUnet/GNS only in isolated network qualification;
- libp2p only if the application requires peer-to-peer protocol composition;
- static HTML and local APIs for the operator interface.

Every dependency needs an upstream, maintenance, licence, packaging, security and portability review.

## 12. Implementation gates

1. Requirements and threat model approved.
2. Synthetic schema and event semantics reviewed.
3. Disposable lab environment documented.
4. One-node local prototype authorised.
5. Two-node replication test authorised.
6. Partition/recovery tests authorised.
7. Security and privacy review.
8. Independent reproduction.
9. Architecture decision record and explicit scope approval.

A later prototype authorisation does not authorise field deployment or live payment activity.

**Disposition:** reference architecture and acceptance specification only. No code, services, schema migration, network configuration or deployment created.
