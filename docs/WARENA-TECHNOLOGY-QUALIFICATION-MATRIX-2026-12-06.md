# WARENA Technology Qualification Matrix — Pursuit, Workload and Evidence

**Document ID:** WARENA-TECH-QUAL-2026-12-06  
**Date:** 6 December 2026  
**Status:** RESEARCH / QUALIFICATION FRAMEWORK — NOT AN ADOPTION OR DEPLOYMENT RECORD  
**Authority:** WARENA Technology Constitution; specialist architecture and Stack Register remain authoritative.  
**Purpose:** Connect WARENA pursuits to bounded workloads, candidate technologies, alternatives, qualification evidence and explicit decisions.

> This document is a decision-support layer. It does not replace `STACK-REGISTER.md`, the Technology Constitution, the Desktop Architecture, the Capability & Technology Audit, or the FELOH Technology & Tooling Execution Register. It does not approve installation, procurement, migration, production use or a public service.

## 1. Executive decision

WARENA should not maintain one universal technology stack. It should maintain a small set of qualified foundations and workload-specific components, connected by explicit interfaces and evidence.

The current direction is:

1. **GNU Guix System** remains the reference foundation for the first reproducible workstation qualification. Gate A is a plan and has not been executed.
2. **Guix Home + RDE** remain configuration-layer candidates within that foundation, not a second operating system or independent source of truth.
3. **Linux-Libre and conventional Linux** remain separate freedom/compatibility profiles. Nonguix is a documented exception path, not a default.
4. **X.Org** remains the desktop compatibility baseline. **XLibre** is a separate evaluation. The desktop is X11-first.
5. **Gershwin / GNUstep / Objective-C** is the first-class native desktop packaging target, not a production default. **Guile-WM**, **WM-NG**, and **dwl-guile** remain distinct research tracks.
6. **Native system interfaces** are preferred for graphics, display, input, audio, camera and spatial computing. OpenXR is a native API candidate; WebXR is excluded by policy.
7. **Btrfs / Restic** are recovery-architecture candidates, not proof of a tested backup. Independent restore remains mandatory.
8. **Emacs, Org, Magit, Eglot, Geiser, Guile/Scheme and C** form a candidate engineering workbench; Python and other languages are bounded tools, not defaults.
9. **Nix/Nixpkgs** remain comparative package/build references. NixOS is not adopted as a parallel host foundation.
10. **No candidate is LIVE** merely because it exists upstream, appears in a configuration, evaluates, builds, or passes CI.

The first implementation qualification remains Gate A: identify the exact reference laptop, establish independent backup and recovery, pin a coherent Guix baseline, test hardware, reproduce configuration and demonstrate generation rollback. No desktop, agent or production service work should bypass this dependency.

## 2. Authority, terminology and status

### 2.1 Authority order

1. [WARENA Technology Constitution](TECHNOLOGY-CONSTITUTION-2026-11-17.md) — binding policy.
2. [Desktop Architecture](DESKTOP-ARCHITECTURE.md) and dated architecture decisions — domain-specific architecture.
3. [Capability & Technology Audit](WARENA-CAPABILITY-AND-TECHNOLOGY-AUDIT-2026-12-06.md) — pursuit-to-capability and reference-workstation requirements.
4. [Desktop and Packaging Candidate Reconciliation](WARENA-DESKTOP-AND-PACKAGING-CANDIDATE-RECONCILIATION-2026-12-06.md) — current candidate dispositions.
5. [Stack Register](STACK-REGISTER.md) — component identity, maturity and evidence fields.
6. This matrix — qualification criteria, alternatives and next proof.
7. Imported inventories and chat-generated lists — discovery leads only; never override the above.

The FELOH Corpus owns shared portfolio governance, provenance and the cross-pursuit Technology & Tooling Execution Register. WARENA owns its technical architecture and component-level qualification.

### 2.2 Status vocabulary

