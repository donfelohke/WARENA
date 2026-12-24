# WARENA Technical Knowledge Base

**Status: PROPOSAL / DOCUMENTATION BASELINE.** This index organises operational knowledge; it does not assert that any host, network, Guix/RDE profile, backup, or deployment has been built or tested.

## Reading path

1. Identify the domain and target system.
2. Record the current baseline before changing anything.
3. Read the applicable runbook and state prerequisites, risks, rollback, and acceptance tests.
4. Prefer read-only or isolated tests before disruptive changes.
5. Record exact commands, revisions, observed results, and limitations.
6. Change status only when evidence supports it.

## Current research additions · 30 November 2026

- **[WARENA COMPUTE — The Malleable Computer Technical Research & Implementation Plan](WARENA-COMPUTE-MALLEABLE-COMPUTER-TECHNICAL-RESEARCH-AND-IMPLEMENTATION-PLAN-2026-11-30.md)** — Guix foundation recommendation, Gershwin packaging strategy, Guile-WM maturity audit, XLibre evaluation, human-governed AI agent control plane, 12-week implementation programme and decision register (G1–G5). Research and architecture proposal only.

## Current research additions · 29 November 2026

- **[Sovereign Computing & Community Infrastructure — Feasibility and Institutional Design Study](WARENA-SOVEREIGN-COMPUTING-AND-COMMUNITY-INFRASTRUCTURE-FEASIBILITY-AND-INSTITUTIONAL-DESIGN-STUDY-2026-11-29.md)** — primary research document covering technical architecture, enterprise Linux commercial lessons, Debian-style constitutional governance, Kenyan community-network and cooperative regulatory context, economic models, phased roadmap and foundational charter draft. Research and architecture proposal only; no production systems or legal entities established.
- **[Kenyan Institutional and Regulatory Architecture — Cooperative-law assessment](KENYAN-INSTITUTIONAL-AND-REGULATORY-ARCHITECTURE-COOPERATIVE-LAW-ASSESSMENT-2026-11-29.md)** — dedicated legal and institutional design input. Statutory findings with corrections, design constraints preserving WARENA capability boundary and NAKEBUSEN commercial exclusivity, evidence register. No cooperative formation initiated.

## Current research additions · 27 November 2026

- [Freedom in machine-learning applications](research/WARENA-FREEDOM-IN-MACHINE-LEARNING-RESEARCH-2026-11-27.md) — full-stack user-freedom evaluation, prompted by the FSF announcement.
- [Utility Shell, Kernel Boundaries and Composable Systems](research/WARENA-UTILITY-SHELL-KERNEL-AND-COMPOSABLE-SYSTEMS-RESEARCH-2026-11-27.md) — reuse-first architecture research across shells, kernels, IPC, services and real-time I/O.

## Domain map

