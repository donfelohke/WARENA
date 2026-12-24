# WGRP-001 — GNU Guix Baseline, Package Inventory and Platform Qualification

**Document ID:** WGRP-001-BASELINE-INVENTORY-2026-12-24  
**Programme:** WARENA × GNU Guix Research and Engineering Programme  
**Revision date:** 2026-12-24  
**Status:** RESEARCH / SPECIFICATION — execution pending  
**Priority:** WGRP-01 and WGRP-02 are P0

## 1. Purpose and governing rule

Establish a pinned, auditable GNU Guix source baseline and a complete, revision-specific inventory of package definitions, service types, system facilities and platform support before WARENA proposes custom packaging or system integration.

> **Reuse upstream. Package what is missing. Test what is experimental. Keep the system reproducible.**

Guix is the primary package and system-definition environment. Nix remains an interoperability and comparative research track, not a parallel default. Prefer upstream packages, services and configuration interfaces; maintain explicit trust boundaries for third-party channels and nonfree components.

This document specifies research and qualification work. It does not claim that Guix has been installed, a package has been built, a service deployed, or a Hurd system booted by WARENA.

## 2. Release and platform findings

GNU Guix 1.5.0 was released in January 2026. The release introduced, among other changes, 64-bit RISC-V support and experimental 64-bit GNU/Hurd support. The GNU Guix 2026 article on 64-bit Hurd describes the x86_64 port and its substantial upstream integration work.

The important distinction is between a target being represented in Guix and that target being suitable for general use:

| Target | Current research classification | WARENA treatment |
|---|---|---|
| `x86_64-linux` | Established GNU/Linux target | Production engineering baseline |
| `aarch64-linux` | Established GNU/Linux target | Architecture qualification as needed |
| `riscv64-linux` | Added in Guix 1.5.0 | Separate hardware/build qualification |
| `i586-gnu` | Experimental GNU/Hurd target | Hurd research comparator |
| `x86_64-gnu` | Experimental 64-bit GNU/Hurd target in Guix 1.5.0 | Preferred Hurd laboratory target, not production |
| `mips64el-linux` | Listed as unsupported in the Guix manual snapshot consulted | Do not treat as supported |

The manual's platform list and the release/news record do not always describe the same revision. Every platform statement in the eventual inventory must therefore be tied to the exact Guix commit being inventoried. Do not combine a stable-release statement with a different development-manual snapshot without recording the revision.

**Hurd decision:** retain GNU/Linux + Guix as the production baseline. Investigate Hurd through an isolated GNU/Linux-hosted QEMU/ChildHurd workflow. Do not infer SMP readiness, broad hardware support, desktop availability or package compatibility from the existence of an x86_64 target or a successful VM boot.

## 3. Baseline provenance and pin status

The initial inventory starter records this candidate:

| Field | Value |
|---|---|
| Canonical repository | `https://codeberg.org/guix/guix.git` |
| Branch | `master` |
| Candidate commit | `373ec2cf8ce97d5f89191c3d9211ee3a5c2067dc` |
| Channel introduction | `9edb3f66fd807b096b48283debdcddccfea34bad` |
| OpenPGP fingerprint | `BBB0 2DDF 2CEA F6A8 0D1D E643 A2A0 6DF2 A33A 54FA` |
| Observation | Third-party mirror page reported this commit synced 2026-12-13 20:34:59 UTC |

**Pin status: CANDIDATE — NOT ACCEPTED.** The SHA was observed through a third-party mirror, not independently resolved from Codeberg during this work. It is not asserted to be the latest upstream HEAD, nor automatically the best programme baseline. The official Codeberg fetch, exact commit, channel authentication and source working-tree state must be verified before the pin is accepted.

The channel introduction is the trust root for authenticating the channel's commit history. Do not disable authentication, bypass signature checks, or silently replace the introduction values. Record the provenance of the introduction independently from the provenance of the candidate commit.

For a durable programme baseline, record both:
1. an immutable source revision (commit SHA and channel description); and
2. a release context (for example, Guix 1.5.0 plus any selected post-release fixes).

A release tag and a moving branch are not substitutes for a commit pin.

## 4. Inventory model: do not confuse files with definitions

A source-file listing is a useful deterministic first layer, but it is not a complete package or service inventory.

The inventory must maintain separate records for:

