# WARENA Upstream Developments Review — 24 December 2026

**Repository:** `donfelohke/WARENA`  
**Review type:** READ-ONLY SOURCE RESEARCH + DOCUMENTATION UPDATE  
**Status:** RESEARCH / NO ADOPTION, BUILD, INSTALLATION OR DEPLOYMENT  
**Scope:** GNU Guix, GNU Guile, GNU Hurd/GNU Mach, GNUnet and adjacent WARENA integration priorities.

## 1. Executive assessment

The WARENA architecture remains directionally sound: GNU Guix is the reference package/system-definition environment; GNU/Linux remains the practical host baseline; GNU Hurd is an experimental research target; Guile/Scheme remains an important integration language; and decentralised networking must be qualified component by component.

The upstream review identifies four material documentation changes:

1. GNU Guix 1.6.0 release preparation is evidenced, including a toolchain/transition freeze and an updated minimal manifest. This review did **not** verify an official final 1.6.0 release announcement. Do not label 1.6.0 released on this evidence.
2. The Guix Data Service indexed a newer `master` revision on 22 December 2026: `62e264b3d8000cbc541ba3b505d82cc809c916aa`. This is a newer comparison point than the WGRP-001 candidate observed on 13 December, not an accepted WARENA pin. The Data Service page reports “No information yet” for that indexed revision; canonical source retrieval, authentication and channel verification remain outstanding.
3. GNU Guile 3.0.12 is now identified by the GNU Guile download page as the latest stable 3.0.x release. WARENA's older 3.0.11 stack-register entry must remain historically traceable but be marked superseded for current upstream version tracking. Guix package availability at the selected Guix revision is still unverified.
4. GNU Hurd and GNUnet both have useful developments, but their maturity boundaries remain material. Hurd work includes experimental AArch64, 9P and Rust translator activity; GNUnet's November 2026 status page identifies GNS as its most mature component while most other applications and network foundations remain in development.

No source in this review demonstrates that WARENA has installed, built, run, qualified or deployed any of these systems.

## 2. GNU Guix — release and baseline reconciliation

### 2.1 Release status

The Guix 1.6.0 release process was publicly announced in October 2026. The toolchain and transition freeze was subsequently reported in effect on 9 November. A 15 November commit updated the minimal manifest for the 1.6.0 release.

Evidence:
- Release freeze announcement: https://www.mail-archive.com/guix-devel%40gnu.org/msg76332.html
- Freeze in effect: https://www.mail-archive.com/guix-devel%40gnu.org/msg76518.html
- Minimal manifest update: https://mid.mail-archive.com/guix-commits%40gnu.org/msg405959.html

**Disposition:** record 1.6.0 as “release preparation evidenced; final release not verified in this review.” Continue to distinguish release tags, moving branch heads, package definitions and tested system configurations.

### 2.2 Candidate source revision

The Guix Data Service page showed the following indexed `master` entry on 22 December 2026:

- Repository: https://git.guix.gnu.org/guix.git
- Indexed revision: `62e264b3d8000cbc541ba3b505d82cc809c916aa`
- Data Service: https://data.guix.gnu.org/

This is a **comparison candidate only**. It does not replace WGRP-001's candidate commit automatically. Before accepting any pin:

1. fetch the canonical upstream repository;
2. resolve the intended branch/tag and exact commit;
3. verify channel introduction and commit authentication;
4. record the source URL, commit metadata, timestamp and clean working-tree state;
5. capture `guix describe` and the resolved channel file;
6. repeat the inventory against that exact revision.

The Data Service's indexed revision is not proof that the repository has been fetched, authenticated or built locally.

### 2.3 Inventory and qualification consequences

Keep these separate for every target and package:

- package definition exists;
- package builds successfully;
- resulting program runs and passes tests;
- substitute is available from a named server.

A substitute report is not a package build-success or runtime-compatibility percentage. Retain WGRP-001's separate inventory outputs and provenance requirements.

## 3. GNU Guile — update the upstream version record

The GNU Guile download page identifies **3.0.12** as the latest stable 3.0.x release:
https://www.gnu.org/software/guile/download/

Guile 3.0.11's release notes include RISC-V JIT support and other runtime/library improvements:
https://www.mail-archive.com/guile-devel%40gnu.org/msg18066.html

**Disposition:**
- Update the current upstream version observation to 3.0.12.
- Preserve 3.0.11 as a historical version and as the release whose notes explicitly document RISC-V JIT support.
- Verify the Guile version and build options actually present in the chosen Guix commit before making a Guix package claim.
- Add separate tests for Guile runtime, JIT availability, foreign-function interfaces, module loading, garbage collection and performance on each target.
- Do not assume identical behaviour on GNU/Linux, GNU/Hurd, RISC-V and AArch64.

## 4. GNU Hurd and GNU Mach — developments and limits

The Hurd Q2 2026 development roundup reports:

- a work-in-progress 9P filesystem translator, with basic directory browsing, path resolution and file reading; write support was subsequently added;
- a possible virtio-9p use case, dependent on Hurd virtio support;
- AArch64 GNU Mach work with 12/12 tests passing under QEMU on x86_64, i686 and AArch64; no bare-metal validation was reported;
- a work-in-progress Rust implementation of a trivfs translator;
- work on dynamic disk/partition translator composition and storage bootstrap;
- Hurd test-suite work from GNU/Linux on AArch64 and QEMU CI integration;
- continuing Rump-related work, with NVMe described in the roundup as not yet completed upstream.