| Area | Document | Purpose |
|---|---|---|
| Service UX and handover | [digital-service-ux-sop.md](digital-service-ux-sop.md) | Discovery, scope, acceptance tests, evidence, handover and service feedback |
| Architecture | [architecture.md](architecture.md) | Boundaries, layers, evidence rules |
| Reproducibility | [reproducibility-plan.md](reproducibility-plan.md) | Staged environment/deployment plan |
| GNU Guile ecosystem | [GNU-GUILE-ECOSYSTEM-AUDIT-2026-10-30.md](GNU-GUILE-ECOSYSTEM-AUDIT-2026-10-30.md) | Curated project survey, WARENA dispositions, source-audit and qualification gates |
| RDE / DWL-Guile integration | [RDE-DWL-GUILE-REUSE-AUDIT-2026-10-28.md](RDE-DWL-GUILE-REUSE-AUDIT-2026-10-28.md) | Upstream age, dependency pins, Home service lifecycle, REPL risks and qualification gates; X11-first policy remains authoritative |
| Host inventory | [host-inventory-template.md](host-inventory-template.md) | Hardware, firmware, OS, interfaces |
| Reproducible environments | [reproducible-environment-runbook.md](reproducible-environment-runbook.md) | Pinning, evaluation, build evidence |
| Network services | [network-services-runbook.md](network-services-runbook.md) | Topology, access, service checks |
| Network and federation architecture | [NETWORK-FEDERATION-AND-PAYMENT-ARCHITECTURE-2026-11-20.md](NETWORK-FEDERATION-AND-PAYMENT-ARCHITECTURE-2026-11-20.md) | GNUnet, Reticulum, libp2p, Yggdrasil, ActivityPub, Pubstrate, Goblins/OCapN, Taler, Kenyan mobile-money integration, security and Guix/Shepherd boundaries |
| Distributed storage and AFS | [DISTRIBUTED-STORAGE-AFS-COMPARISON-2026-11-20.md](DISTRIBUTED-STORAGE-AFS-COMPARISON-2026-11-20.md) | OpenAFS cells/volumes/callbacks and comparison with NFS, SMB, Ceph, GlusterFS, Syncthing, Tahoe-LAFS, IPFS and backup |
| Backup and restore | [backup-restore-runbook.md](backup-restore-runbook.md) | Integrity and recovery tests |
| Desktop candidate study | [desktop-stack-decision-2026-11.md](desktop-stack-decision-2026-11.md) | Historical Nix/Niri/Noctalia comparator; current priority is X11-first |
| Desktop architecture | [DESKTOP-ARCHITECTURE.md](DESKTOP-ARCHITECTURE.md) | Current X11-first policy: X.Org baseline, separate XLibre qualification, Gershwin and Guile-WM/WM-NG session tracks |
| Omarchy / Omaxian comparative study | [OMARCHY-OMAXIAN-GUIX-DESKTOP-ARCHITECTURE-RESEARCH-2026-11-22.md](OMARCHY-OMAXIAN-GUIX-DESKTOP-ARCHITECTURE-RESEARCH-2026-11-22.md) | Product integration, Quattro shell consolidation, X11 portability, Guix reproducibility and a proposed modular native WARENA architecture; RESEARCH only |
| External configuration references | [FORK-AND-CONFIGURATION-ARCHITECTURE-2026-11.md](FORK-AND-CONFIGURATION-ARCHITECTURE-2026-11.md) | WARENA owns its configuration and integration policy; Guile compositor projects are external references, not WARENA-owned forks |
| Stack register | [STACK-REGISTER.md](STACK-REGISTER.md) | Upstream vs Guix vs host evidence |
| GNU Hurd + Nix research | [research/gnu-hurd-nix-compatibility-and-cross-build-2026-11.md](research/gnu-hurd-nix-compatibility-and-cross-build-2026-11.md) | Hurd/Guix status including 64-bit Guix 1.5.0 milestone, Nix feasibility, Childhurd experiment gates |
| GNU Hurd / Guix tracker | [research/hurd/README.md](research/hurd/README.md) | Upstream Hurd/Mach/Guix activity, ChildHurd integration, package-coverage refresh and reproducible experiment protocol |
| Master technology register | [FELOH_Master_Technology_Register_WARENA_Implementation_Handbook_2026.10_R2.md](FELOH_Master_Technology_Register_WARENA_Implementation_Handbook_2026.10_R2.md) | Consolidated technology inventory and implementation guidance |
| Computer science foundations | [FOUNDATIONAL-CS-LEARNING-AND-SYSTEMS-REFERENCES-2026-11.md](FOUNDATIONAL-CS-LEARNING-AND-SYSTEMS-REFERENCES-2026-11.md) | Nine-subject syllabus scaffold, language study and reproducible learning evidence |
| Sovereign workstation setup | [ELITEBOOK-835-G8-SOVEREIGN-WORKSTATION.md](ELITEBOOK-835-G8-SOVEREIGN-WORKSTATION.md) | HP EliteBook 835 G8 target, Emacs, Guix/RDE, human-governed agent architecture, host inventory and staged qualification gates |
| Workstation setup workspace | [../setup/README.md](../setup/README.md) | Planned staging tree only; no executable host configuration or deployment |
| LinkStar-H68K network appliance | [research/linkstar-h68k-network-appliance-2026-11.md](research/linkstar-h68k-network-appliance-2026-11.md) | Article-reported hardware, unknowns, candidate roles and qualification gates |
| Distributed filesystems and networked storage | [research/DISTRIBUTED-FILESYSTEMS-AND-NETWORKED-STORAGE-2026-11-20.md](research/DISTRIBUTED-FILESYSTEMS-AND-NETWORKED-STORAGE-2026-11-20.md) | OpenAFS/AFS and alternatives; architecture, security, Guix/Shepherd feasibility, performance and recovery gates |
| GNUstep–Guile / GOOPS compatibility | [GNUstep Guile GOOPS compatibility audit](GNUSTEP-GUILE-GOOPS-COMPATIBILITY-AUDIT-2026-11-18.md) | Historical bridge limits, GOOPS distinction and modern compatibility gates |
| Identity and Sheng context | [WARENA-NAME-NOTE.md](WARENA-NAME-NOTE.md) | Owner-confirmed technical expansion, Kenyan Sheng resonance and source qualifications |
| IKAI wearable integration | [IKAI-WEARABLE-PLATFORM-INTEGRATION-2026-11-18.md](IKAI-WEARABLE-PLATFORM-INTEGRATION-2026-11-18.md) | WARENA infrastructure boundary, Guix/Scheme services, media, IPC, OpenXR and operational qualification |
| Sovereign Computing institutional design | [WARENA-SOVEREIGN-COMPUTING-AND-COMMUNITY-INFRASTRUCTURE-FEASIBILITY-AND-INSTITUTIONAL-DESIGN-STUDY-2026-11-29.md](WARENA-SOVEREIGN-COMPUTING-AND-COMMUNITY-INFRASTRUCTURE-FEASIBILITY-AND-INSTITUTIONAL-DESIGN-STUDY-2026-11-29.md) | Technical, economic, regulatory and constitutional feasibility of a federated libre-first cooperative infrastructure model |
| Kenyan cooperative-law assessment | [KENYAN-INSTITUTIONAL-AND-REGULATORY-ARCHITECTURE-COOPERATIVE-LAW-ASSESSMENT-2026-11-29.md](KENYAN-INSTITUTIONAL-AND-REGULATORY-ARCHITECTURE-COOPERATIVE-LAW-ASSESSMENT-2026-11-29.md) | Statutory findings, design constraints and evidence register for any prospective independent community institution |
| Malleable Computer architecture | [WARENA-COMPUTE-MALLEABLE-COMPUTER-TECHNICAL-RESEARCH-AND-IMPLEMENTATION-PLAN-2026-11-30.md](WARENA-COMPUTE-MALLEABLE-COMPUTER-TECHNICAL-RESEARCH-AND-IMPLEMENTATION-PLAN-2026-11-30.md) | Guix foundation, Gershwin packaging, Guile-WM audit, XLibre evaluation, human-governed agent control plane and implementation programme |