- **Package definition:** an exported package object, with canonical binding, module, source file and source location.
- **Package module:** a Scheme source module under `gnu/packages/`.
- **Service type:** an exported service-type object, its extensions, default values and configuration record.
- **Service module:** a Scheme source module under `gnu/services/`.
- **Operating-system facility:** operating-system record fields, boot/installer/image facilities and system-specific declarations.
- **Build system:** build-system implementations and their dependencies.
- **Tooling:** CLI commands, daemon, importers, builders, deployment, image and introspection tools.
- **Target support:** architecture/system declarations and target-specific conditions.
- **Third-party component:** anything outside the official Guix source repository, including independent channels.
- **Experimental/unsupported:** a capability whose support level is explicitly limited or unknown.

The same module can export multiple packages or service types. Conversely, an exported name can be an alias, deprecated binding or re-export. Preserve those relationships instead of counting every exported symbol as an independent implementation.

## 5. Platform and package evidence: four different questions

For every package and target, keep these questions separate:

1. **Definition exists:** is there a package definition in the pinned source?
2. **Build succeeds:** does Guix successfully build it for the selected target in a recorded environment?
3. **Runtime works:** does the resulting program execute and pass relevant tests on that target?
4. **Substitute exists:** is a binary substitute available from the queried substitute server?

These are not interchangeable. A package definition is not a successful build; a successful build is not runtime validation; a missing substitute does not prove a package cannot be built.

### Important correction: `guix weather`

`guix weather --system=...` reports substitute availability for a system and configured substitute servers. It is useful for measuring binary-cache coverage and CI/build-farm activity. It does **not**, by itself, measure the percentage of package definitions that can be built or run on that target.

The GNU Hurd running guide reports historical figures of approximately 1.7% for `i586-gnu` and 0.9% for `x86_64-gnu`, and recommends `guix weather` for current metrics. The manual defines `guix weather` as a substitute-availability report. Therefore, those percentages must not be relabelled as a current build-success rate or runtime-compatibility rate without a separate, explicit measurement methodology.

For Hurd, the programme must produce separate datasets:
- package-definition and target-conditional inventory;
- substitute-availability snapshot (with server, date, commit and command);
- bounded build-test matrix;
- runtime/test matrix;
- service and system-image qualification results.

## 6. Required inventory outputs

At the selected pinned revision, WGRP-02 must produce:

| Output | Required content |
|---|---|
| `packages.tsv` | Package name, version, outputs, module, source file/location, canonical/alias/deprecated status |
| `package-modules.txt` | Deterministically sorted package module paths |
| `services.tsv` | Service type, configuration record, module, extensions, defaults and source location |
| `service-modules.txt` | Deterministically sorted service module paths |
| `system-modules.txt` | System, boot, installer, image and OS modules |
| `guix-core-modules.txt` | Core Guix modules |
| `targets.tsv` | Target name, upstream classification, evidence source and qualification state |
| `package-target-matrix.tsv` | Package × target results with definition/build/runtime/substitute statuses kept separate |
| `module-sha256.txt` | SHA-256 manifest for inventoried Scheme sources |
| `channels-resolved.scm` | Exact resolved channel description |
| `provenance/` | Commit, branch, signatures/authentication outcome, command log, timestamp and tool versions |

The first package list produced by `guix package --list-available` is specific to the system selected by that Guix invocation. It is a host/selected-system view, not a universal multi-architecture catalogue. Label it accordingly.

## 7. Reproducible collection procedure

The starter workflow should:

1. Fetch the canonical Codeberg repository and check out the exact candidate SHA.
2. Verify `git rev-parse HEAD` equals the requested SHA.
3. Record commit metadata, source URL, branch, clean/dirty status and Guix channel authentication result.
4. Capture `guix describe` and `guix describe -f channels` for the effective environment.
5. Enumerate package, service, system and core source modules deterministically.
6. Extract package and service exports from the pinned Scheme modules; retain module and source locations.
7. Query the Guix-supported system list and classify targets against the pinned revision.
8. Generate the host/selected-system package listing, clearly labelled.
9. Build a small, explicitly selected package-target test matrix; capture complete logs and exit status.
10. Run substitute queries separately and label them as cache coverage.
11. Hash the source inventory and repeat collection to verify deterministic output.

Do not run builds for every package × target as the first step. First discover definitions and target conditions, then choose a representative, dependency-aware test set. A full matrix may be expensive and should be staged.

## 8. WARENA workstream sequence

