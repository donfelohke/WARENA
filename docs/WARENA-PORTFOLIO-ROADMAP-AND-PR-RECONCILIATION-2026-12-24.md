# WARENA Portfolio Roadmap and Pull Request Reconciliation

**Date:** 24 December 2026  
**Status:** PROPOSED DELIVERY ROADMAP / RESEARCH AND DOCUMENTATION BASELINE  
**Authority:** Existing WARENA governance and Technology Constitution. The WARENA-00 charter in PR #100 remains proposed pending explicit adoption.  
**Scope:** Reconcile open PRs #98–104 and establish one dependency-ordered engineering portfolio.

> Purpose before technology. Evidence before selection. Recovery before deployment. Human authority throughout.

## 1. Executive direction

WARENA should be managed as one systems-engineering portfolio, not as a list of unrelated technology interests. The portfolio's unit of progress is a workload or capability with an owner, system boundary, requirements, evidence, dependencies, acceptance tests and a decision gate.

The current open PRs establish complementary parts of that portfolio:

- governance and documentation control;
- upstream/source trust and comparative research;
- existing-system audit and capability discovery;
- historical GNU/MAVERIK preservation;
- movement-centred XR and spatial-computing research.

The immediate goal is to reconcile and review these contributions without erasing historical records, silently adopting proposals, duplicating indexes or claiming unperformed qualification.

**No PR is merged by this roadmap.** Each remains subject to review, conflict resolution and the repository's normal approval process.

## 2. Portfolio boundaries

- **WARENA** owns systems engineering, infrastructure, package/build/runtime integration, reproducibility, security, validation and operations.
- **FELOH Corpus** owns shared cross-practice identity, terminology, authorship and portfolio governance.
- **IKAI** owns reflective interaction, mirror experience, participant-data semantics and consent requirements.
- **GENJE ZA WARENA** owns creative, movement, choreography and embodied-practice intent.
- **NAKEBUSEN** remains the sole commercial transaction interface: ONLY NAKEBUSEN TRANSACTS.

A technical dependency does not transfer domain authority. WARENA may qualify the camera pipeline or spatial runtime; it does not become the author or cultural authority for movement knowledge. A movement record is not merely a sensor output.

## 3. Open PR reconciliation

| PR | Contribution | Portfolio role | Reconciliation / merge consideration |
|---|---|---|---|
| #98 | 24 Dec upstream developments review | Freshness and upstream evidence | Retain dated observations and uncertainty. Shares `docs/README.md` with #99, #100, #101, #103 and #104; shares `docs/STACK-REGISTER.md` with #100/#101. Reconcile indexes and stack rows during integration. |
| #99 | Comparative technology/benchmark method and Guix supply-chain review | Common comparison protocol and trust research | Retain. Its WGRP-001 edits and README/index edits must be reconciled with #98 and the governance/audit changes. No benchmark or WARENA authentication is claimed. |
| #100 | WARENA-00 charter, WARENA-01 capability model, documentation reconciliation and architecture alignment | Governance and capability foundation | Foundational proposal. Preserve existing Technology Constitution as binding. Charter adoption remains pending; WARENA-01 is an initial framework, not an approved workload baseline. Broadest overlap: README, docs index, stack/evidence/validation and architecture. |
| #101 | WARENA-02 existing systems and upstream audit | Portfolio discovery and gap analysis | Retain as the evidence audit. It explicitly does not adopt #100's proposed charter. Reconcile Stack Register, README, docs index and knowledge-base index with #98–100. |
| #102 | Evidence-led PR template | Change-control quality | Isolated change to `.github/PULL_REQUEST_TEMPLATE.md`; lowest-conflict governance improvement. |
| #103 | GNU/MAVERIK historical revival feasibility and source-audit prototype | Historical preservation / bounded experiment | Retain. Prototype helper passed synthetic fixtures only; original archive retrieval/authentication/build/runtime remain pending. Keep isolated from the modern XR baseline. |
| #104 | WARENA-XR-01 master research programme and XR addendum | Applied spatial-computing research | Retain as master XR programme. Preserve OpenXR/Monado and OpenUSD/glTF as research/qualification candidates; Omniverse/Isaac optional and not foundational. No device qualification or market validation claimed. |

### 3.1 Shared-file integration map

The PRs are complementary in subject, but their branches were created from a common base and modify several of the same files. Avoid blind merges or assuming that a green mergeability snapshot guarantees semantic consistency.