| Status | Meaning | What it does not mean |
|---|---|---|
| **POLICY** | Binding constraint or owner-directed architecture rule | Implementation |
| **REFERENCE** | Chosen comparison/control baseline | Universal approval |
| **CANDIDATE** | Worth qualifying for a named workload | Selected dependency |
| **RESEARCH** | Evidence gathering or design study | Working prototype |
| **PROTOTYPE** | Built and run in a controlled environment | Production |
| **QUALIFIED** | Acceptance tests passed for named hardware/workload and version set | Universal compatibility |
| **LIVE** | Named host, resolved configuration, dated observation and recovery path | Merely installed |
| **DEPLOYED** | Operational service/system with owner, monitoring and recovery | Guaranteed correctness |
| **DEFERRED** | Not in the current dependency path | Permanently rejected |
| **REJECTED** | Fails policy or has no justified workload | A ban on unrelated external use |
| **UNKNOWN** | Evidence insufficient | Failure or success |

Use the existing WARENA maturity vocabulary in the Stack Register. This table clarifies qualification decisions; it does not introduce a competing evidence-state register.

## 3. Qualification rubric

Every candidate must be evaluated against the actual workload. Score each dimension from 0 to 3:

- **0 — fails / incompatible / prohibited**
- **1 — weak / substantial unresolved risk**
- **2 — viable with conditions**
- **3 — strong fit with evidence**

| Dimension | Qualification question |
|---|---|
| Purpose fit | Does it solve a defined WARENA pursuit or capability requirement? |
| Policy fit | Is it native-first, libre-first, local-first and human-controlled? Does it comply with the JavaScript/web-architecture prohibition? |
| Upstream health | Is there an identifiable upstream, maintained source, release process and security response? |
| Interoperability | Does it use stable native interfaces and coexist with the chosen foundation? |
| Reproducibility | Can source, versions, channels, build inputs and outputs be pinned and reconstructed? |
| Resource fit | Does it fit target CPU, RAM, storage, power, network and operational capacity? |
| Security and privacy | Are permissions, attack surface, data flow, updates and failure modes understood? |
| Accessibility and usability | Can the intended operator use it reliably, including input, display and assistive paths? |
| Operability | Can it be monitored, diagnosed, upgraded, backed up and recovered? |
| Exit / replacement | Is there a practical export, migration, fallback or replacement path? |

**Decision rule:** no numerical average can override a policy failure, missing recovery path, unresolved critical security issue, or absence of a real workload. Scores are comparative notes, not scientific measurements. A candidate cannot become QUALIFIED without test evidence and review.

## 4. Pursuit-to-capability qualification matrix

The matrix below identifies the current candidate and the next proof. It deliberately avoids claiming that any item is installed or operational.

### 4.1 Reproducible GNU/Linux foundation

| Workload / capability | Preferred candidate | Alternatives / comparator | Current disposition | Required qualification |
|---|---|---|---|---|
| Declarative system and package foundation | GNU Guix / Guix System | Nix/Nixpkgs; Debian-family compatibility environment | **REFERENCE / Gate A NOT EXECUTED** | Exact target inventory; channel commits and introduction fingerprints; installer verification; package coverage; clean configuration evaluation/build; boot; hardware tests; generation rollback; independent recovery |
| User environment and services | Guix Home | Native user-service configuration; RDE facilities | **CANDIDATE within Guix** | Session lifecycle, service ownership, D-Bus/audio integration, reproducible activation and clean rollback |
| Configuration framework | RDE | Plain Guix configuration; Nix flakes as a bounded comparison | **RESEARCH / dependency candidate** | Pin upstream revision; prove compatibility with selected Guix channels; identify what RDE adds over native Guix; remove unnecessary abstraction |
| Service supervision | GNU Shepherd | Other supervisors only for a demonstrated subsystem need | **FOUNDATION DIRECTION** | System service lifecycle, dependency ordering, failure recovery; separately qualify graphical user-session lifecycle |
| Kernel freedom profile | Linux-Libre | Conventional Linux | **TWO SEPARATE PROFILES** | Exact device IDs; enumerate firmware-dependent functions; record functional degradation; test boot, graphics, radio, suspend and power |
| Hardware compatibility exception | Nonguix firmware/channel, only when required | Wired networking or hardware replacement where practical | **CONDITIONAL EXCEPTION** | Named device, exact firmware, upstream source, licence, necessity, provenance and explicit owner approval; never blend silently into libre-first profile |
| Compatibility environment | Debian or other established distribution | Guix-native package/service path | **BOUNDED INTEROPERABILITY** | Demonstrate a package or service gap; isolate environment; define data and interface boundary; avoid a second host-level configuration authority |

**Gate:** the reference workstation cannot be promoted until Gate A acceptance criteria pass. Gate A is not a general approval to install other layers.