| Workstream | Priority | Scope | Exit condition |
|---|---:|---|---|
| WGRP-01 — Guix baseline and reproducibility | P0 | Canonical source, commit pin, channel authentication, time-machine record | Accepted, authenticated, repeatable baseline |
| WGRP-02 — Package and module inventory | P0 | Package/service/system/core modules and semantic exports | Revision-specific inventory with provenance |
| WGRP-03 — Upstream package/service audit | P1 | Map WARENA requirements to upstream definitions | Reuse decision before custom packaging |
| WGRP-04 — Desktop and graphical systems | P1 | Display server, compositor, toolkit, session and services | Dependency and target feasibility matrix |
| WGRP-05 — Guile and Scheme-native computing | P1 | Guile, Shepherd, module APIs, Home/System | Reusable Scheme-native design |
| WGRP-06 — Plan 9 and 9P interoperability | P1 | Existing implementations, clients, servers and integration | Reuse and interoperability report |
| WGRP-07 — GNU Hurd research | P1 | i586-gnu, x86_64-gnu, services, package/runtime limits | Evidence-based Hurd feasibility record |
| WGRP-08 — 64-bit Hurd laboratory | P2 / experimental | QEMU, ChildHurd, boot, networking, persistence | Repeatable isolated experiment |
| WGRP-09 — Security and decentralised networking | P0/P2 | P0: source authenticity, channel authorization, key lifecycle and supply-chain provenance; P2: network services and decentralised trust boundaries | Authenticated Guix baseline and reviewed security architecture |
| WGRP-10 — Nix interoperability | P2 | Nix/Nixpkgs/NixOS comparison and artefact boundaries | Explicit interoperability decision |
| WGRP-11 — WARENA Guix channel | P2 | Only missing, justified packages/services | Separate channel with tests and provenance |
| WGRP-12 — WARENA integration and deployment | P2 | Workload-specific configuration and operational gates | Approved, reproducible deployment record |

## 9. Hurd laboratory guardrails

- Keep GNU/Linux + Guix as the host and recovery environment.
- Start with the official Guix/Hurd QEMU image or a ChildHurd service from the exact pinned Guix revision.
- Validate the service record fields and defaults against the pinned source; do not treat illustrative snippets as tested configuration.
- Record boot logs, QEMU version/arguments, resources, image checksum, network configuration and persistence behaviour.
- Keep `i586-gnu` and `x86_64-gnu` results separate.
- Track GNU Mach SMP, device drivers, networking, X.Org, desktop toolkits and installer behaviour as separate gates.
- Do not promote a package to supported because it appears in a module or because a substitute exists.
- Do not promote Hurd from research to production without package, hardware, security, recovery and maintenance evidence.

## 10. Acceptance checklist

### WGRP-01
- [ ] Exact Codeberg commit fetch succeeds.
- [ ] Commit SHA matches the candidate pin.
- [ ] Guix channel authentication succeeds without trust bypass.
- [ ] Channel introduction is independently sourced and recorded.
- [ ] Effective channel description is archived.
- [ ] Source working tree is clean.
- [ ] Repeated baseline capture produces identical provenance.

### WGRP-02
- [ ] Package, service, system and core module files are enumerated.
- [ ] Exported package and service objects are extracted and de-duplicated.
- [ ] Aliases, deprecated names and re-exports are identified where possible.
- [ ] Target conditions and platform classifications are revision-specific.
- [ ] Host package listing is not represented as cross-platform coverage.
- [ ] Substitute coverage is kept separate from build and runtime results.
- [ ] Representative build and runtime tests have logs and reproducible inputs.
- [ ] WARENA workload mapping identifies upstream reuse before custom work.

## 11. Current execution status

| Item | Status |
|---|---|
| Programme charter and workstream structure | ACCEPTED by user |
| Initial baseline candidate and channel file | PREPARED |
| Starter inventory script and source-module enumeration | PREPARED |
| Direct Codeberg pin/authentication verification | NOT RUN |
| Guix command execution in this environment | NOT AVAILABLE |
| Semantic package/service export extraction | NOT IMPLEMENTED |
| Cross-target package/build/runtime matrix | NOT RUN |
| Hurd image/ChildHurd experiment | NOT RUN |
| WARENA production deployment | NOT AUTHORIZED / NOT CLAIMED |

The starter script is a collection scaffold, not an executed inventory. The candidate SHA remains provisional until upstream verification. No package totals, module counts, build rates or target coverage figures are asserted by this document.

## 12. Sources

### Primary project documentation
- GNU Guix repository: https://codeberg.org/guix/guix
- GNU Guix reference manual: https://guix.gnu.org/manual/en/
- Guix channel authentication: https://guix.gnu.org/manual/en/html_node/Channel-Authentication.html
- Guix package listing: https://guix.gnu.org/manual/en/html_node/Invoking-guix-package.html
- Guix weather semantics: https://guix.gnu.org/manual/en/html_node/Invoking-guix-weather.html
- Guix system/build target options: https://guix.gnu.org/manual/en/html_node/Additional-Build-Options.html
- GNU Guix 1.5.0 release: https://guix.gnu.org/blog/2026/gnu-guix-1.5.0-released/
- The 64-bit Hurd in Guix: https://guix.gnu.org/en/blog/2026/the-64-bit-hurd/
- GNU Hurd Guix running guide: https://hurd.ion.nu/hurd/running/Guix.html

