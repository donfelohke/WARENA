# WARENA Comparative Technology Research and Benchmarking Framework

**Document ID:** WARENA-COMPARE-BENCH-2026-12-24  
**Revision date:** 24 December 2026  
**Status:** RESEARCH METHOD / TEST SPECIFICATION — NO BENCHMARKS EXECUTED  
**Authority:** WARENA Technology Constitution, Stack Register, Evidence Status and Technology Qualification Matrix.

> Compare the same workload, on a controlled platform, with recorded versions and configuration. Report what was measured, what was not measured, and where the result applies.

## 1. Purpose and governing rule

This framework makes compare/contrast, workload-based testing and evidence-backed decisions the standard method for evaluating WARENA technology candidates. It extends the existing Technology Qualification Matrix; it does not create a second stack register, supersede the Technology Constitution, or authorize installation, procurement, migration, deployment or a new dependency.

WARENA does not select a technology because it is newer, faster in an unrelated benchmark, more popular, philosophically attractive or easier to demonstrate. It qualifies a candidate against a named workload and actual operating constraints.

Every study must keep five evidence classes distinct:

1. **Primary-source facts:** project documentation, source code, release notes, standards, licence texts and security advisories.
2. **Architectural analysis:** design boundaries, dependency structure, interfaces, trust model and failure modes.
3. **External empirical evidence:** independently published measurements, retaining their platform, versions and workload.
4. **WARENA empirical evidence:** tests run under a recorded WARENA protocol on a named platform.
5. **Decision judgement:** reasoned fit against policy, workload, lifecycle and operational constraints.

An upstream claim is not a WARENA test. A published benchmark is not automatically transferable to another machine. An architectural advantage is not a measured performance result.

## 2. Comparison boundaries

Compare like with like at the correct architectural layer. A package manager, operating system, display server, compositor, toolkit, database, protocol and application are not interchangeable categories.

For each study, define:

- **Decision question:** the decision the study informs.
- **Workload:** the operation, user task or service being supported.
- **System boundary:** hardware, firmware, kernel, OS, runtime, libraries, application and network/storage dependencies included.
- **Candidates:** exact projects and versions; identify the control/reference implementation.
- **Exclusions:** candidates or conditions not tested, with reasons.
- **Acceptance criteria:** minimum policy, functional, performance, recovery and maintainability requirements.
- **Decision owner:** the human authority responsible for accepting or rejecting the conclusion.

A comparison may conclude that candidates serve different purposes, evidence is insufficient, or the existing baseline should be retained. A winner is not mandatory.

## 3. Comparison method

### Stage A — identity and upstream status

Record canonical upstream and repository; maintainers/governance/release process; latest stable release and observation date; relevant commit; supported and unsupported platforms; licences and firmware dependencies; security response; maintenance signals; dependencies/runtime; build system; and primary documentation.

A recent commit is not proof of project health. A release is not proof of compatibility. Distinguish upstream status from distribution packaging and WARENA integration.

### Stage B — architecture and capability

Describe the architectural model, interfaces/protocols, dependency graph, privileged components, data formats, persistence, interoperability, offline/local operation, network assumptions, failure modes, recovery, migration, portability, extensibility, accessibility and operator workflow.

Identify category errors and non-equivalent feature sets before scoring.

### Stage C — functional qualification

Define a common acceptance suite before performance testing. Include normal operation, edge cases, errors, interruption, restart, upgrade/downgrade, data export and recovery as applicable.

A performance result is not a selection argument if one candidate does not complete the same required function or silently omits work. Record functional failures separately.

### Stage D — empirical benchmarks

Use the same workload and input data, equivalent configuration, same hardware and controlled environmental conditions. Pin software versions and preserve commands/scripts. Benchmark only after the candidate passes the minimum functional gate.

### Stage E — synthesis and decision

Report source-supported findings, architecture differences, external evidence and its limits, WARENA results/raw-data location, policy/lifecycle fit, unresolved risks, decision confidence, scope and review date. A decision applies only to the tested version, platform and workload.

## 4. Qualification dimensions and hard gates

Use the existing 0–3 qualitative rubric in the Technology Qualification Matrix. Do not create a competing weighted scorecard. Keep measured performance in a separate evidence table.

| Dimension | Qualification question | Evidence |
|---|---|---|
| Purpose/workload fit | Does it solve a real WARENA requirement? | Traceability and functional test |
| Policy fit | Does it satisfy native-first, libre-first, local-first and human-control policy? | Licence/source audit and architecture review |
| Upstream health | Is it maintained, security-responsive and documented? | Upstream evidence |
| Interoperability | Does it use stable interfaces and coexist with the foundation? | Standards review and integration test |
| Reproducibility | Can inputs, source, toolchain and outputs be reconstructed? | Pinned build/rebuild |
| Resource fit | Does it meet CPU, memory, storage, power and network constraints? | Measurement |
| Security/privacy | Are privilege, data flows, updates and failure modes understood? | Threat model and security tests |
| Accessibility/usability | Can the intended operator use it reliably? | Task-based evaluation |
| Operability | Can it be monitored, diagnosed, upgraded and recovered? | Operational/recovery test |
| Exit/replacement | Can data and configuration be exported and migrated? | Export/migration test |