### 4.2 Desktop, display and native applications

| Workload / capability | Preferred candidate | Alternatives / comparator | Current disposition | Required qualification |
|---|---|---|---|---|
| X11 display server | X.Org | XLibre | **REFERENCE / compatibility baseline** | Actual GPU and input stack; login/session; multi-monitor; scaling/colour; accessibility; app compatibility; suspend/resume; security updates; recovery |
| Alternative X server | XLibre | X.Org matched baseline | **EXPERIMENTAL COMPARISON** | Same hardware, driver/Mesa and workloads as X.Org; compare regressions, security response, packaging, compatibility and rollback |
| Native desktop environment | Gershwin | Window Maker as mature X11 comparator; other native environments only when workload-justified | **FIRST-CLASS PACKAGING TARGET / NOT DEFAULT** | Reproducible GNUstep dependency build; Objective-C ABI coherence; session lifecycle; application coverage; accessibility; display/input/audio/power; update and recovery |
| GNUstep application platform | GNUstep Base/GUI/Back and libobjc2 | Other native toolkits only per application requirement | **QUALIFICATION DEPENDENCY** | Pin compatible source revisions and Objective-C ABI; build components in order; test actual applications, fonts, input methods and accessibility |
| Programmable window-management toolkit | Upstream Guile-WM | Mature X11 WM; WM-NG is separate WARENA design | **EXPERIMENTAL / RESEARCH ONLY** | Current upstream maintenance and Guile compatibility; build, control model, crash recovery, input security and session tests |
| WARENA window-manager architecture | WM-NG (native C/XCB core with Guile policy research) | Existing upstream window managers and Guile-WM | **CONCEPT / RESEARCH** | First prove a unique requirement; reuse upstream where possible; define IPC, privilege boundary, configuration and failure model before implementation |
| Wayland compositor experiment | dwl-guile | Sway as comparator/recovery baseline | **SECONDARY / EXPERIMENTAL** | Pin Wayland/wlroots compatibility; build, Guix Home activation, login, portals, input, graphics, accessibility, media, power and rollback |
| Desktop shell | No separate shell selected | Noctalia / Quickshell as historical comparators | **DEFERRED / NOT DEFAULT** | Reopen only if a concrete workflow requires a shell; audit runtime policy, helper privileges, plugins, IPC, offline behavior and resource cost. Quickshell/QML must not bypass the Constitution's JavaScript/web-technology policy |
| Application packaging | Guix packages first | Flatpak per-application exception; Nix package as reference | **UPSTREAM-FIRST** | Package provenance, sandbox/portal behavior, permissions, user-data ownership, update/rollback and reproducible build |

Do not conflate a compositor, display server, desktop environment, window manager, shell, application framework or package manager. They occupy different architectural layers.

### 4.3 Programming, knowledge and engineering workbench

| Workload / capability | Preferred candidate | Alternatives / comparator | Current disposition | Required qualification |
|---|---|---|---|---|
| System orchestration and programmable configuration | GNU Guile / Scheme / GOOPS | C for low-level components; Python for bounded tooling | **PREFERRED LANGUAGE DIRECTION, NOT EXCLUSIVE** | Define module responsibility, API, dependency/runtime cost, tests, documentation, packaging and replacement path |
| Native low-level systems | C | C++ or Rust only where the component and upstream ecosystem justify them | **BOUNDED USE** | Memory-safety strategy, interface contract, static/dynamic analysis, test coverage, build provenance and maintainability |
| Native application development | Objective-C with GNUstep | C/GTK/Qt or other native toolkits only for a justified application | **GERSHWIN-RELATED QUALIFICATION** | ABI and runtime coherence; native accessibility; packaging; app lifecycle; licence and upstream boundary |
| Data and automation scripts | Python | Guile, shell or compiled tool where simpler | **TASK-SPECIFIC** | Keep out of boot-critical architecture unless justified; pin interpreter/dependencies; offline operation; input validation; security and maintenance |
| Editor and research workbench | Emacs, Org, Magit, Eglot, Geiser | Other editors as operator preference or task-specific need | **CANDIDATE WORKBENCH** | Verify package availability in pinned channels; language-server integrations; offline editing; Org/Git durability; export and backup |
| Formal methods / specialised languages | Haskell, Ada and others | C, Scheme or existing verified tools | **SPECIALIST ONLY** | Identify a workload requiring the language; compare ecosystem maturity, qualified toolchain, interoperability and maintainership |
| Knowledge representation | Existing file/Git/Org structures and bounded semantic models | Dedicated graph/ontology platform only if needed | **NO NEW RUNTIME MANDATED** | Demonstrate a retrieval/query problem not solved by existing structures; preserve portable exports and provenance |