### Supporting research
- GNU Guix 1.5.0 release coverage: https://lwn.net/Articles/1055675/
- Guix 1.5.0 and x86_64 Hurd reporting: https://www.phoronix.com/news/GNU-Guix-1.5-Released

---

**Governing rule:** Reuse upstream. Package what is missing. Test what is experimental. Keep the system reproducible.


## 13. Secure source supply chain — mandatory WGRP-01 gate

The review [Secure Software Supply Chains: GNU Guix Channel Authentication](GUIX-SECURE-SOFTWARE-SUPPLY-CHAIN-COURTES-2023-REVIEW.md) examines Courtès (2023) and cross-checks the current online Guix manual. It establishes the distinction between source authorization, freshness, build provenance, substitute trust, reproducibility and deployment authorization.

**Mandatory rule:** WGRP-01 is not complete merely because the candidate commit exists, a Git signature verifies, or a mirror serves the repository. The selected source history must authenticate from an independently verified channel introduction, and the canonical upstream/freshness relationship must be recorded.

Required evidence before accepting the baseline:

- canonical upstream commit and object ID independently resolved;
- trusted channel introduction, introductory commit and OpenPGP fingerprint independently sourced and verified;
- Guix channel history authentication output, without bypassing checks;
- exact Guix/Git versions, channel description, key material provenance and timestamp;
- mirror/canonical-head freshness assessment;
- reproducible record of the authenticated revision.

The paper's historical performance results are not WARENA measurements. The paper's SHA-1 discussion is not a current assessment of WARENA's Git object format. GitHub's December 2026 SHA-256 repository preview is a separate ecosystem development; do not infer that this existing repository has changed hash format.

**Current status remains unchanged:** direct Codeberg pin/authentication verification is NOT RUN; channel introduction authenticity is NOT VERIFIED; the WARENA baseline remains provisional. This section adds a qualification requirement; it does not claim that the gate has passed.


## 14. Upstream evidence refresh — 24 December 2026

The release team announced the Guix 1.6.0 toolchain/transition freeze for 2 November 2026 and confirmed on 9 November that the freeze was in effect on master. The Guix Data Service subsequently recorded the upstream `master` snapshot at commit `a0440f3422ce07055065c62d7de38ed5395bb960` on 22 December 2026.

These records establish an active release process and a dated upstream development snapshot. They do **not**, by themselves, establish that the final Guix 1.6.0 release artefact, signed tag, source tarball or binary tarball has been published. The expected release timing is not a substitute for checking the actual release page, tag, signature and checksums. Until those artefacts are verified, record the release state as **1.6.0 release process / final artefact verification pending**. Do not change the programme release context from 1.5.0 solely because a release freeze or target date has passed.

The Guix Data Service snapshot is a useful newer source observation than the 13 December third-party mirror candidate recorded in Section 3. It is not yet the accepted WGRP source pin: verify the canonical repository, authenticate the channel history from the documented introduction, resolve the full commit and tree, and record the exact checkout before updating the accepted baseline.

### Guile version handling

Do not use an upstream Guile release number as a proxy for the Guile package in a selected Guix revision. Conversely, a build-farm derivation showing `guile-3.0.9` as an input proves only that that derivation used that package at that source revision. It does not prove the latest GNU Guile upstream release or the complete package catalogue. Record separately:

- GNU Guile upstream release and authenticated source;
- Guix package definition/version at the pinned Guix commit;
- Guile runtime used to run Guix itself;
- Guile version used by any WARENA inventory/extraction environment.

### Sources

- [Guix 1.6.0 toolchain/transition freeze announcement](https://www.mail-archive.com/guix-devel%40gnu.org/msg76332.html)
- [Guix 1.6.0 freeze in effect on master](https://www.mail-archive.com/guix-devel%40gnu.org/msg76518.html)
- [Guix Data Service](https://data.guix.gnu.org/) — master snapshot dated 22 December 2026.
- [GNU Guile download information](https://www.gnu.org/software/guile/download/) — verify the exact upstream release separately.

**Status remains:** WGRP-001/002 RESEARCH SPECIFICATION; candidate source pin not authenticated; no inventory run, package build, target qualification or deployment claimed.
