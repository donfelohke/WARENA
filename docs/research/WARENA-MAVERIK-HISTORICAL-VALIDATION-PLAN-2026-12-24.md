# GNU/MAVERIK Historical Revival — Validation and Prototype Plan

**Date:** 24 December 2026  
**Status:** PLAN; archive retrieval blocked; no original build or runtime test  
**Authority:** Isolated prototype authorised. No host installation or production deployment.

## 1. Validation philosophy

Keep four evidence levels separate:
- **Artifact evidence:** source bytes, signatures, hashes, archive metadata.
- **Build evidence:** compiler/toolchain, dependency closure, commands, logs and exit status.
- **Runtime evidence:** launch, rendering, input, interaction and shutdown observations.
- **Compatibility evidence:** patch set, regression tests and repeatable result.

A passing archive-audit helper test is not a passing MAVERIK source audit. A successful compile is not a passing runtime test. A running demo is not production qualification.

## 2. Environment stages

### V0 — metadata-only
Use the Python standard-library archive audit helper. Do not extract, configure or execute archive contents.

### V1 — safe extraction
Only after H1 authentication and static review. Extract into a new unprivileged temporary directory; reject traversal and unsafe links; preserve original archive untouched. Capture the extracted tree manifest.

### V2 — build sandbox
Use a disposable VM or similarly isolated environment. Pin the OS image, compiler, make, graphics headers/libraries and all dependencies. No writable host-home mount, no privileged container, no system install, no network during build after inputs have been staged. Record exact configuration.

### V3 — build
Attempt unmodified build first. Run static checks and capture all compiler diagnostics. If it fails, classify failures before editing: missing dependency, obsolete API, compiler diagnostic, generated-file assumption, architecture assumption or source defect.

### V4 — runtime
Run the smallest original demo first. Start with software rendering if supported; test hardware acceleration separately. Record display server, Mesa/driver versions, GL vendor/renderer/version, window size, frame behavior, input devices and errors. Do not connect headsets or human sensors in this phase.

### V5 — minimal compatibility patch
One concern per patch. Every patch needs rationale, affected files, test evidence and a reversal path. Keep a clean pristine-source tree and a separate patched tree.

## 3. Test matrix

| ID | Test | Method | Pass condition |
|---|---|---|---|
| MAV-T01 | Archive readability | tar metadata audit | All members enumerated; no parser error |
| MAV-T02 | Path safety | Inspect paths and link targets | No unresolved traversal/absolute path hazards |
| MAV-T03 | Integrity | SHA-256 + signature verification | Hash recorded; signer identity and verification result explicit |
| MAV-T04 | Licence | Review COPYING, headers, assets | Redistribution/build boundary documented |
| MAV-T05 | Dependency closure | Source/build scan | All required dependencies and versions identified |
| MAV-T06 | Clean configure | Fresh sandbox | Configure completes or failure is classified |
| MAV-T07 | Unmodified compile | Pinned toolchain | Build completes without source patch, or exact failure documented |
| MAV-T08 | Repeated build | Clean second build | Same source/config; output differences explained |
| MAV-T09 | Demo startup | Launch minimal demo | Process starts and exits cleanly |
| MAV-T10 | Rendering | Mesa/software then hardware path | Correct scene visible; GL context details recorded |
| MAV-T11 | Input | Keyboard/mouse controls | Expected input events and interaction callbacks occur |
| MAV-T12 | Lifecycle | Startup, resize, close, cleanup | No reproducible crash or resource leak in tested path |
| MAV-T13 | Patch regression | Re-run affected tests | Patch behavior is demonstrated and reversible |
| MAV-T14 | Reproducibility | Rebuild from preserved inputs | Independent repeat yields documented equivalent result |

Where numerical performance is reported, record hardware, resolution, scene complexity, renderer, driver, measurement method and repetitions. Do not compare frame rates across unlike conditions.

## 4. Prototype helper tests

The metadata-only helper:
- calculates SHA-256 of archive bytes;
- enumerates members without extraction;
- records regular files, directories, symlinks, hardlinks and special entries;
- flags absolute or parent-traversal member paths;
- reports top-level names, extension counts, selected documentation/build files and largest members.

The helper was syntax-checked and run against a synthetic tar.gz fixture containing a README and COPYING; it returned a valid JSON report and identified the expected files. A second synthetic fixture containing a parent-traversal member was flagged and returned exit status 1. These are narrow helper tests, not a security certification or a MAVERIK test.

Known helper limitations:
- it does not verify signatures;
- it does not inspect symlink targets for escape from an extraction root;
- it does not detect malicious content or decompression bombs;
- it does not extract files or inspect source code;
- it does not validate archive semantics beyond metadata and parser behavior.

## 5. Stop conditions

Stop and report rather than proceeding if:
- source archive signature is invalid or signer identity is unresolved;
- licence/asset rights cannot be determined for intended handling;
- archive contains unexplained traversal, special files or dangerous links;
- build scripts require privileged host changes;
- build requires unpinned downloads or opaque binary blobs;
- the only available route requires exposing user data or sensors;
- a patch changes core semantics without a regression test;
- the experiment cannot be isolated safely.

## 6. Required evidence bundle

For each run, preserve:
- run ID and UTC timestamp;
- source archive URL, byte size and SHA-256;
- signature result and key fingerprint;
- source tree manifest;
- sandbox image and configuration;
- toolchain and dependency versions;
- exact commands;
- stdout/stderr logs and exit codes;
- output artifact hashes;
- test observations and screenshots where appropriate;
- patches and patch hashes;
- deviations, limitations and operator decision.

No user-specific host inventory is required for the initial synthetic/VM phase. If a later test depends on a particular workstation or GPU, request and record only the minimum hardware facts needed.

## 7. Current execution status

| Activity | Result |
|---|---|
| Prototype helper implementation | DONE |
| Helper syntax check | PASS |
| Synthetic archive smoke test | PASS |
| Download GNU/MAVERIK 6.5 | BLOCKED: execution environment DNS resolution failure |
| Real archive hash | NOT AVAILABLE |
| Signature verification | NOT RUN |
| Source extraction | NOT RUN |
| Build environment reconstruction | NOT RUN |
| Original compilation | NOT RUN |
| Original demo execution | NOT RUN |

**Next gate:** obtain the official 6.5 archive and detached signature through a functioning network path, then resume at V0. Do not skip authentication or source review.