- `README.md`: #99, #100, #101, #104.
- `docs/README.md`: #98, #99, #100, #101, #103, #104.
- `docs/STACK-REGISTER.md`: #98, #100, #101.
- `docs/EVIDENCE-STATUS.md`, `docs/VALIDATION.md`, architecture and orientation records: #100.
- WGRP-001: #99.
- `docs/FEASIBILITY-INDEX.md` and prototype paths: #103.
- XR programme and Omniverse/OpenUSD addendum: #104.
- `.github/PULL_REQUEST_TEMPLATE.md`: #102 only.

When resolving conflicts, preserve source evidence, dates, decision boundaries and unique links from each PR. Do not choose one whole index/register version and discard the others' entries. Rebuild the combined index from the authoritative documents.

### 3.2 Recommended review/integration sequence

This is a sequencing recommendation, not an automatic merge instruction:

1. **#102 — PR template:** isolated and low-conflict. Review its checkboxes and ensure they ask for evidence without implying every change requires a deployment or rollback plan.
2. **#100 — governance proposal:** review the charter, precedence and documentation reconciliation. Keep adoption pending unless the owner explicitly adopts it. Retain the Technology Constitution as current binding technology policy.
3. **#101 — existing-systems audit:** review the portfolio map and current evidence gaps. Reconcile shared navigation and Stack Register against the governance baseline.
4. **#98 — upstream developments:** integrate dated upstream deltas without overwriting historical version rows or confusing source indexes with authenticated WARENA pins.
5. **#99 — comparison and supply-chain research:** integrate the benchmarking protocol and Guix trust research; preserve the distinction between the external paper review and a WARENA security audit.
6. **#103 — MAVERIK:** review provenance, licensing, archive safety and synthetic-only prototype evidence; keep original-source tests explicitly blocked/not run.
7. **#104 — XR-01:** review standards, licensing, data semantics, market methodology and local-first MVP boundaries; keep device and participant qualification unclaimed.

The order may change if a PR's checks, reviews or branch freshness require it. Before each merge, refresh the PR head, compare against the then-current base, inspect the final combined diff and rerun relevant checks. Resolve shared-file changes deliberately.

## 4. One dependency-ordered WARENA roadmap

The roadmap is organised by dependencies. A specialist programme may conduct desk research in parallel, but implementation gates must not bypass the foundation.

### Track A — Governance, provenance and change control

**Objective:** one understandable authority model and review process.

Deliverables:
- reconcile and review PRs #100 and #102;
- maintain Technology Constitution as binding until an explicit adoption decision changes it;
- establish a single document precedence and evidence vocabulary;
- make PRs cite exact sources, versions, scope, checks and limitations;
- keep root README and indexes as navigation, not duplicate technical authorities.

Exit evidence:
- dated owner decision on charter status;
- reconciled index and register;
- PR template and documented review rules;
- no unresolved authority conflict hidden by editorial changes.

### Track B — Upstream trust and comparative method

**Objective:** know exactly what source and dependency set is being evaluated.

Deliverables:
- reconcile PRs #98 and #99;
- verify canonical Guix source, channel introduction, commit authentication and signer authorization before accepting a baseline;
- record immutable revision and source provenance;
- separate package definition, build, runtime test and substitute availability;
- apply one common workload-based comparison method.

Exit evidence:
- source URL, revision, channel configuration, authentication result and signer/key evidence;
- dated upstream release and maintenance observations;
- documented dependency/licence review;
- reproducible comparison protocol, with no fabricated benchmark results.

### Track C — Host and recovery qualification (first engineering gate)

**Objective:** establish a safe, known target before changing the user's computing environment.

Deliverables:
- privacy-conscious exact-host inventory;
- hardware, firmware, storage, network, power and peripheral map;
- identify current boot/recovery state and backup coverage;
- independently restore a representative dataset to a controlled target;
- define rollback and stop conditions before any host installation or migration.

Exit evidence:
- dated inventory and configuration provenance;
- backup integrity and successful restore evidence;
- recoverable boot path and tested rollback;
- explicit approval for any later installation or migration.

**Gate A remains NOT EXECUTED until those records exist.** No host modification is authorized by this roadmap.

### Track D — Capability requirements and reference workload

**Objective:** turn WARENA's broad capability map into testable workloads.

Use the WARENA-01 framework as a discovery aid, not an adopted requirements baseline. Select a small number of representative workloads and define functional and quality acceptance criteria.