Language policy: no language is approved merely because it appears in a broad inventory. Every non-Scheme component must have a bounded responsibility, interface contract, build provenance, dependency/runtime cost, test strategy and replacement path. JavaScript, Node.js, Deno, Bun, Electron and web-first application stacks remain prohibited by the Technology Constitution.

### 4.4 Graphics, media, real-time I/O and spatial computing

| Workload / capability | Preferred candidate | Alternatives / comparator | Current disposition | Required qualification |
|---|---|---|---|---|
| Kernel graphics and display | DRM/KMS + AMDGPU + Mesa on the reference AMD platform | Software rendering only for diagnostics or constrained fallback | **NATIVE FOUNDATION DIRECTION** | Exact GPU; driver and Mesa versions; acceleration; multi-display; suspend/resume; rendering correctness; logs and performance under named workloads |
| 2D/3D rendering | OpenGL or Vulkan, selected per application | Native scene graph / renderer appropriate to workload | **WORKLOAD-DEPENDENT** | Compare API complexity, driver support, resource use, portability, licence, tooling and measurable application need |
| Camera capture | V4L2 and native media interfaces | Device-specific native API only where necessary | **NATIVE INTERFACE CANDIDATE** | Device enumeration, formats, timestamps, buffer ownership, dropped frames, privacy indicator/control and offline capture |
| Buffer sharing | DMA-BUF where supported | Copy-based fallback with measured cost | **NATIVE INTERFACE CANDIDATE** | Format/modifier compatibility, synchronization fences, lifetime, zero-copy claims and failure recovery |
| Audio/video graph | PipeWire | ALSA/PulseAudio compatibility layers as required | **PREFERRED MULTIMEDIA CANDIDATE** | Device routing, hotplug, sample-rate changes, MIDI, latency/jitter, CPU/power, recording integrity, session save/reopen and offline behavior |
| Creative sound and livecoding | GENJE-owned creative workflow using existing native/libre tools | Alternative sequencers/synthesis systems per artist/workload | **SPECIALIST PRACTICE; WARENA ENABLES** | Reproducible project environment, timing, device routing, licensing, export, archival and performer control |
| Spatial/XR API | OpenXR | Native non-XR interaction; Monado as an implementation candidate | **RESEARCH / NO SYSTEM SELECTED** | Device/runtime support, tracking latency/accuracy, calibration, permissions, local processing, accessibility and recovery. OpenXR is not WebXR |
| Embodied/movement sensing | Native device APIs and explicit sensor interfaces | Manual/non-sensor workflows where adequate | **RESEARCH / CONSENT-BOUND** | Purpose limitation, participant consent, calibration, error bounds, bias/coverage, data minimisation, deletion and no biometric authority |
| Reflective computing / IKAI | Local-first modular native components | Paper/manual mirror workflow as a valid baseline | **RESEARCH / NOT A PRODUCT** | Demonstrate one narrow use case; explicit sensing activation; no beauty scoring, ranking, diagnosis, identity inference or covert recording |

For real-time systems, report measured latency, jitter, clock domain, buffer size, device, kernel, driver, workload and test duration. “Real-time” is not a label inferred from using PipeWire, DMA-BUF or a native API.

### 4.5 Storage, backup and reproducibility

