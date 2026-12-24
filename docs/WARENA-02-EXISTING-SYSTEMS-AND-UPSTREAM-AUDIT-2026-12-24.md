# WARENA-02 — Existing Systems and Upstream Audit

**Audit date:** 24 December 2026  
**Document ID:** WARENA-02-EXISTING-SYSTEMS-UPSTREAM-AUDIT  
**Status:** RESEARCH / DESK AUDIT · NOT QUALIFIED  
**Repository baseline:** `main` at `a4f393f1696909f94b3d1e516342b4274d9d69a4` (reviewed for this audit)  
**Scope:** WARENA repository evidence, existing architecture and research records, selected upstream status, dependencies, integration risks and qualification priorities  
**Authority:** WARENA engineering records; binding technology policy remains in the Technology Constitution; shared identity/governance remains with FELOH Corpus  
**Rule:** upstream exists ≠ packaged ≠ built ≠ integrated ≠ qualified ≠ deployed.

## 1. Executive assessment

WARENA has a substantial research and architecture record, but its technical maturity is predominantly **DOCUMENTATION / RESEARCH / PROPOSED**. The repository describes a coherent direction—capability-led systems engineering, GNU Guix as a reference foundation, local-first infrastructure, reproducible environments, native desktop research, creative computing, spatial research and community-oriented networking—but the implementation evidence is sparse.

The critical gap is not a shortage of candidate technologies. It is the lack of a single verified workload baseline, exact host inventory, authenticated and compatible channel set, reproducible build record, integrated test environment and demonstrated recovery evidence.

This audit therefore does not recommend adding more technologies or creating a broad new stack. It recommends narrowing the first qualification sequence and converting existing research into traceable, falsifiable tests.

### Principal findings

1. **The workstation is a model-family target, not a verified machine.** The EliteBook 835 G8 / Ryzen 5 PRO 5650U remains a reference family. Exact SKU, installed memory, storage, wireless IDs, firmware, current OS and recovery state remain unknown.
2. **Guix is the reference foundation by architecture decision, not a qualified host deployment.** The 1.5.0 release is recorded in the existing register, but this desk audit did not establish a newer official release or a verified WARENA channel lock. The pinned channel set and package inventory remain open work.
3. **RDE is an external upstream dependency, not a WARENA-owned codebase.** Its upstream documentation describes a Guix-based development environment and a changing API. Channel authentication, compatibility and build reproducibility are not established for WARENA.
4. **The desktop direction is appropriately staged but has multiple overlapping historical descriptions.** X.Org remains the control baseline; XLibre is a parallel evaluation candidate. A new XLibre 25.3.0 beta release was reported on 22 December 2026, so earlier 25.2.x/RC notes are historical. Gershwin has a multi-platform build/ISO workflow, but this does not establish a Guix package or WARENA build. Guile-WM remains experimental; WM-NG is a distinct WARENA concept.
5. **Several important upstream records need source relocation or revalidation.** TidalCycles' GitHub repository is archived and directs development to Codeberg. The old GitHub URL must not be treated as the active development source.
6. **The stack register has dated versions that are already stale.** Restic 0.20.0 supersedes the recorded 0.19.1 snapshot; Yggdrasil 0.5.15 is available; SuperCollider 3.14.1 is available. These are upstream observations only, not Guix package or host results.
7. **IKAI, GENJE and networking research are not one integrated system.** SLAM, livecoding, audiovisual tools, payment/network protocols and mirror compute have different workload, hardware, safety and latency requirements. They must be qualified independently.
8. **The CI workflow is documentation validation, not software or host qualification.** No runtime, build, hardware, backup-restore or production service evidence is inferred from a passing documentation check.

## 2. Audit method and evidence boundaries

This is a desk audit of the repository tree and selected documents on `main`, plus a targeted review of official upstream project pages/releases and technical documentation available on 24 December 2026. It is not a full source-code review of every upstream dependency, an SBOM, a licence opinion, a package-resolution run, a build, a benchmark or a host inspection.

Evidence is classified as:

- **Repository fact:** directly visible in a named WARENA file or workflow.
- **Upstream observation:** visible in an upstream project page, release record or manual at the stated review date.
- **Assessment:** engineering interpretation of the evidence and integration consequences.
- **Unknown / not tested:** no sufficient evidence was obtained.

No source URL or release page alone proves that the software is packaged by Guix, compatible with another selected version, built by WARENA, installed on a host, operating correctly or recoverable.

## 3. Repository inventory and document map

The current repository contains governance and policy, architecture and capability notes, evidence and validation controls, stack/desktop records, workstation and Guix qualification plans, specialist research, operational runbooks and a staging-only setup workspace.

| Area | Primary repository records | Audit interpretation |
|---|---|---|
| Governance and policy | `AGENTS.md`, `GOVERNANCE.md`, `CONTRIBUTING.md`, `SECURITY.md`, `TECHNOLOGY-CONSTITUTION-2026-11-17.md` | Normative. Read before architecture or implementation work. |
| First principles / capability | Proposed WARENA-00 and WARENA-01 (in PR #100), `architecture.md`, `CAPABILITY-MAP.md` | Capability-first model proposed; PR #100 is open/draft and not adopted. |
| Evidence / quality | `EVIDENCE-STATUS.md`, `VALIDATION.md`, `QUALITY-AND-ASSURANCE-2026-12-03.md`, `REPOSITORY-EVIDENCE-AUDIT-2026-10-26.md` | Strong evidence discipline exists on paper; must be applied to actual test records. |
| Technology inventory | `STACK-REGISTER.md`, `WARENA-TECHNOLOGY-QUALIFICATION-MATRIX-2026-12-06.md`, `WARENA-CAPABILITY-AND-TECHNOLOGY-AUDIT-2026-12-06.md` | Broad candidate register; many upstream snapshots need refreshing. |
| Workstation / desktop | `ELITEBOOK-835-G8-SOVEREIGN-WORKSTATION.md`, `DESKTOP-ARCHITECTURE.md`, `DESKTOP-PROFILES.md`, desktop candidate reconciliation | Design and research, not host-qualified. |
| Guix programme | WGRP-001 through WGRP-004; Gate A and Gate B plans; RDE audits and runbooks | Specification and research. Authentication, inventory, builds and target qualification remain separate gates. |
| Network / storage / services | network federation/payment, distributed storage, community network research, backup/network runbooks | Architecture and feasibility studies; no live deployment inferred. |
| IKAI / spatial | mirror-compute, XR compatibility, wearable integration, spatial/SLAM research | Research. No mirror or spatial pipeline is qualified. |
| GENJE / audiovisual | creative technology reference, realtime I/O, camera/display and livecoding research | Creative architecture candidates; latency and end-to-end performance not demonstrated. |
| Feasibility / institutional | Kenya telecommunications, cooperative law, payments, mobility and institutional studies | Dated research; legal and regulatory claims require current expert/source validation before action. |
| Setup workspace | `setup/README.md` | Explicitly no executable host configuration, channel lock, package overlay or service activation. |

### Repository hygiene observations

- The repository correctly separates WARENA-owned architecture from external upstream repositories such as RDE, dwl-guile and home-service-dwl-guile.
- The root documentation indexes are useful but duplicate some descriptions and historical status. This audit should become the central cross-cutting technology review; specialist records remain the detailed evidence.
- Several records have inconsistent review dates and legacy maturity words such as ADOPTED, RETAINED, CONDITIONAL and BASELINE. They must be interpreted as scoped design decisions, not implementation states.
- The current setup workspace deliberately has no guessed configuration. Preserve this restraint.
- Earlier documents occasionally describe old intended defaults that are superseded by later decisions. Use explicit supersession links; do not silently erase the historical record.

## 4. Capability-to-system mapping

The following mapping connects the initial WARENA capability domains to current candidate systems and evidence gaps. It is not a declaration that every domain is a product or an operational service.

| Capability domain | Existing candidates / records | Current maturity | Main missing evidence |
|---|---|---|---|
| People, governance and authority | FELOH Corpus governance, repository policy, human-authorized agent design | DOCUMENTED / PROPOSED | Adopted authority model for each deployed system; tested permission/revocation paths |
| Compute and execution | GNU Guix, GNU/Linux, Guile, RDE, GNUstep/Gershwin, Podman | RESEARCH / ARCHITECTURE | Authenticated channel set, package resolution, clean builds, host and workload tests |
| Information and storage | Btrfs, ext4, SQLite, Restic, distributed filesystem research | RESEARCH | Actual data classes, storage target, backup repository, representative restore, integrity and migration tests |
| Communication and networking | nftables, OpenSSH, NetworkManager, Yggdrasil, GNUnet, community networking | RESEARCH / FEASIBILITY | Threat model, topology, exact versions, peer tests, access-control and recovery evidence |
| Services and integration | Shepherd, local services, messaging/event systems, M-PESA/Daraja feasibility | CONCEPT / RESEARCH | Service contracts, authentication, lifecycle, observability, sandboxing and integration tests |
| Security and trust | Guix channel authentication, signing, KeePassXC/pass, nftables, permission broker concepts | DOCUMENTED / RESEARCH | Key custody, channel verification, threat model, incident drills, adversarial tests |
| Physical infrastructure and energy | EliteBook, LinkStar H68K, solar/battery and edge research | RESEARCH / UNKNOWN | Exact inventory, power draw, thermal envelope, resilience and environmental tests |
| Operations and continuity | runbooks, Restic, Btrfs, Guix generations, evidence register | DOCUMENTED / NOT EXECUTED | Restore drills, rollback, monitoring, update/retirement procedures and named operators |

## 5. Upstream status review — selected priority systems

The status below records a limited, dated upstream observation. It does not replace a full source, licence, dependency, security-advisory or Guix package audit.

| Component | Upstream observation available 24 Dec 2026 | WARENA disposition | Required next verification |
|---|---|---|---|
| GNU Guix | Existing register records Guix 1.5.0 released 23 Jan 2026. This pass found no sufficiently authoritative evidence of a later stable release; do not infer that none exists. | Reference foundation remains; host qualification not executed. | Verify official release/tag and commit; pin authenticated channels; evaluate packages/services for the nominated workload; test substitutes and source builds. |
| GNU Guix channels | Manual documents authenticated channel introductions, pinned revisions and reproducible channel descriptions. | Required control mechanism, not yet a WARENA lock. | Authenticate every channel introduction; record commit, signing identity and trust root; generate and retain `channels.scm` / `guix describe` evidence. |
| RDE | Upstream README describes a Guix-based, Scheme-configured development environment; API is subject to change. It is an external project. | Upstream-first dependency candidate; no WARENA fork. | Check canonical source on SourceHut, current commit, channel introduction, licence, supported Guix baseline and a clean isolated build. |
| GNU Guile | A 3.0.12 version appears in current package index evidence, but this is not an official GNU release record. | Scheme language/runtime direction. | Confirm official GNU release announcement, Guix package version and module compatibility; do not infer WARENA installation. |
| GNU Shepherd | Existing register records 1.0.9 from Dec 2025. | Service supervision candidate within Guix architecture. | Recheck GNU release record, Guix package revision, service lifecycle and dependency semantics. |
| GNU Hurd / ChildHurd | Third-party Guix/Hurd status notes describe an experimental target and very limited package coverage; not an official current package-coverage guarantee. | Laboratory research only; not workstation target. | Use official Guix/Hurd commits and build farm data; measure package coverage at a pinned revision; test ChildHurd in an isolated VM. |
| X.Org Server | Retained as the X11 control baseline in WARENA desktop decisions. | Baseline for compatibility comparisons. | Pin server, driver and Mesa versions; run display, input, suspend/resume and app matrix. |
| XLibre | XLibre 25.3.0 was reported released 22 Dec 2026 as a beta-quality branch intended for testing. Project site describes a community-managed X11 server. | Parallel candidate; not a replacement baseline yet. | Inspect signed release/tag and changelog; compare security fixes, driver compatibility, build/package status and test same workload against X.Org. |
| Gershwin / GNUstep | Upstream describes a GNUstep-based desktop and a multi-component build orchestrator; build documentation requires Clang/LLVM, GNUstep Make and X.Org development headers. | First-class packaging research target; no WARENA Guix build established. | Pin every component; resolve Objective-C ABI/runtime, compiler and library dependencies; build cleanly in Guix; test login/session, applications, input, display and rollback. |
| libobjc2 | Upstream release page lists 2.3 as latest in the surfaced evidence. | GNUstep runtime dependency candidate. | Verify tag, ABI compatibility and compiler matrix against selected GNUstep Base/GUI/Back revisions. |
| Guile-WM / WM-NG | WARENA's audit separates external Guile-WM from the distinct WM-NG concept. | Guile-WM experimental; WM-NG concept/research. | Confirm current upstream activity and supported dependencies; do not treat old push timestamps as definitive without querying source; define native ownership boundary before prototype. |
| Restic | Upstream release page lists 0.20.0 (19 Nov 2026), superseding the register's 0.19.1 snapshot. | Backup candidate; no restore evidence. | Verify release signature/checksum, backend suitability, encryption/key recovery and representative restore. |
| Yggdrasil | Upstream release page lists 0.5.15 (24 Oct 2026); release notes include Go 1.26 build requirement. | Overlay network candidate, not a default service. | Verify signed tag, build toolchain, routing/security model, peer lifecycle, NAT/firewall and recovery tests. |
| SuperCollider | Upstream release page lists 3.14.1 (24 Nov 2026). | GENJE audiovisual/audio synthesis candidate. | Check audio backend and language/server package availability; benchmark end-to-end audio latency and stability on target hardware. |
| TidalCycles | GitHub repository is archived and directs development to Codeberg; GitHub releases are historical. | Livecoding language remains a candidate; source-of-truth URL must be updated. | Audit Codeberg canonical repository, releases, dependencies, license and SuperCollider integration. |
| RTAB-Map | ROS index lists RTAB-Map 0.23.14 and active ROS 2 package records; project supports RGB-D, stereo and lidar mapping. | IKAI/spatial perception candidate, not mirror authority. | Select camera/sensor and ROS distribution; test CPU/GPU load, calibration, latency, drift, map storage and privacy boundaries. |
| PipeWire | Existing WARENA record treats PipeWire as preferred multimedia candidate. This pass did not establish a fresh release/package/build result. | Candidate, not qualified. | Verify official release, Guix package, ALSA/JACK/Pulse compatibility, device graph and real-time latency. |
| GNUnet / GNU Taler | Existing research dossiers cover federation and payment architecture; this pass did not validate a current stable release or integration. | Protocol/research candidates; no payment core or integration claimed. | Recheck official release/security status, protocol scope, deployment model, legal/payment obligations and threat model. |

### Source observations

- GNU Guix manual: https://guix.gnu.org/manual/en/ — channel introductions, pinned channel revisions and substitute semantics.
- RDE upstream mirror: https://github.com/abcdw/rde and canonical source referenced by its README: https://sr.ht/~abcdw/rde/
- Gershwin project: https://github.com/gershwin-desktop/gershwin-desktop
- Gershwin build guide: https://gershwin-desktop.github.io/docs/developer/building.html
- XLibre project: https://www.xlibre.net/ and release source: https://github.com/xlibre-debian/xlibre-server
- GNUstep libobjc2 releases: https://github.com/gnustep/libobjc2/releases
- Restic releases: https://github.com/restic/restic/releases
- Yggdrasil releases: https://github.com/yggdrasil-network/yggdrasil-go/releases
- SuperCollider releases: https://github.com/supercollider/supercollider/releases
- TidalCycles canonical project: https://codeberg.org/uzu/tidal (GitHub archive: https://github.com/tidalcycles/Tidal)
- RTAB-Map: https://github.com/introlab/rtabmap and ROS index: https://index.ros.org/r/rtabmap/

## 6. Important corrections to the existing stack record

The following corrections should be applied to `STACK-REGISTER.md` when the register receives its next focused maintenance pass:

1. **Restic:** change the old 0.19.1 row to a historical snapshot and add 0.20.0 as the latest observed upstream release (19 Nov 2026). Guix package and restore remain UNKNOWN.
2. **Yggdrasil:** add 0.5.15 as the latest observed release (24 Oct 2026), replacing 0.5.13/0.5.14 as the current observation. Note Go 1.26 build requirement from release notes. Package and deployment remain UNKNOWN.
3. **XLibre:** add 25.3.0 beta (reported 22 Dec 2026) and preserve 25.2.x/RC notes as historical. The beta label means evaluation, not production recommendation.
4. **SuperCollider:** add 3.14.1 (24 Nov 2026) as latest observed release; runtime/audio qualification remains UNKNOWN.
5. **TidalCycles:** mark the GitHub repository ARCHIVED / HISTORICAL MIRROR; use Codeberg as canonical development source. Re-audit source and release history there.
6. **RDE:** record canonical SourceHut URL as primary upstream and GitHub as a mirror; do not infer that GitHub activity alone represents canonical upstream state.
7. **GNU Guile:** treat the surfaced 3.0.12 package index as a lead only. Confirm the official GNU release record before updating the register's upstream-version field.
8. **GNU Hurd package coverage:** do not quote the third-party 1.7% estimate as a current official figure. Measure using the pinned Guix revision and `guix weather --system=...`; retain timestamp and command output.
9. **Gershwin:** describe its upstream multi-platform build orchestration accurately, but do not imply that the upstream ISO pipeline proves a Guix package, reproducible Guix build or WARENA desktop.
10. **All other rows:** retain historical date and mark REVALIDATION REQUIRED until exact upstream source, licence, package/channel and target evidence are refreshed.

## 7. Integration and dependency risk

### 7.1 Foundation risk — Guix / RDE / channels

The highest leverage technical risk is not Guix itself; it is the reproducibility and authentication of the combined channel set. RDE, nonguix and any local channel must have independently verified introductions and pinned commits. A source URL plus a branch name is not an immutable baseline. Substitutes are a performance and availability mechanism, not a substitute for source trust or build evidence.

**Gate:** WGRP-001/002 before semantic inventory and package integration; WGRP-003/004 before treating an inventory as complete.

### 7.2 Desktop risk — compiler, ABI and display server

Gershwin packaging combines multiple upstream repositories and the Objective-C runtime, GNUstep libraries, Clang/LLVM and X.Org development interfaces. The main risk is cross-version ABI/build compatibility and session integration, not merely whether each repository exists. XLibre introduces a second X server implementation and must be evaluated independently against the X.Org baseline.

**Gate:** Gate A foundation first; Gate B component pinning/build; then runtime/session integration and recovery.

### 7.3 Storage and continuity risk

Btrfs snapshots, Guix generations and Restic backups solve different problems. A filesystem snapshot is not an independent backup; a Guix generation is not user-data recovery; a successful backup job is not a verified restore. The storage architecture must specify data classes, retention, encryption, off-device copy, key custody, integrity checks and restoration objectives.

**Gate:** representative restore to a separate target, plus documented key recovery and rollback.

### 7.4 Network and trust risk

Yggdrasil, GNUnet, ordinary IP networking, SSH, federation and payment systems are not interchangeable. Each has distinct routing, identity, threat, operational and regulatory boundaries. Avoid introducing overlay networking or payment infrastructure merely because it is available.

**Gate:** one explicit use case, threat model, topology, identity model, exposure review and tested revocation/recovery.

### 7.5 Real-time creative and spatial risk

GENJE audio/video workloads and IKAI spatial workloads need measured end-to-end latency, synchronization, sensor support, thermal behaviour and sustained resource use. A package build or a synthetic benchmark cannot substitute for a complete capture-to-output test. A mirror must remain useful when compute is off; perception must not silently become biometric authority.

**Gate:** define one narrow end-to-end workload and record hardware, timing, dropped frames/audio, CPU/GPU/memory use, data retention and failure behaviour.

## 8. Prioritised engineering sequence

| Priority | Work item | Why now | Exit evidence |
|---|---|---|---|
| P0 | Select the first workload to qualify | Requirements cannot be precise without a workload | Owner-approved workload statement, system boundary and acceptance criteria |
| P1 | Complete exact reference-host inventory and recovery readiness | Prevent unsafe or fictional host assumptions | Redacted inventory, independent backup and representative restore, bootable recovery path |
| P2 | Authenticate and pin Guix + RDE + required channel inputs | Establish trustworthy reproducible baseline | Channel introductions, commits, signatures, source provenance and `guix describe` record |
| P3 | Run WGRP-001 to WGRP-004 in staged order | Replace conceptual inventory with auditable inventory | Static and semantic inventory, package/service/module schema, test results and limitations |
| P4 | Qualify minimal Guix foundation (Gate A) | Establish recoverable host baseline | Build/install provenance, hardware matrix, generation rollback and independent recovery |
| P5 | Qualify one workload-specific environment | Prove value before expanding stack | Clean build, runtime, integration and acceptance record |
| P6 | Evaluate desktop / storage / network / spatial tracks separately | Prevent cross-domain scope creep | Track-specific test matrix and evidence |
| P7 | Review operational handover and maintenance cost | Ensure systems can be carried forward | Restore/incident/update drills, docs, ownership and retirement path |

Do not start with a complete desktop, agent platform, community network, payment system or all-in-one mirror. Each introduces additional dependencies before the foundation and workload are validated.

## 9. Workload candidates requiring owner selection

The repository currently documents multiple plausible workload families. This audit does not silently choose one:

- **A — Sovereign workstation:** GNU/Linux/Guix, Emacs/Org, Guile, development and documentation workflows.
- **B — Creative realtime workstation:** SuperCollider, Tidal, audio/MIDI, video and livecoding.
- **C — Spatial / IKAI research node:** camera/sensor capture, RTAB-Map/SLAM, local processing and reflective interfaces.
- **D — Local infrastructure node:** network services, storage, backups, federation and edge compute.
- **E — Community service environment:** constrained bandwidth, multi-user access, power continuity, maintenance and service handover.

These may eventually share a common foundation, but their acceptance criteria differ. The first qualification must be anchored in one primary workload; secondary workloads can be layered after the foundation is stable.

## 10. Audit decisions and open questions

### Decisions supported by current evidence

- Keep WARENA capability-first and workload-led.
- Keep GNU Guix as the reference foundation for the first qualification, without treating it as the only possible host.
- Keep the exact workstation inventory and recovery gate before installation.
- Keep X.Org as control baseline; evaluate XLibre 25.3.0 beta separately.
- Keep Gershwin as a packaging research target, not a default session.
- Keep Guile-WM experimental and separate from WM-NG.
- Keep IKAI, GENJE, network and payment research as separate qualification tracks.
- Retain historical upstream snapshots with dates and supersession notes.
- Do not create an implementation or deployment claim from this audit.

### Questions that remain open

1. Which workload is the first reference qualification target?
2. What is the exact EliteBook product number, memory configuration, storage device, Wi-Fi/Bluetooth hardware and firmware baseline?
3. What independent backup and recovery medium are available?
4. Which Guix channels are actually required for the first workload, and which can be deferred?
5. What is the minimum acceptable offline workflow and substitute/build strategy?
6. What are the first measurable acceptance targets: build reproducibility, boot/recovery, audio latency, spatial tracking, service availability or another workload-specific measure?

## 11. Limitations and next audit pass

This pass did not:

- enumerate every package in the Guix package set;
- inspect every upstream source tree, commit, licence or security advisory;
- resolve any Guix package or channel;
- execute WGRP extraction or inventory scripts;
- build any package or system image;
- inspect the actual EliteBook or LinkStar hardware;
- run performance, latency, security, backup/restore or recovery tests;
- modify host configuration, services, public website or production infrastructure.

The next pass should be a source-level and package-level audit of the single selected workload. It should include signed source/tag verification, licence review, dependency graph, Guix package definition, exact channel pin, clean build, test matrix and retained evidence.

**Current conclusion:** WARENA's architecture and research portfolio are sufficiently developed to begin controlled qualification, but not sufficiently evidenced to claim a working integrated stack. The correct next action is workload selection and host/recovery inventory—not more technology accumulation.