**Hard gates:** a policy violation, unresolved critical security issue, missing independent recovery path, unacceptable data-loss risk or failure of a mandatory workload cannot be offset by a higher score elsewhere. The human decision-maker retains authority.

## 5. Benchmark protocol

### 5.1 Test controls

Capture for every run:

- test ID/protocol revision, date/time and operator;
- privacy-safe host profile: CPU/SoC, RAM, storage/interface, GPU, network adapter and relevant firmware;
- power source/profile, temperature and throttling observations;
- OS, kernel, drivers, libraries, application and package/channel versions;
- source commit, compiler, flags, runtime and configuration;
- workload, dataset identity/hash, input size and expected output;
- command line, script revision and environment variables;
- warm-up, cache state, run count, cool-down and background load;
- raw output, logs, exit status and integrity hashes.

Do not publish serial numbers, credentials, private network details or other host identifiers. Retain enough non-sensitive detail to reproduce the result.

### 5.2 Repetition and reporting

- Use at least five measured repetitions for initial screening where the workload permits; use more for noisy/high-variance tests.
- Separate warm-up from measured runs.
- Report median and spread (minimum/maximum plus interquartile range or standard deviation as appropriate). For latency-sensitive workloads, include p95/p99 when sample size supports it.
- Preserve every run. Do not discard outliers without documenting the cause and retaining raw data.
- Repeat on another day or independent environment before treating a small difference as robust.
- Alternate candidate order when thermal drift, cache state or background activity could bias results.
- Record failures, crashes, timeouts and incomplete work; never report only successful runs.
- Report measurement overhead and tool version.
- Do not imply statistical significance from a small sample.

A difference smaller than run-to-run variation is not a meaningful win. If results overlap materially, report a tie or inconclusive result.

### 5.3 Metrics by workload

| Workload | Measurements |
|---|---|
| CPU/compilation | Wall time, CPU time, throughput, peak RAM, build success, reproducibility |
| Memory/data processing | Throughput, peak RAM, page faults, scaling and correctness |
| Storage | Sequential throughput, random IOPS, latency distribution, fsync/durability, recovery and integrity |
| Networking | Throughput, RTT, jitter, loss, connection setup, CPU cost and interruption behaviour |
| Desktop/graphics | Frame-time distribution, dropped frames, input-to-display latency, GPU/CPU use, memory, suspend/resume and app compatibility |
| Audio/real-time I/O | End-to-end latency, jitter, xruns/dropouts, buffer size, CPU load and recording integrity |
| Spatial/vision | Latency, tracking error against ground truth, drift, relocalisation, dropped frames, resource use and privacy behaviour |
| Embedded/edge | Boot time, idle/peak power, energy per task, thermal throttling, memory, I/O and recovery |
| Backup/recovery | Backup/restore duration, integrity, RPO/RTO, storage overhead and offline recovery |
| Package/build systems | Evaluation/build time, cache/substitute coverage, closure size, rebuild reproducibility and rollback |

Do not collapse incompatible metrics into one aggregate score. Present raw measurements with workload context.

## 6. Benchmark toolchain — candidates, not assumed dependencies

Select tools per test; verify availability, licence, platform support and suitability first.

| Tool | Potential use | Caution |
|---|---|---|
| Phoronix Test Suite (PTS) | Benchmark orchestration and result management | Verify individual profiles, dependencies, platform support and workload relevance |
| fio | Storage workload generation and I/O measurement | Specify engine, block size, queue depth, read/write mix, direct I/O, dataset and durability semantics |
| iperf3 | TCP/UDP throughput | Pair with latency/loss and application-level tests; endpoints and network path matter |
| hyperfine | Command-line microbenchmarks | Control cache, warm-up, process startup and environmental noise |
| perf | Linux performance counters/profiling | Permissions, counter availability and CPU model affect results; not a portable cross-OS metric |
| stress-ng | Stress and stability workloads | Stress is not a performance benchmark |
| sysbench | Selected CPU, memory, file I/O and database tests | Synthetic workload; validate relevance/configuration |
| rt-tests/cyclictest | Linux scheduling-latency investigation | Not proof of hard real-time guarantees; record kernel, scheduler, CPU isolation and load |
| OpenBenchmarking | External result data and profile discovery | External results are context, not WARENA measurements; inspect platform differences |

This is a discovery shortlist, not a package-install request. Do not assume any tool is present in Guix, on the reference laptop or on GNU/Hurd. Linux tool availability does not imply Hurd support.