| Workload / capability | Preferred candidate | Alternatives / comparator | Current disposition | Required qualification |
|---|---|---|---|---|
| Local filesystem | Btrfs | ext4 as a simpler mature comparator | **RESEARCH DIRECTION** | Exact use case; compression/snapshot trade-offs; scrub/check; failure behavior; capacity and performance; recovery test |
| Backup | Restic | BorgBackup, Kopia or another maintained tool after workload comparison | **CANDIDATE** | Encrypted independent repository; retention; integrity check; representative restore; recovery time; key ownership; offline restore |
| System rollback | Guix generations | Filesystem snapshots as complementary mechanism | **FOUNDATION CAPABILITY / NOT DATA BACKUP** | Deliberate reversible change; return to prior generation; boot test; record what rollback does not cover |
| Local structured data | SQLite | PostgreSQL only for concurrent/server workloads that require it | **DEFAULT-TO-SIMPLICITY PRINCIPLE** | Concurrency, durability, backup, migrations, corruption handling and export; justify server DB only by workload |
| Versioned configuration and provenance | Git | Signed archives and content-addressed artefacts where useful | **FOUNDATIONAL PRACTICE** | Reproducible clone, signed/verified source where appropriate, complete history, secrets separation, restore and portable export |
| Reproducible builds | Guix package/build graph | Nix as bounded comparator; upstream build systems | **PREFERRED FOUNDATION** | Pin sources/channels; record hashes and build inputs; independent rebuild; binary substitute provenance; deterministic output where achievable |

**Snapshot ≠ backup. Generation rollback ≠ user-data restore. Backup completion ≠ successful recovery.** Independent storage and a verified restore are mandatory before destructive host changes.

### 4.6 Networking, security and operations

| Workload / capability | Preferred candidate | Alternatives / comparator | Current disposition | Required qualification |
|---|---|---|---|---|
| Network configuration | Native Guix networking / NetworkManager where appropriate | systemd-networkd or other service only for a demonstrated integration need | **CANDIDATE BY HOST PROFILE** | Link lifecycle, Wi-Fi, DNS, roaming, offline behavior, service ownership and recovery |
| Network diagnostics and routing | iproute2 and standard Linux interfaces | Specialised tools only where required | **FOUNDATIONAL TOOLING CANDIDATE** | Reproducible diagnostic procedure; redaction; before/after evidence |
| Firewall | nftables | Host/network appliance firewall | **CANDIDATE** | Threat model, default-deny rules, IPv4/IPv6, persistence, test traffic, logging privacy and rollback |
| Remote administration | OpenSSH | Local console and physical access | **CONDITIONAL OPERATIONAL CAPABILITY** | Key lifecycle, least privilege, host verification, offline access, audit and recovery; no shared passwords |
| Private connectivity | WireGuard | IPsec or other interoperable VPN where requirements demand | **CANDIDATE / NOT DEPLOYED** | Peer identity, key rotation, routing, NAT, threat model, recovery, bandwidth and offline/local access |
| Distributed/community networking | Existing interoperable protocols before new overlays | GNUnet, Yggdrasil or other protocols only for a defined topology/use case | **RESEARCH BY REQUIREMENT** | Exact network objective, peers, trust model, legal/regulatory boundary, routing, operations, performance and exit path |
| Isolation for builds/agents | OS-native sandboxing and least-privilege service boundaries | VM isolation where stronger separation is needed | **PROPOSED CONTROL PLANE** | Adversarial tests; filesystem/network/device restrictions; credential isolation; audit integrity; human approval for consequential actions |
| Monitoring and logging | Native logs and a minimal local observability path | Prometheus/Grafana only where multi-host scale justifies overhead | **DEFERRED UNTIL OPERATIONAL NEED** | Data collected, retention, resource cost, offline operation, alert quality, privacy and incident runbook |
| Remote services/cloud | Not required for core operation | Explicit opt-in remote service for a bounded purpose | **OFF BY DEFAULT** | Data destination, payload, retention, legal basis, credentials, failure behavior and local fallback |

Do not import a generic network-services list as an adopted stack. Network choices must follow the actual WARENA topology, Kenyan regulatory constraints and named service requirements.

## 5. Cross-pursuit allocation