Initial workload families:
1. reproducible software development/build;
2. personal workstation and peripheral operation;
3. local storage, backup and recovery;
4. local-first data/knowledge work;
5. creative real-time audio/video and movement/spatial research;
6. edge/server and federated communication.

Do not qualify all technologies at once. Choose one primary workload for the first complete end-to-end qualification, then expand based on measured gaps.

Exit evidence:
- named user/activity/workload;
- requirement IDs and measurable acceptance criteria;
- candidate alternatives including doing nothing;
- threat model, data boundary, operational owner and recovery requirement.

### Track E — Foundation and desktop candidates

**Objective:** qualify the base system in dependency order.

- GNU/Linux host baseline and recovery first.
- Guix source authentication and package/build inventory next.
- Guix package and system configuration build evidence after source trust.
- Runtime and target-hardware tests after reproducible builds.
- GNU/Hurd remains a separate experimental target, with architecture and QEMU evidence not conflated with bare-metal support.
- GNUstep/Gershwin and X.Org/XLibre remain separately scoped desktop/ABI candidates; no desktop replacement before Gate A and workload acceptance.

Exit evidence:
- exact source and environment revisions;
- build logs and repeatability;
- functional, peripheral and security tests;
- rollback and restore;
- target-specific qualification report.

### Track F — Specialist applied programmes

**XR / movement / spatial computing**
- PR #104 is the master programme; avoid creating competing XR master plans.
- First applied workload: a non-headset, local-first Movement Record Workbench.
- Treat Laban Movement Analysis and Kinetography/Labanotation as related but distinct human-authored knowledge systems.
- Preserve sensor observation, pose estimation, movement analysis, notation, author correction and artistic interpretation as separate data layers.
- Use explicit units, coordinate frames, timestamps, provenance and uncertainty.
- Evaluate OpenXR/Monado only after a named device/runtime target is available.
- Evaluate OpenUSD and glTF according to interchange workload.
- Keep Omniverse/Isaac/CloudXR optional and NVIDIA-specific; not the portable baseline.
- Human consent, correction, attribution, retention and publication authority are mandatory.

**GNU/MAVERIK historical preservation**
- PR #103 is the only current master feasibility programme for historical revival.
- Recover/authenticate source before extraction or compilation.
- Review licence and third-party components before redistribution.
- Keep archive inspection read-only and build experiments isolated.
- No MAVERIK-NG, replacement engine, production use or modern XR compatibility claim.

**IKAI**
- Physical mirror remains useful with compute disabled.
- Local sensing is opt-in and purpose-bound.
- No face identity, emotion inference, beauty scoring or automatic authority.
- WARENA qualifies system dependencies; IKAI retains reflective interaction and consent authority.

**GENJE ZA WARENA**
- Defines creative and embodied workloads and authorship.
- WARENA supports the technical environment but does not convert choreography or cultural interpretation into an automated judgement.

### Track G — Operational sovereign infrastructure

Only after representative workloads and host/recovery gates:
- local services, identity and access management;
- storage, backup, archival and federation;
- network segmentation, naming and remote access;
- monitoring, incident response and succession;
- energy, hardware repairability and lifecycle;
- institutional, legal and regulatory feasibility where relevant.

Do not build a service platform, ERP/CRM, identity service or cloud dependency merely because a technology is available. Every service needs a user, operational owner, data boundary, maintenance path and exit plan.

## 5. Programme status and evidence controls

Use these states consistently:
- **RESEARCH:** source review or desk analysis only.
- **PROPOSED:** architecture or work plan not adopted.
- **PROTOTYPE:** built and run in a bounded environment with revision and test evidence.
- **NOT TESTED / NOT EXECUTED:** defined work not yet performed.
- **QUALIFIED:** acceptance criteria passed on a named target.
- **LIVE:** currently operating with dated operational and recovery evidence.
- **FAILED / BLOCKED / INCONCLUSIVE:** retain actual outcome and reason.
- **HISTORICAL / SUPERSEDED:** retain provenance; do not present as current guidance.

A PR being open, mergeable or draft is workflow metadata, not technical maturity. A source link is not authentication. A synthetic test is not a test of the original archive. A standards release is not runtime conformance. A research programme is not an implementation.

## 6. Immediate next actions

