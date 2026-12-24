# WARENA Repository Operating Model

**Reviewed:** 24 December 2026  
**Status:** OPERATING STANDARD — documentation and governance only

This standard governs how WARENA research, architecture, engineering and operational records are created, maintained, reviewed and promoted. It is not evidence that any host, service, package or prototype has been qualified.

## 1. Purpose and system boundary

WARENA is the FELOH systems-engineering and infrastructure practice: inspectable, reproducible, recoverable, locally controllable and interoperable systems.

**ONLY NAKEBUSEN TRANSACTS.** WARENA documents technical capability and evidence; it does not create a parallel checkout, commercial promise or separate enterprise.

Portfolio boundaries:
- **FELOH Corpus:** shared identity, governance, terminology, provenance and cross-domain discovery.
- **WARENA:** systems engineering, infrastructure, technical research, qualification and operations.
- **IKAI:** reflective-computing and mirror/spatial research; WARENA remains authoritative for underlying systems engineering.
- **GENJE ZA WARENA:** creative, movement and embodied practice; technical dependencies are documented by the relevant engineering record.
- **NAKEBUSEN:** customer-facing enterprise and sole commercial transaction interface.

A cross-repository link is a routing aid, not a transfer of ownership or authority. Attribute upstream projects and external repositories precisely.

## 2. Authority and source-of-truth hierarchy

Resolve conflicting statements in this order:
1. Repository governance and the [Technology Constitution](TECHNOLOGY-CONSTITUTION-2026-11-17.md).
2. Current, dated decision records and approved architecture records.
3. Specialist research dossiers and qualification specifications.
4. Registers and indexes, which summarize and route to authoritative records.
5. README and public presentation copy.
6. Issues, discussions, drafts and working notes, unless explicitly adopted.

Do not maintain competing copies of the same technical truth. A register points to the detailed record; it does not replace it. When authoritative records conflict, preserve their history, record the conflict and issue a dated reconciliation decision.

## 3. Lifecycle and maturity

A lifecycle state describes the evidence held, not the ambition of the work.

| State | Meaning | Minimum promotion evidence |
|---|---|---|
| DISCOVERY | Question or candidate identified | Scope and research question |
| RESEARCH | Sources and existing systems examined | Dated method, sources, findings and uncertainty |
| SPECIFIED | Testable design written | Interfaces, assumptions, constraints, acceptance criteria and risks |
| DECIDED | Bounded option selected | Alternatives, rationale, trade-offs, authority and revisit trigger |
| PROTOTYPE | Controlled implementation built and run | Exact revision, environment, commands, observed behaviour and limitations |
| QUALIFIED | Defined tests passed on a named target | Reproducible test record, acceptance results and recovery evidence |
| DEPLOYED | Named system in operational use | Deployment identity, configuration, operational checks, owner and recovery path |
| RETIRED / SUPERSEDED | No longer current | Replacement or retirement reason; retain history |

Use the canonical evidence labels in [EVIDENCE-STATUS.md](EVIDENCE-STATUS.md): LIVE, PROTOTYPE, RESEARCH, CONCEPT, UNKNOWN, NOT TESTED, FAILED and SUPERSEDED. Lifecycle and evidence labels are related but not interchangeable.

Never infer source availability → suitability; package definition → successful build; build → runtime correctness; one host → general hardware support; green CI → deployment; plan → execution; or substitute availability → buildability/runtime compatibility.

## 4. Minimum research dossier contract

Every material research dossier should state:
1. **Identity:** stable title/ID, authoring practice, creation date, review date and status.
2. **Question and scope:** decision/uncertainty, workloads, platforms, jurisdictions and exclusions.
3. **Method:** source inspection, experiments, comparative analysis or other method actually used.
4. **Evidence:** primary sources first; exact URLs, revisions/releases, publication dates and review dates.
5. **Findings:** verified facts separated from interpretation, proposals and unknowns.
6. **Comparison:** alternatives assessed against the same workload and criteria; explain incomparable dimensions.
7. **Disposition:** adopt for a bounded purpose, candidate, experiment, defer, reject or historical reference.
8. **Risks/dependencies:** licensing, hardware, firmware, network, security, maintenance, skills, cost and upstream health as relevant.
9. **Next gate:** concrete test, evidence required, prerequisite and decision owner.
10. **Change history:** what changed, why, and which prior record remains authoritative.

A vendor feature page proves that the vendor documents a feature; it does not prove independent compatibility, performance, software freedom or successful WARENA use. Pin exact revisions for fast-moving upstreams. Mark evidence stale when upstream, target or decision relevance changes. A review date means checked, not re-tested.

## 5. Technology assessment and qualification gates

Assess by responsibility and workload, not popularity or feature count. Consider functional fit; software freedom and exact licences; standards and interoperability; offline/local operation and data custody; target hardware/firmware/drivers; reproducible build and dependency closure; security and privilege boundaries; backup/restore/rollback/exit; upstream maintenance; cost, energy, network and operational skill.

Use the least expensive evidence-producing gate first:

- **G0 — Source and identity:** canonical upstream, ownership, licence, release/revision and maintenance.
- **G1 — Architecture and dependency:** interfaces, transitive dependencies, platform assumptions and trust boundaries.
- **G2 — Build/package feasibility:** reproducible build/package path and unavailable components.
- **G3 — Controlled prototype:** minimal bounded workload on a named environment.
- **G4 — Qualification:** functional, performance, security, interoperability, failure and recovery tests.
- **G5 — Operational approval:** monitoring, updates, backup, rollback, support, cost and explicit human authorization.

Passing a gate permits consideration of the next gate only. It does not authorize procurement, production deployment or scope expansion.

## 6. Architecture and implementation boundaries

Prefer upstream reuse and contribution over unnecessary forks or bespoke replacements. For system designs identify hardware/firmware; boot/kernel/drivers/user space; package/build/configuration; identity/access/privilege; network and external services; data formats/custody/retention/export; observability/fault isolation; backup/restore/rollback; human approval and safe failure.

Keep GNU/Linux + Guix as the principal engineering baseline where justified by workload. Do not treat GNU/Hurd, experimental desktops, XR stacks or vendor platforms as production-ready merely because code or research exists. Qualify each target separately.

Automation and agents are bounded assistants. They do not gain authority to approve procurement, access secrets, change production, publish claims or deploy by implication. Human authorization is explicit, scoped and reviewable.

## 7. Documentation structure and hygiene

Use existing structure before creating new directories:
- `docs/`: governance, architecture, registers, decisions, runbooks and indexes.
- `docs/research/`: substantive research dossiers and technical specifications.
- source/configuration directories: actual implementation only.
- issues/PRs: reviewable work and discussion.

Create a new dossier only for a distinct research question, deliverable or decision boundary. Extend an existing authoritative record for continuation. Avoid duplicate summaries, repeated technology catalogues and date-only documents without new evidence.

Use stable IDs when cross-references justify them: `WGRP-NNN` (programme), `DEC-NNN` (decision), `EXP-NNN` (experiment), `TEST-NNN` (test), `RISK-NNN` (risk), `REQ-NNN` (requirement). Do not renumber established records.

Update navigation in the same change as a new or materially revised record: specialist index (`docs/README.md)); relevant register/programme index; root README only when entry points or the major programme map change; cross-repository routing only when another repository's authority or public journey is affected. The root README is a front door, not a second full index.

## 8. Change and review procedure

1. Inspect default branch, recent commits, open work and relevant files.
2. Identify authoritative records and preserve existing decisions/history.
3. Create a focused branch from the observed current head.
4. Make the smallest coherent change; avoid unrelated formatting churn.
5. Update indexes/registers in the same branch.
6. Check links, filenames, dates, IDs, terminology and status labels.
7. Review unsupported claims, duplication, licence errors, secrets and personal data.
8. Run relevant available checks; state what was and was not run.
9. Open a PR with scope, rationale, files, evidence, tests, limitations and open questions.
10. Merge only after review and explicit authorization where required.

Do not force-push, overwrite contributor work, silently rewrite history or report merged/deployed unless GitHub confirms it.

## 9. Validation and release evidence

Every test record identifies test ID, requirement, exact target, source revision, environment, command/procedure, expected and observed results, logs/artifacts, date, limitations and reviewer.

Use distinct outcomes:
- **PASS:** acceptance criterion met with retained evidence.
- **FAIL:** executed and criterion not met; preserve evidence.
- **BLOCKED:** prerequisite unavailable; state blocker.
- **NOT RUN:** no execution occurred.
- **INCONCLUSIVE:** evidence cannot resolve criterion.

Release/deployment additionally requires scope, dependency/licence and security review, backup/restore and rollback evidence, operator instructions, monitoring and explicit authorization. See [VALIDATION.md](VALIDATION.md) and [backup and restore](backup-restore-runbook.md).

## 10. Review cadence

Review upstream-sensitive research when a release, security advisory or major API change occurs; decisions before procurement/implementation; runbooks after system changes and recovery exercises; indexes when authoritative records are added, superseded or moved. Mark stale or unmaintained candidates UNKNOWN or SUPERSEDED rather than leaving them apparently current.

## 11. Dependency-ordered programme priorities

1. **WGRP-001–004 — Guix baseline/inventory:** authenticate and pin upstream; implement semantic inventory only after trust baseline acceptance; separate definitions, builds, runtime tests and substitutes.
2. **WARENA COMPUTE — Gate A:** exact-host inventory, independent backup/restore and recovery readiness before host installation/materialization.
3. **GNUstep/Gershwin — Gate B:** package and ABI feasibility after foundation gate; no desktop adoption implied.
4. **XR/OpenUSD/Omniverse:** standards-led OpenXR, OpenUSD and glTF research; qualify native Linux separately from NVIDIA streaming/simulation.
5. **IKAI:** physical mirror remains useful without compute; sensing is opt-in; no identity, emotion or beauty judgement authority.
6. **MAVERIK/DEVA:** archival/source authentication and historical buildability only; no modern maintenance/runtime claim.
7. **Sovereign infrastructure:** feasibility, regulatory, cost and governance evidence before institutional or service commitments.

These priorities route work; they do not authorize installation, procurement, deployment or destructive operations. Programme documents remain authoritative for detailed status.

## 12. Governing principle

**Research before selection. Qualification before adoption. Recovery before deployment. Human authority throughout.**

WARENA enables; it does not transact. Keep the system understandable, evidence-bearing, repairable and possible to leave.