| Pursuit | WARENA technical responsibility | Specialist / owner boundary | Minimum proof before promotion |
|---|---|---|---|
| Sovereign GNU/Linux workstation | Guix foundation, hardware, drivers, native desktop, recovery | WARENA | Gate A, then separate desktop gates |
| Cooperative/community infrastructure | Local services, networking, federation, backup, monitoring, security | WARENA engineering; institutional governance remains separately governed | Threat model, regulatory review, pilot topology, restore and operational owner |
| Edge computing / terrain-aware systems | Resource-constrained compute, power/network-aware placement, local data and sync | WARENA | Named board/SKU, thermal/power/network tests, offline behavior, update/recovery |
| Creative technology | Native audio/video, real-time I/O, reproducible environments | GENJE owns creative authorship and practice | Reproducible workflow, measured timing, device and recording tests |
| Reflective/embodied spatial computing | Native sensing, geometry, rendering, privacy and local compute | IKAI research; NAKEBUSEN and GENJE retain their distinct domains | Narrow consented experiment, calibration/error bounds, data lifecycle and explicit human control |
| Research and documentation | Reproducible tools, source provenance, portable data, local-first workflows | FELOH Corpus owns shared governance and evidence | Source traceability, export, reproducible environment and correction history |
| Commercial engagement | Technical scoping, feasibility and engineering delivery | **ONLY NAKEBUSEN TRANSACTS** | Scope, capability evidence, price approval, service catalogue and customer acceptance |

## 6. Rejected shortcuts and anti-patterns

| Shortcut | Why it fails | Required correction |
|---|---|---|
| One “perfect stack” for every pursuit | Different workloads have different latency, safety, UI, resource and governance constraints | Qualify per workload and define interfaces |
| Replacing Guix with NixOS because Nix is familiar | Confuses package/build tooling with distribution choice and creates competing host authority | Keep Nix bounded unless a documented requirement reopens the decision |
| Treating an upstream release as a WARENA deployment | Source existence says nothing about package, build, host or recovery | Follow the full evidence ladder |
| Selecting a desktop by screenshots or visual polish | Omits app coverage, input, accessibility, session, security and recovery | Test the full session lifecycle on matched hardware |
| Treating XLibre as a drop-in X.Org replacement | Compatibility, driver, security and distribution behavior are unproven | Run parallel matched tests |
| Conflating Gershwin, GNUstep, Guile-WM and WM-NG | They are different architectural components and ownership boundaries | Keep separate records and dependency graphs |
| Adding a web stack to simplify native applications | Violates current WARENA/IKAI policy and adds runtime/dependency surface | Use native APIs and static publication only where appropriate |
| Installing every monitoring or orchestration tool | Creates maintenance and resource cost without a demonstrated operator need | Start with logs and minimal local tools; add only at scale |
| Calling snapshots “backups” or generations “disaster recovery” | Recovery domains differ | Verify independent restore and boot recovery separately |
| Promising “ransomware-proof”, “8-second rollback” or fixed savings | Absolute or quantitative claims require measured conditions and bounded threat models | Publish only test-specific, dated, reproducible evidence |
| Importing commercial prices and service claims from AI-generated reports | They are not approved prices, delivery records or customer evidence | NAKEBUSEN owner approval and claim verification first |

## 7. Qualification record template

Use this template in the owning specialist record or Stack Register row. Do not duplicate a component's full profile in multiple repositories.

| Field | Required record |
|---|---|
| Qualification ID | Stable ID assigned in the owning register |
| Pursuit / workload | Exact user or system outcome |
| Component and category | Exact upstream project and architectural layer |
| Upstream provenance | Canonical URL, licence, release/tag/commit and check date |
| Alternative(s) | At least one credible existing alternative or explicit reason none applies |
| Policy review | Native/libre/local/human-control and JavaScript/web-policy result |
| Package/build evidence | Exact package source, channels, inputs, evaluation and build results |
| Target | Exact hardware/OS/profile; never infer from model family |
| Test plan | Functional, performance, security, privacy, accessibility, offline and recovery tests as applicable |
| Results | Commands, logs, metrics, dates, failures and reviewer |
| Operational cost | CPU/RAM/storage/power/network/maintenance burden |
| Failure and recovery | Failure modes, rollback, backup and replacement path |
| Decision | Adopt for workload / conditional / research / defer / reject |
| Review trigger | Upstream change, security advisory, hardware change, failed test or new requirement |

## 8. Priority sequence and exit gates