1. Refresh PR status, reviews, checks and branch comparisons for #98–104.
2. Review #102 and #100 first, preserving the existing Technology Constitution and charter proposal status.
3. Reconcile shared README/index/Stack Register changes in a single integrated sequence; retain all unique links and historical evidence.
4. Integrate #101 audit and use its gaps to choose the first representative workload.
5. Integrate #98/#99 trust and comparative research before treating Guix as an authenticated implementation baseline.
6. Keep #103 and #104 as specialist research programmes with their stated non-deployment boundaries.
7. After governance and source trust are settled, define the first Gate A inventory/restore protocol and record whether it is authorised and executed.

## 7. Explicit non-authorizations

This roadmap does not authorize:
- workstation or server modification;
- package installation or system migration;
- procurement;
- production deployment;
- remote collection of participant or biometric data;
- publication of movement/cultural records;
- merging any PR without the required review and approval;
- adopting the proposed WARENA-00 charter without a separate explicit decision.

## 8. Governing statement

**WARENA enables. It does not transact.**

Build only what a real workload requires. Reuse what can be trusted. Qualify what must be relied upon. Preserve what must not be lost. Keep every consequential decision human-authorized and every capability claim evidence-bearing.


## 11. Subsequent WARENA research PR · 24 December 2026

PR [#106 — African digital sovereignty programme](https://github.com/donfelohke/WARENA/pull/106) was opened after this roadmap's initial #98–104 inventory. Add it to the WARENA portfolio queue as a separate specialist research programme covering GNUnet/GNS, community networks, GNU Taler, African payment systems, PAPSS, Kenya regulatory/economic context and monetary sovereignty analysis.

- #106 is complementary to, not a replacement for, the systems foundation and comparative-method PRs.
- Its programme documents and source claims require independent review; the roadmap does not certify its evidence or legal/market conclusions.
- It should be reviewed after the common evidence and documentation standards are agreed, while preserving its specialist scope.
- Update the integration order and any shared README/index changes at merge time; do not duplicate WARP programme documents in this roadmap.

The original #98–104 scope above is retained as a dated reconciliation baseline. The active WARENA queue now includes #98–106, with #105 serving as the portfolio-level integration proposal.


## 12. Subsequent WARENA evidence update · 24 December 2026

PR [#107 — PAPSS, GNU Taler, GNUnet and XR evidence updates](https://github.com/donfelohke/WARENA/pull/107) was opened after the earlier roadmap addendum for #106. It contributes two focused research records: a Kenya payment-infrastructure update and an OpenXR/OVXR evidence update.

- Review #107 alongside #106's broader African digital sovereignty programme; reconcile PAPSS/Pesalink, GNU Taler and GNUnet claims against primary sources and avoid duplicating the same findings in two canonical records.
- Review #107's OpenXR/OVXR material alongside #104's WARENA-XR-01 programme; maintain one versioned source register and preserve the separation between standards/runtime, NVIDIA platform integration and hardware qualification.
- #107 updates the shared WARENA documentation index. Merge order with #104 and #106 requires a fresh diff comparison and index reconciliation.
- This roadmap does not validate #107's evidence or claim an XR runtime/device/payment integration.

The active WARENA queue now includes #98–#107. #105 remains a proposed integration roadmap; its own merge is not a prerequisite for reviewing specialist evidence.


## 13. Subsequent WARENA engineering-practice reference · 24 December 2026

PR [#108 — GNU engineering and maintainer standards](https://github.com/donfelohke/WARENA/pull/108) adds a reference map for GNU Coding Standards and maintainer guidance, with selective adoption boundaries.

- Treat GNU Coding Standards as an upstream reference for GNU-oriented work, not a universal policy imposed on every dependency or project.
- Preserve project-specific standards and maintainer instructions for Guix, GCC, Debian and other upstreams.
- Use REUSE/SPDX and supply-chain references as complementary rights/provenance controls, not substitutes for source review, security assurance or project policy.
- The official GNU Coding Standards PDF currently surfaced in this review reports a last update of 5 July 2025; check the live GNU source before applying a specific rule. The document itself instructs readers to obtain the current version directly from GNU.
- Cross-link the FELOH Free Culture/LibreSource map without merging software licensing and cultural-work rights into one policy.

The active WARENA research/documentation queue observed on 24 December 2026 includes PRs #98–108. This is a point-in-time open-PR inventory, not an approval or merge order. #107 now requires a specific PAPSS settlement-model reconciliation: PAPSS's public pages describe SSA-1 and SSA-3 models with T+1, while its How It Works page describes an 11:00 UTC central-bank net-settlement cycle and a hard-currency instruction to Afreximbank. The discrepancy must remain explicit until current rules and Kenya corridor procedures resolve it.



## 14. Integration status — GNU engineering reference merged · 24 December 2026

WARENA PR [#108 — GNU engineering and maintainer standards](https://github.com/donfelohke/WARENA/pull/108) was merged into `main` on 24 December 2026 (merge commit `a42d6ebff6c3e505191925cf9fadc3546208ef31`). The reference map is now part of the default-branch documentation index.

- Its disposition remains selective adoption by reference; GNU Coding Standards and GNU maintainer guidance apply where the relevant GNU project requires them, not as a universal rule for unrelated upstreams.
- The merge does not establish REUSE, SPDX, OpenChain or OpenSSF compliance and does not change repository licences.
- Remove #108 from the open WARENA review queue. The remaining open WARENA PR inventory observed at this review is #98–107, with mergeability and draft states varying.
- The active portfolio roadmap PR #105 remains a proposal and should retain this merge as a completed dependency, not an open item.



## Execution addendum — 27 December 2026

**Purpose:** reconcile the historical 24 December roadmap against the subsequent GitHub integration record. This addendum does not alter the original point-in-time assessment or imply that proposed policies have been ratified.

### Integrated work

The following WARENA PRs are recorded as merged:

| PR | Contribution | Integration result |
|---|---|---|
| #99 | Comparative technology research and benchmarking framework | Merged 24 Dec |
| #107 | PAPSS, GNU Taler, GNUnet and XR research updates | Merged 24 Dec |
| #111 | Current-mainline integration of research programmes, WARENA-00/01/02, documentation reconciliation, upstream research, MAVERIK and WARP programme records | Merged 24 Dec |
| #112 | Guix, PAPSS and OpenXR upstream evidence refresh | Merged 24 Dec |
| #115 | Pinned GitHub Actions and automated dependency updates | Merged 26 Dec |
| #117 | Regression coverage for the MAVERIK archive metadata auditor | Merged 26 Dec |
| #118 | First verified WARENA implementation case study | Merged 26 Dec |
| #119 | Documentation-index cleanup | Merged 26 Dec |
| #120 | Link to the canonical FELOH master architecture baseline | Merged 26 Dec |

### Superseded or closed work

- PRs #98, #100, #101, #103, #104 and #106 were closed as superseded after their unique content was ported to current-mainline PR #111. The old branches were not force-pushed or rewritten.
- PR #110 was closed as superseded by #111; its current-source findings were integrated through the replacement sequence.
- PR #114 was superseded by #119, which removed the empty documentation-index heading.
- PR #116 was superseded by #117, which integrated the regression tests.
- PR #102's evidence-led pull-request template is present at `.github/PULL_REQUEST_TEMPLATE.md` on current `main`; this addendum records the file's presence but does not infer that PR #102 itself merged.

### Current engineering maturity

The repository's documented executable baseline remains the read-only GNU/MAVERIK archive metadata auditor with synthetic-fixture regression tests. This is a bounded implementation and case study, not a revived or qualified GNU/MAVERIK system.

The following remain distinct, unverified or gated:
- authenticated acquisition, licence review and safe recovery of original GNU/MAVERIK source archives;
- exact workstation SKU and hardware inventory;
- authenticated Guix channel pin, package inventory and clean reproducible build;
- host installation, hardware/device compatibility and workload qualification;
- backup restoration, rollback and disaster-recovery tests;
- live network, spatial, XR, payment or community-infrastructure deployment;
- field validation, procurement and external adoption.

A documentation workflow passing does not establish a package build, host deployment, hardware compatibility, service operation or successful recovery.

### Portfolio control

- WARENA remains the engineering and infrastructure practice.
- The FELOH Corpus remains the shared identity, governance and evidence register.
- IKAI owns reflective-computing and participant-authority requirements.
- GENJE owns creative, movement and embodied-practice intent.
- NAKEBUSEN remains the sole commercial transaction interface: **ONLY NAKEBUSEN TRANSACTS**.
- WARENA-00 remains a proposed charter unless separately adopted through the proper authority; the existing Technology Constitution remains the controlling policy where the proposal has not been adopted.

**Change record:** This addendum reconciles the PR integration state as observed on 27 December 2026. It does not certify all upstream research as current or all planned engineering as complete.