| Sovereign Movement Systems | [research/SOVEREIGN-MOVEMENT-SYSTEMS-RESEARCH-2026-11-21.md](research/SOVEREIGN-MOVEMENT-SYSTEMS-RESEARCH-2026-11-21.md) | EV software, embedded systems, CAN, charging, nduthi/matatu use cases, off-grid energy, portable storage and Kenyan policy; research only |

## Status vocabulary

- `LIVE` — current operation evidenced with owner and review date.
- `PROTOTYPE` — experimentally implemented; limitations stated.
- `RESEARCH` — investigation/evidence gathering.
- `CONCEPT` — design not implemented.
- `HISTORICAL` — retained record, not asserted current.
- `SUPERSEDED` — replaced by a named revision or decision.
- `UNKNOWN` — status cannot currently be established.

A document is not implementation evidence. A syntax check is not a deployment test; deployment is not a recovery test.

## Historical portfolio alignment

- [WARENA Portfolio Alignment (2026-10-31)](portfolio-alignment-2026-10-31.md) — historical NAKEBUSEN-parent framing; superseded for current domain relationships by the [F3L0H Sovereign Master Corpus](https://github.com/donfelohke/feloh-corpus/blob/main/docs/FELOH-SOVEREIGN-MASTER-CORPUS-2026-11-20.md).

## Ecosystem interfaces

- [FELOH Corpus](https://github.com/donfelohke/feloh-corpus): shared definitions, governance, decision provenance.
- [NAKEBUSEN](https://github.com/donfelohke/NAKEBUSEN): customer-facing services and business operations. Do not copy private customer data here.
- [IKAI](https://github.com/donfelohke/Ikai): reflective-compute research and privacy boundaries.
- [GENJE](https://github.com/donfelohke/Genje): creative computation and performance environments.
- [engstrand-config/dwl-guile](https://github.com/engstrand-config/dwl-guile): external Guile-configurable compositor reference (research).
- [engstrand-config/home-service-dwl-guile](https://github.com/engstrand-config/home-service-dwl-guile): external Guix Home integration reference (research).

## Minimum evidence for an operational claim

Record repository commit, target hardware/software, configuration inputs, commands, expected and observed results, test date, operator, limitations, and recovery path. Redact secrets and personal data. If evidence is missing, use `UNKNOWN` or `NOT VERIFIED`.

## WARENA COMPUTE reconciliation — 2026-11-30

- [The Malleable Computer research update](WARENA-COMPUTE-RESEARCH-UPDATE-2026-11-30.md) — reconciles Guix, Gershwin, Guile-WM, WM-NG, X.Org/XLibre, EliteBook qualification, multimedia, storage recovery and human-governed agent decisions. Research only; no installation, benchmark or deployment claimed.

## Canonical policy — 2026-11-17

- [Technology Constitution](TECHNOLOGY-CONSTITUTION-2026-11-17.md) — WARENA identity, native-first / libre-first / local-first policy, JavaScript prohibition, Stallman reference and IKAI boundary.
- Current desktop direction (reconciled 2026-11-30): X11-first; X.Org baseline; XLibre parallel evaluation; Gershwin is a first-class packaging prototype, not a default; upstream Guile-WM is experimental, not a default; WM-NG is a separate WARENA native C/XCB + Guile-policy research track. external Wayland/dwl-guile references remain secondary/experimental; Sway is a comparison/recovery baseline. See [WARENA COMPUTE research update](WARENA-COMPUTE-RESEARCH-UPDATE-2026-11-30.md).

## African histories and sovereign technological futures

- [Black Hinterland — Technology, Infrastructure and Sovereign Futures (2026-11-22)](BLACK-HINTERLAND-TECHNOLOGY-AND-SOVEREIGN-FUTURES-2026-11-22.md) — WARENA's bounded study of historical technologies, infrastructure, institutions and contemporary technological sovereignty.
- Shared history, chronology, source register and evidence standards: [FELOH Corpus master dossier](https://github.com/donfelohke/feloh-corpus/blob/main/docs/BLACK-HINTERLAND-BEFORE-AFRICA-MASTER-DOSSIER-2026-11-22.md).

## Current systems research alignment — 2026-11-22

See [WARENA systems and infrastructure update](ECOSYSTEM-UPDATE-2026-11-22.md) for REFLECTION± infrastructure responsibilities, real-time bidirectional I/O validation priorities, upstream/fork provenance and the current X11-first desktop boundary.

## Real-time I/O and display pipelines

- [Real-Time Bidirectional I/O and Display Pipelines](REALTIME-BIDIRECTIONAL-IO-AND-DISPLAY-PIPELINES-2026-11-22.md) — candidate native interfaces and measurement contract for camera/display/compute systems.

## Omarchy / Omaxian comparative desktop research — 2026-11-22

- [Omarchy, Omaxian and the Reproducible Desktop](OMARCHY-OMAXIAN-GUIX-DESKTOP-ARCHITECTURE-RESEARCH-2026-11-22.md) — Omarchy Quattro product and shell integration, Omaxian X11 portability case study, Quickshell/QML policy boundary, Guix generations/provenance, proposed modular native architecture, extension threat model and validation gates. **RESEARCH / ARCHITECTURE ANALYSIS; no WARENA implementation or deployment claimed.**

## Cooperative and federated infrastructure — 2026-11-27

- [Cooperative, Federated Computing and Embodied Interaction — cross-domain synthesis](https://github.com/donfelohke/feloh-corpus/blob/main/docs/research/COOPERATIVE-FEDERATED-COMPUTING-AND-EMBODIED-INTERACTION-SYNTHESIS-2026-11-27.md) — navigation across Hurd service architecture, agent permissions, federation, cooperative ownership, real-time I/O, IKAI and GENJE. Detailed WARENA network/federation research remains in [Cooperative networking and self-hosted services](research/cooperative-networking-and-self-hosted-services-2026-11-23.md).

## Capability and foundation audit — 6 December 2026
- **[WARENA Capability & Technology Audit — Reference Workstation and GNU/Linux Foundation](WARENA-CAPABILITY-AND-TECHNOLOGY-AUDIT-2026-12-06.md)** — reference hardware inventory, freedom/compatibility profiles, kernel/graphics, storage/recovery, Guix/RDE, networking/security, desktop and toolchain requirements; includes stable IDs, experiments and risks. NOT EXECUTED.

## Desktop and packaging reconciliation · 6 December 2026

- [WARENA Desktop and Packaging Candidate Reconciliation](WARENA-DESKTOP-AND-PACKAGING-CANDIDATE-RECONCILIATION-2026-12-06.md) — category distinctions and adoption status for Guix/Nonguix/RDE, Nix/NixOS, X.Org/XLibre, Gershwin, Guile-WM, Niri and Noctalia. Research only; no host installation or runtime validation claimed.
- [FELOH Technology & Tooling Execution Register](https://github.com/donfelohke/feloh-corpus/blob/main/docs/FELOH-TECHNOLOGY-AND-TOOLING-EXECUTION-REGISTER-2026-12-06.md) — portfolio-wide pursuit-to-capability map and evidence gates.

## Portfolio technology programme · 6 December 2026
- [WARENA Desktop and Packaging Candidate Reconciliation](WARENA-DESKTOP-AND-PACKAGING-CANDIDATE-RECONCILIATION-2026-12-06.md) — candidate categories, decisions, upstream checks and staged qualification for the desktop and packaging stack. Research only.
- [FELOH Technology & Tooling Execution Register](https://github.com/donfelohke/feloh-corpus/blob/main/docs/FELOH-TECHNOLOGY-AND-TOOLING-EXECUTION-REGISTER-2026-12-06.md) — cross-pursuit capability map and portfolio-wide adoption gates.


## Documentation authority and research additions · 24 December 2026

- [Repository-wide documentation reconciliation](WARENA-DOCUMENTATION-RECONCILIATION-2026-12-24.md) — authority, precedence and maturity rules across policy, architecture, research, qualification and runbooks.
- [WARENA-00 — First-Principles Charter](WARENA-00-FIRST-PRINCIPLES-CHARTER-2026-12-24.md) — proposed charter; review and adoption pending.
- [WARENA-01 — Requirements and Capability Model](WARENA-01-REQUIREMENTS-AND-CAPABILITY-MODEL-2026-12-24.md) — initial workload-led requirements framework.
- [WARENA-02 — Existing Systems and Upstream Audit](WARENA-02-EXISTING-SYSTEMS-AND-UPSTREAM-AUDIT-2026-12-24.md) — desk research and qualification priorities; no implementation or host qualification claimed.

The Technology Constitution remains binding. This index does not adopt proposed governance text or upgrade research maturity.
