# WARENA repository-wide documentation reconciliation

**Date:** 24 December 2026  
**Status:** Documentation control and alignment record  
**Scope:** Repository documentation, indexes, architecture references and evidence discipline  
**Authority:** The existing Technology Constitution and repository governance remain in force. This document does not adopt the proposed WARENA-00 charter.

## 1. Why this record exists

WARENA has accumulated several generations of philosophy, portfolio descriptions, architecture proposals, technology research, qualification plans, runbooks and operational templates. These documents are useful, but they do not all have the same authority, date, audience or maturity. A reader must be able to distinguish current policy from historical context, a proposed architecture from an implemented system, and a research finding from a qualified component.

This reconciliation establishes a navigation and precedence model. It does not silently rewrite or erase historical research. Detailed technical claims remain in their specialist documents and must be revalidated at the point of implementation.

## 2. Repository-wide reading order

1. `README.md` — repository purpose, entry points and boundaries.
2. `GOVERNANCE.md`, `AGENTS.md`, `CONTRIBUTING.md`, `SECURITY.md` — authority, change control and safety.
3. `docs/TECHNOLOGY-CONSTITUTION-2026-11-17.md` — binding technology policy and exceptions.
4. `docs/WARENA-00-FIRST-PRINCIPLES-CHARTER-2026-12-24.md` — proposed charter; adoption pending review.
5. `docs/WARENA-01-REQUIREMENTS-AND-CAPABILITY-MODEL-2026-12-24.md` — initial capability and requirements framework; discovery pending.
6. `docs/architecture.md`, `docs/CAPABILITY-MAP.md`, `docs/STACK-REGISTER.md`, `docs/EVIDENCE-STATUS.md` — system method, capability scope, candidate technologies and evidence status.
7. Specialist research, decision records, qualification plans and runbooks — read only for their named workload, target, date and maturity.

The charter and capability model are proposed additions. They do not supersede binding policy unless formally reviewed and adopted through the repository's governance process.

## 3. Authority and precedence

When documents appear to conflict, apply this order:

1. Security, legal and safety constraints applicable to the work.
2. Repository governance and contributor/change-control instructions.
3. The current Technology Constitution for technology choices and policy constraints.
4. Explicit owner-approved decisions and dated decision records for their stated scope.
5. Current architecture and requirements records, once adopted.
6. Specialist qualification plans and runbooks for the exact target they cover.
7. Research dossiers and historical snapshots.
8. Public summaries, orientation notes and indexes.

This is a precedence rule, not permission to erase conflicts. Record material conflicts, identify affected files, and resolve them with a dated decision. Preserve historical records and label superseded conclusions rather than editing history to imply they were never held.

The FELOH Corpus remains the shared source for cross-practice identity, terminology, authorship and portfolio governance. WARENA remains authoritative for its engineering records and operational evidence.

## 4. Documentation families and current interpretation

| Family | Repository locations | How to interpret |
|---|---|---|
| Governance and policy | `AGENTS.md`, `GOVERNANCE.md`, `CONTRIBUTING.md`, `SECURITY.md`, Technology Constitution | Normative within their stated scope. |
| First principles and requirements | `WARENA-00`, `WARENA-01`, `architecture.md`, `CAPABILITY-MAP.md` | Charter and requirements documents remain proposed/initial until adopted; capability map is not a service guarantee. |
| Portfolio and public orientation | `ORIENTATION.md`, `PHILOSOPHY.md`, `PRACTICE.md`, `FOUNDATIONS.md`, portfolio alignment and name notes | Context and presentation. Shared identity decisions defer to FELOH Corpus. |
| Technology and candidate inventory | `STACK-REGISTER.md`, desktop profiles/decisions, technology qualification matrix, capability-and-technology audit | Candidate status is not approval, installation, compatibility or deployment. Check the date and evidence attached to each row. |
| Evidence and quality | `EVIDENCE-STATUS.md`, `VALIDATION.md`, quality-and-assurance and repository evidence audits | Controls claims and maturity; actual evidence must be retained. |
| Compute and workstation | EliteBook specification, Malleable Computer dossier, Gate A/Gate B plans, RDE audits/runbooks, `setup/` | Research/specification and qualification plans. No host state is inferred from a target specification. |
| Guix research programme | `docs/research/WGRP-001` through `WGRP-004` | Research specifications. Authentication, semantic extraction, inventory, build and platform qualification remain separate execution gates. |
| Networking, storage and services | network/federation, distributed storage, community networking, backup and network runbooks | Design and operational guidance for a specified deployment; no live service is implied by inclusion. |
| IKAI, GENJE and specialist media/spatial research | IKAI, XR, real-time I/O, creative technology, camera/display and movement research | Research and architecture inputs; not proof of a released product or qualified runtime. |
| Feasibility and regulatory research | Kenya telecommunications, cooperative law, payment, mobility and institutional studies | Dated research. Revalidate legal, regulatory, market and upstream facts before decisions. |
| Knowledge navigation | `docs/README.md`, `docs/knowledge-base-index.md`, `docs/FEASIBILITY-INDEX.md` | Navigation aids, not independent authorities. |