## 7. Initial comparative research register

These are proposed studies, not completed comparisons. Define workload and exact versions before testing.

| Priority | Comparison | Workload/decision question | First evidence gate |
|---|---|---|---|
| P0 | Source authentication and supply-chain integrity | Guix channel authentication, TUF, in-toto/SLSA, Sigstore, substitute trust and reproducible builds | Map threat models, trust roots, freshness, key lifecycle and build provenance; no framework is assumed to replace another |\n| P0 | GNU Guix vs Nix/Nixpkgs vs Debian | Reproducible system/package management, trust, rollback, operational burden | Architecture, source/channel trust, package/build model; then bounded equivalent package/build tests |
| P0 | Guix definitions vs builds vs runtime vs substitutes | What does target support mean, especially for Hurd/RISC-V? | Separate datasets and denominators; cache coverage is not build/runtime coverage |
| P1 | X.Org vs XLibre | X11 compatibility, driver support, security and operations | Same GPU, kernel, Mesa, display/input stack and application suite |
| P1 | Btrfs vs ext4 | Workstation data integrity, snapshots, maintenance and recovery | Same device/dataset; include failure/recovery, not throughput alone |
| P1 | Restic vs BorgBackup | Encrypted backup, deduplication, retention and independent restore | Same dataset, repository location, settings and restore acceptance |
| P1 | GNUstep/Gershwin vs GTK/Qt application paths | Native application feasibility and ecosystem coverage | Compare actual applications and integration; frameworks are not interchangeable desktop environments |
| P1 | AMD64 vs ARM64 vs RISC-V | Portability, performance, power and software ecosystem | Exact SoCs/boards, memory, firmware and toolchains—not ISA labels alone |
| P2 | MQTT vs NATS | Messaging semantics, delivery, offline/edge operation and operations | Same topology, payload, delivery semantics and failure scenarios |
| P2 | SQLite vs DuckDB vs PostgreSQL | Embedded transactions vs analytics vs concurrent service data | Separate workload profiles; not universal substitutes |
| P2 | SuperCollider vs Pure Data | GENJE synthesis, live performance, MIDI/audio routing and reproducibility | Same patch/workload, device, sample rate, buffer and latency target |
| P2 | RTAB-Map vs ORB-SLAM3 | IKAI mapping/localisation feasibility | Same sensor, calibration, sequence and ground truth; accuracy/drift before speed |
| P2 | CPU vs GPU vs NPU inference | Local inference latency, energy, quality and freedom | Same model, precision, runtime, output quality and thermal/power envelope |
| P2 | 9P vs NFS vs SMB | File access and distributed-workspace interoperability | Same endpoints, network, cache policy, metadata and small/large-file workloads |

Priorities are provisional. Reprioritise only when a named workload, blocker or new upstream evidence justifies it.

## 8. Reference platform and test tiers

The repository's HP EliteBook 835 G8 / Ryzen 5 PRO 5650U reference is a candidate control platform, subject to exact host inventory. The model name does not establish exact RAM, storage, firmware, display panel, wireless chipset or current operating environment.

1. **Tier A — reference workstation:** controlled local tests on the verified reference host. Suitable for initial desktop, package, storage, audio and CPU workflows.
2. **Tier B — alternate architecture/device:** exact ARM64 or RISC-V board/SoC and peripherals, after hardware and firmware identity are recorded.
3. **Tier C — emulation/virtualisation:** QEMU or another emulator for boot, interface and portability experiments. Label emulated performance; do not compare it directly with native hardware.

GNU Hurd and other experimental targets begin in isolated laboratories. A successful boot is one functional observation, not proof of general hardware, package or desktop support.

## 9. Evidence record and data model

Keep raw tool output immutable; derived summaries must point back to it.

| Field | Meaning |
|---|---|
| study_id, test_id, run_id | Stable identifiers |
| candidate_id, candidate_version | Exact implementation/version |
| source_revision | Commit/tag/channel and provenance |
| host_profile | Privacy-safe hardware/platform description |
| environment | OS, kernel, driver, runtime and configuration |
| workload_id, dataset_hash | Workload and input identity |
| tool, tool_version, command | Measurement provenance |
| started_at, duration, exit_status | Execution facts |
| metric_name, metric_value, unit | Raw measurement |
| repeat_index, warmup, temperature | Experimental context |
| result_status | PASS / FAIL / INCOMPLETE / NOT RUN |
| raw_artifact, sha256 | Immutable output reference and integrity |
| limitations, notes | Interpretation boundaries |

Use CSV/TSV or JSON Lines for portable raw records. DuckDB or SQLite may be a derived analysis index, not the sole authoritative copy. Keep scripts, manifests and human-readable conclusions under version control; store large datasets and machine outputs with explicit provenance and retention policy.