Source: https://hurd.ion.nu/news/2026-q2.html

A Debian Hurd packaging update accepted on 30 October 2026 included an NVMe-related patch and a Rump disk dependency change:
https://www.mail-archive.com/debian-hurd%40lists.debian.org/msg31677.html

**Reconciliation:** the Debian packaging patch is evidence of downstream packaging activity, not proof of complete upstream NVMe support or successful WARENA hardware operation. Preserve this distinction in future Hurd status reports.

### 4.1 Proposed Hurd workstreams

These are proposed research tracks, not approved implementation or adoption decisions.

| ID | Proposed workstream | Required proof |
|---|---|---|
| WGRP-13 | AArch64 GNU Mach and Hurd | Reproducible QEMU test matrix, boot images, upstream status and eventual separate bare-metal evidence |
| WGRP-14 | 9P and virtio-9p interoperability | Translator completeness, protocol tests, host/guest sharing and virtio prerequisites |
| WGRP-15 | Rust Hurd translators | Rust toolchain, ABI/runtime boundary, translator lifecycle, memory safety and integration tests |
| WGRP-16 | Rump, storage and NVMe | Separate upstream/downstream patch status, driver path, read/write tests and hardware qualification |
| WGRP-17 | Dynamic storage and partition translators | Bootstrap dependencies, device discovery, partition enumeration, filesystem mounting and recovery |
| WGRP-18 | Cross-architecture Hurd CI | Reproducible test execution from GNU/Linux hosts, QEMU versions, logs and upstream CI status |

Keep `i586-gnu` and `x86_64-gnu` results separate. Do not infer SMP readiness, broad hardware support, desktop availability or general package compatibility from an architecture port or successful virtual-machine boot.

## 5. GNUnet — qualify components, not the project name

The GNUnet documentation reviewed for version 0.29 (November 2026) explicitly describes GNUnet as an early-stage alpha research project.

Its status page identifies:
- **GNU Name System (GNS):** the most mature component, specified in RFC 9498, with a stable API; remote lookups depend on network conditions.
- **re:claimID, Messenger, file-sharing and VPN:** in development.
- **Conversation:** experimental.
- **Transport/communicators and CORE:** in development.
- **CADET:** known implementation limitations affect performance.
- **DHT:** specification work ongoing.
- **RPS:** experimental.

The same status page warns that the network is small, major-version peers may be incompatible, and the system cannot yet provide strong anonymity. Its VPN does not provide anonymity and is documented as GNU/Linux-only.

Sources:
- https://docs.gnunet.org/latest/status.html
- https://datatracker.ietf.org/doc/rfc9498/

**WARENA disposition:**
1. Keep GNUnet as a research candidate, not a default network substrate.
2. Evaluate GNS independently for naming and resolution use cases.
3. Treat identity, messaging, file sharing, VPN and anonymity as separate security reviews.
4. Do not market GNUnet as a mature anonymity network or assume cross-version interoperability.
5. Compare each workload with conventional DNS, WireGuard, SSH, mDNS, NATS/MQTT and other fit-for-purpose alternatives.
6. Record protocol/API stability, threat model, operational complexity, performance and exit path before adoption.

## 6. Repository reconciliation actions

| Existing record | Required action |
|---|---|
| WGRP-001 candidate Guix pin | Retain as unaccepted; add the 22 December Data Service revision as a comparison lead |
| WGRP-001 release context | Add 1.6.0 release-process evidence; do not assert final release |
| Stack Register — GNU Guile | Record 3.0.12 as latest upstream release observed on 24 December; keep Guix package state UNKNOWN pending pinned-source inspection |
| Hurd research | Add AArch64, 9P, Rust translator, dynamic storage and CI research tracks with maturity caveats |
| Hurd NVMe status | Reconcile upstream work-in-progress with Debian downstream patch; do not equate either with qualified hardware support |
| Networking research | Add component-level GNUnet status and GNS as a separately assessable candidate |
| Gate A | No change: NOT EXECUTED; no host installation or qualification is implied |

## 7. Next evidence-gated sequence

1. Resolve and authenticate the canonical Guix source pin.
2. Run the WGRP-02 semantic package/service/system inventory against that pin.
3. Verify Guile 3.0.12 availability and build/runtime details in the selected Guix revision.
4. Refresh the Hurd upstream source review, including current AArch64, SMP, 9P, Rust, Rump and storage status.
5. Create bounded QEMU experiments only after separate approval and preserve their results as experiments, not hardware qualification.
6. Produce a GNUnet component threat-model and interoperability comparison before any deployment proposal.
7. Keep Gate A blocked until exact-host inventory, independent backup/restore, installation provenance, hardware tests, reproducibility and rollback evidence exist.

## 8. Review limitations

This is a source-led review of the references listed above, not an exhaustive upstream audit. Hurd's detailed roundup is Q2 2026 and therefore a dated development snapshot, not a complete December activity log. The Guix Data Service revision is an index observation, not an authenticated WARENA checkout. Guile's upstream release does not prove that the selected Guix revision packages it. GNUnet's status page is explicitly versioned to 0.29.

Revalidate upstream pages and exact source commits before implementation decisions.

---

**Governing rule:** upstream progress changes the research queue; it does not silently change WARENA policy, selected dependencies, hardware qualification or deployment status.