## 5. Evidence vocabulary

Use the repository's evidence vocabulary consistently:

- **LIVE:** currently operating in a named environment, with dated operational observation and recovery evidence.
- **PROTOTYPE:** built and run in a controlled environment with revision, commands, observed behaviour and limitations.
- **RESEARCH:** investigation or source review with method, date and uncertainty.
- **CONCEPT / PROPOSED:** specified or recommended but not demonstrated or formally adopted.
- **UNKNOWN:** insufficient, stale or ambiguous evidence.
- **NOT TESTED:** a defined test has not been run.
- **FAILED:** a test ran and did not meet its acceptance criteria.
- **HISTORICAL / SUPERSEDED:** retained for provenance; not the current decision baseline.

Use the exact local status labels defined by the relevant authoritative record; if a document uses a legacy label such as `ADOPTED`, `RETAINED`, `CONDITIONAL` or `DEFERRED`, explain whether it means policy direction, a bounded decision, or a tested state. These words must never be interpreted as “installed” or “deployed” without separate evidence.

**ATTESTATION SPECIFIED ≠ EXECUTED.** A plan, command, checklist, source link, passing documentation check or package listing is not operational proof.

## 6. Cross-cutting ecosystem boundaries

- FELOH is the human author and decision authority; the FELOH Corpus carries shared identity, governance and provenance.
- WARENA is the systems-engineering and infrastructure practice.
- NAKEBUSEN is the sole commercial and transaction interface: **ONLY NAKEBUSEN TRANSACTS.**
- IKAI is reflective-computing research, not a released product or WARENA product line.
- GENJE ZA WARENA is creative and embodied practice, not a WARENA product.
- A public website is a presentation and enquiry surface, not the authority for engineering status.
- WARENA repository content must not contain credentials, private keys, customer records or sensitive host/network data.

## 7. Technology and architecture discipline

Start with a real workload, its operator, system boundary, constraints and acceptance criteria. Then compare existing upstream projects and standards before selecting or creating components. Record source revision, licence, dependency chain, package/channel status, target compatibility, build/runtime results and maintenance cost.

The Technology Constitution remains binding for native-first, libre-first, local-first and user-control constraints, including its explicit JavaScript/web-runtime restrictions. The first-principles charter does not weaken or reinterpret those rules. Guix, GNU/Linux, Guile, RDE, GNUstep, X.Org, XLibre, Btrfs, Podman and other named technologies are candidates or established directions only within the precise scope and evidence stated in their records.

## 8. Required maintenance for every substantive document change

For each changed document:

1. Identify its audience, purpose, owner and authority level.
2. Preserve its original date and research provenance; add a review date rather than silently refreshing old findings.
3. State target workload, hardware/software assumptions and system boundary where relevant.
4. Mark maturity and separate fact, recommendation, decision, test result and unknown.
5. Link to the controlling policy and the next more authoritative or detailed record.
6. Check inbound and outbound links in both navigation indexes.
7. Record checks actually performed; do not claim tests that were not run.
8. Use a focused branch and pull request. Do not edit `main` directly.

## 9. Reconciliation limits and next actions

This pass establishes repository-wide navigation and common interpretation. It does not claim that every dated upstream reference has been freshly checked, every research conclusion remains current, every link has been externally tested, or every runbook is safe for an uninspected host.

The next substantive work is to:
1. maintain a document-level register with review dates and explicit supersession links;
2. perform source-by-source upstream revalidation for the technology candidates selected by a real workload;
3. reconcile the actual workstation inventory and recovery state before implementation;
4. convert requirements into bounded qualification experiments with recorded results;
5. retire duplicate or contradictory summaries only after their authoritative replacement is reviewed.

**Current result:** documentation architecture and navigation alignment proposed; no system, host, service, website or deployment changed.