Suggested layout (create study files only when commissioned; do not prepopulate empty catalogues):

~~~text
docs/research/comparative/
  README.md
  COMPARISON-REGISTER.md
  BENCHMARK-PROTOCOL.md
  studies/
  results/
data/benchmarks/
  manifests/
  raw/
  summaries/
~~~

## 10. Decision/report template

Every completed study should include: question and scope; workload and acceptance criteria; candidate identity and provenance; architecture comparison; functional results; benchmark environment/protocol; measurements with units/repeats/variability; failures and limitations; policy/security/maintenance/recovery assessment; decision/confidence/unknowns; reproduction instructions/raw-data references; review date and superseding-evidence trigger.

Use the labels in Evidence Status. If a test has not run, say **NOT TESTED** or **NOT RUN**. Source review is not a benchmark. Do not call a candidate QUALIFIED without passing workload-specific acceptance criteria.

## 11. First execution sequence

1. Establish a clean, authenticated Guix source baseline under WGRP-001/002.
2. Complete reference-host inventory and Gate A recovery prerequisites before destructive system changes.
3. Define one repeatable workload and acceptance suite for the reference host.
4. Begin P0 Guix/Nix/Debian architecture and bounded package/build comparison. Keep Guix's role as WARENA reference distinct from Nix and Debian comparator roles.
5. Separate package definition, build success, runtime success and substitute availability in every target report.
6. Run P1 comparisons only when workload and dependencies are available; prioritise X.Org/XLibre and Btrfs/ext4 when host and recovery gates permit.
7. Add tool-specific scripts/raw datasets only after protocol review.
8. Update the existing Stack Register and Technology Qualification Matrix only when evidence changes a disposition.

No benchmark is executed by authoring this framework. No host changes, package installation, procurement, deployment or production selection are authorized by it.

## 12. Sources and related records

Internal authorities:

- [WARENA Technology Constitution](../TECHNOLOGY-CONSTITUTION-2026-11-17.md)
- [WARENA Technology Qualification Matrix](../WARENA-TECHNOLOGY-QUALIFICATION-MATRIX-2026-12-06.md)
- [WARENA Stack Register](../STACK-REGISTER.md)
- [WARENA Evidence Status](../EVIDENCE-STATUS.md)
- [WARENA Validation Discipline](../VALIDATION.md)
- [WGRP-001 — GNU Guix Baseline, Package Inventory and Platform Qualification](WGRP-001-GUIX-BASELINE-PACKAGE-INVENTORY-2026-12-24.md)

Tool references:

- Phoronix Test Suite: https://www.phoronix-test-suite.com/
- OpenBenchmarking.org: https://openbenchmarking.org/
- fio: https://fio.readthedocs.io/
- iperf3: https://iperf.fr/
- hyperfine: https://github.com/sharkdp/hyperfine
- Linux perf: https://perf.wiki.kernel.org/
- stress-ng: https://github.com/ColinIanKing/stress-ng
- sysbench: https://github.com/akopytov/sysbench
- rt-tests: https://git.kernel.org/pub/scm/utils/rt-tests/rt-tests.git/

External tool documentation is a starting point for source review, not proof that a tool is installed, packaged, supported on all targets or appropriate for a given test.

---

**Governing rule:** compare the workload, measure the system, preserve the evidence, and let the human decide.


## 13. Mandatory security study — source authenticity and build provenance

**Study:** [Secure Software Supply Chains: GNU Guix Channel Authentication](GUIX-SECURE-SOFTWARE-SUPPLY-CHAIN-COURTES-2023-REVIEW.md).

This P0 study uses Ludovic Courtès' 2023 paper as foundational design evidence and checks the documented Guix channel-authentication model against the current online manual. It is a source review, not a WARENA security audit or test result.

Keep the following assurance layers distinct:

1. source identity and Git object integrity;
2. signer identity and project authorization;
3. authenticated channel history and anti-rollback;
4. freshness relative to canonical upstream;
5. source review and vulnerability assessment;
6. build inputs, builder identity and provenance attestations;
7. substitute signature/policy and binary trust;
8. reproducible rebuild and output comparison;
9. deployment authorization and operational recovery.

A result at one layer does not prove the others. In particular, a signed commit is not proof of project authorization; an authenticated channel is not proof that authorized code is benign; a reproducible build is not proof that the selected source was legitimate; and an authenticated mirror is not necessarily current.

The WGRP-001 source-baseline gate now requires independent verification of the canonical Guix commit, channel introduction and signing fingerprint, channel history authentication, and mirror freshness. Those checks remain NOT RUN / NOT VERIFIED until evidence is collected against the exact selected Guix revision.

Git SHA-256 support is a separate version-sensitive research item. The paper's SHA-1 discussion is historical; inspect the repository's actual object format and tooling compatibility before proposing any migration. No migration is proposed here.