| Priority | Work package | Depends on | Exit condition |
|---|---|---|---|
| P0 | Read-only exact reference-host inventory | Operator access | Exact SKU, PCI/USB IDs, firmware, RAM, storage and current OS recorded privately; public report redacted |
| P1 | Independent backup and recovery readiness | P0 | Independent backup verified; representative restore successful; bootable recovery path tested |
| P2 | Guix foundation qualification (Gate A) | P0–P1 | All Gate A criteria evidenced, including hardware acceptance, pinned inputs, reproducibility and generation rollback |
| P3 | Core graphics, services and networking | P2 | Kernel/firmware profile, AMDGPU/Mesa, X.Org, input, Shepherd, network and PipeWire acceptance results |
| P4 | GNUstep/Gershwin packaging (Gate B) | P2–P3 | Coherent Objective-C ABI; reproducible component builds; session lifecycle and application tests |
| P5 | XLibre matched evaluation | P3 | Same-hardware X.Org comparison, security/compatibility review and rollback |
| P6 | Window-management experiments | P3–P4 | Separate evidence for Guile-WM, WM-NG and dwl-guile; no conflation or default promotion |
| P7 | Agent isolation and control plane | P2 | Least-privilege and adversarial tests; no unrestricted shell/device/network/credential access; human approval and audit |
| P8 | Storage, media and specialist workload qualification | P2–P3 | Independent restore; measured media performance; workload-specific acceptance |
| P9 | Edge/community infrastructure pilot | Relevant hardware and regulatory review | Named topology, resource/power tests, security, offline operation, operator and recovery plan |

A failed gate pauses dependent work. Documentation completion, elapsed time, upstream releases or a green CI workflow do not pass an engineering gate.

## 9. Open questions and explicit unknowns

1. Exact HP EliteBook 835 G8 product number, RAM population, NVMe model, wireless module, firmware and current host state.
2. Actual Guix channel set and RDE commit that form one coherent, reproducible configuration.
3. Essential package/service gaps in the selected Guix channels.
4. Exact Linux-Libre hardware limitations and any device-specific Nonguix exception.
5. GNUstep/libobjc2 ABI and Guix packaging compatibility on the selected revision set.
6. Gershwin application coverage and session integration for the intended workloads.
7. X.Org driver and Mesa baseline on the exact reference host; XLibre compatibility/security delta.
8. PipeWire device routing, creative latency and recording-integrity results.
9. Btrfs versus ext4 decision based on exact storage and recovery workload.
10. Restic (or alternative) independent restore time, retention, key custody and offline recovery.
11. Edge hardware exact SKUs, firmware, power, thermal behavior and network topology.
12. Community-network legal classification and service-provider obligations before any real-world service.
13. Agent sandbox design, threat model, privilege broker and adversarial test coverage.
14. OpenXR runtime/device support and consent-safe sensing feasibility for IKAI.

Unknowns remain UNKNOWN until evidence is captured. No estimates, AI-generated inventory or product-family specification should be silently upgraded into a host fact.

## 10. Source and related records

Internal authorities:
- [Technology Constitution](TECHNOLOGY-CONSTITUTION-2026-11-17.md)
- [Stack Register](STACK-REGISTER.md)
- [Desktop Architecture](DESKTOP-ARCHITECTURE.md)
- [Capability & Technology Audit](WARENA-CAPABILITY-AND-TECHNOLOGY-AUDIT-2026-12-06.md)
- [Desktop and Packaging Candidate Reconciliation](WARENA-DESKTOP-AND-PACKAGING-CANDIDATE-RECONCILIATION-2026-12-06.md)
- [Gate A — Guix Foundation Qualification Plan](WARENA-COMPUTE-GATE-A-GUIX-FOUNDATION-QUALIFICATION-PLAN-2026-12-02.md)
- [Malleable Computer Research & Implementation Plan](WARENA-COMPUTE-MALLEABLE-COMPUTER-TECHNICAL-RESEARCH-AND-IMPLEMENTATION-PLAN-2026-11-30.md)
- [Research Update and Architecture Reconciliation](WARENA-COMPUTE-RESEARCH-UPDATE-2026-11-30.md)
- [Validation Discipline](VALIDATION.md)
- [Evidence Status](EVIDENCE-STATUS.md)
- [FELOH Technology & Tooling Execution Register](https://github.com/donfelohke/feloh-corpus/blob/main/docs/FELOH-TECHNOLOGY-AND-TOOLING-EXECUTION-REGISTER-2026-12-06.md)

External upstream and standards references are maintained in the relevant specialist dossiers and source records. Re-check release, package, licence and security state at implementation time; this matrix is not a live package index.

---

**Decision boundary:** WARENA qualifies technology for a defined pursuit. It does not collect tools for their own sake.  
**DO NOT RECREATE WHEELS.** Reuse first; justify every new dependency.  
**Freedom Is a System.**
