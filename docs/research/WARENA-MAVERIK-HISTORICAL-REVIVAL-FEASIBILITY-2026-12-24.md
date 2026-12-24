# WARENA — GNU/MAVERIK Historical Revival Feasibility Programme

**Date:** 24 December 2026  
**Scope:** Historical GNU/MAVERIK revival only  
**Execution authority:** Isolated prototype authorised; no production deployment, host modification, procurement, or replacement-engine development authorised  
**Status:** FEASIBILITY / SOURCE RECOVERY PENDING / PROTOTYPE TOOL SCAFFOLD TESTED ON SYNTHETIC FIXTURE

## 1. Executive decision

**Decision: PROCEED CONDITIONALLY with historical recovery and a contained compatibility prototype.**

The historical target is GNU/MAVERIK 6.5, the latest release identified in the GNU archive listings examined for this programme. The 6.5 archive is listed as approximately 5,161,473 bytes and dated 15/16 March 2013 depending on mirror presentation. The archive listing also exposes a detached signature. These facts establish a retrievable historical target, not successful authentication, source integrity, current buildability, or runtime compatibility.

MAVERIK was described by its authors as a virtual-reality microkernel and as a system for managing graphics and interaction in interactive virtual environments. The 2001 paper describes its use of application data through a callback mechanism and an object-oriented classes/objects/methods framework. The 1999 education paper describes a modular, extensible high-level system, with Mesa/OpenGL rendering. These are primary historical descriptions; they do not establish present-day support.

The programme does **not** propose a MAVERIK-NG rewrite. It seeks to preserve, build, run, document, and if necessary minimally patch the historical implementation. Any compatibility patch must be separately recorded and must not silently alter its architecture.

## 2. Scope and exclusions

### In scope
- Recover original GNU/MAVERIK release artifacts and detached signatures.
- Compare available release versions and identify the canonical target.
- Authenticate the archive where signing-key material can be established.
- Preserve source bytes, hashes, metadata, documentation and provenance.
- Inspect licence notices and third-party components.
- Inventory build scripts, compiler assumptions, libraries, graphics APIs, window-system dependencies and demo assets.
- Reproduce a build in an isolated, disposable environment.
- Run a minimal historical demo where feasible.
- Record source changes as minimal, reviewable patches.
- Produce a compatibility report, test evidence and recovery instructions.

### Out of scope
- Production deployment or system-wide installation.
- Replacing MAVERIK with Godot, Monado, VulkanSceneGraph, OpenUSD, Omniverse or a new runtime.
- Reimplementing DEVA or DEVA3.
- Adding modern XR/headset support before the historical baseline is understood.
- Connecting participant cameras, body tracking, eye tracking or biometric sensors.
- Any automatic upload of source, assets or participant data to third-party services.
- Procurement or modification of the user's workstation.

## 3. Historical target and evidence

The initial target is **maverik-6.5.tar.gz**. Mirror indexes report a 2013 archive date and size of 5,161,473 bytes. A GNU archive signature filename is listed by independent mirror indexes. A Fossies archive catalogue reports the package includes README, INSTALL, COPYING, Makefile, source, demos and substantial PDF/PostScript documentation. Its catalogue describes rendering through Mesa or OpenGL.

The archive catalogue is useful for planning inspection but is not a substitute for inspecting downloaded bytes. The exact archive hash, signature validity, signing-key identity, source tree, dependency versions and actual build instructions remain **UNKNOWN / NOT VERIFIED** until recovery succeeds.

Version comparison should include 6.5 and, where available, 6.4, 6.3, 6.2 and 6.1. Do not assume that the highest version is automatically the most reproducible: record source changes, signatures, build instructions and demo compatibility for each candidate.

## 4. Work packages and gates

| Gate | Work package | Required evidence | Exit decision |
|---|---|---|---|
| H0 | Artifact discovery | Exact URLs, archive sizes/dates, signature files, mirror provenance | Select candidate archive(s) |
| H1 | Authentication and preservation | SHA-256, signature verification result, signer/key fingerprint, immutable local copy | Accept or quarantine artifact |
| H2 | Source and licence audit | Tree inventory, COPYING/headers, third-party notices, dependency register | Define lawful build boundary |
| H3 | Build-environment reconstruction | Compiler, make, libraries, graphics stack, OS assumptions, exact commands | Reproducible build recipe |
| H4 | Isolated compilation | Build logs, exit status, warnings, resulting artifacts, environment manifest | Build pass/fail with cause |
| H5 | Runtime and demo | Launch logs, rendering observations, input behavior, crash report | Runtime pass/fail |
| H6 | Compatibility patching | Minimal patch series, rationale, before/after tests, provenance | Historical compatibility result |
| H7 | Preservation and handoff | Source archive, checksums, build notes, patch series, test report, known limitations | Archive and close prototype |

A gate may stop the programme. Failure to authenticate does not authorize bypassing provenance controls; it triggers quarantine and a documented decision about whether a separately labelled research-only copy may be inspected.

## 5. Initial feasibility assessment

| Dimension | Preliminary assessment | Evidence state |
|---|---|---|
| Artifact availability | Promising; multiple archive indexes list 6.5 | Secondary mirror metadata observed |
| Source completeness | Likely includes source, docs and demos | Catalogue metadata; archive not inspected |
| Licence | Historical materials describe GPL; exact 6.5 notices require inspection | Not verified against archive bytes |
| Build-system recoverability | Plausible | Unknown until INSTALL/Makefile review |
| Compiler compatibility | Material risk | No build attempted |
| Mesa/OpenGL compatibility | Material risk; historical API and context assumptions unknown | No runtime attempted |
| X11/window-system compatibility | Unknown | Source inspection required |
| Demo asset preservation | Likely substantial | Catalogue metadata only |
| Security suitability | Not suitable for untrusted input until audited | No security audit |
| Production suitability | Not established; no production adoption | Explicitly not authorised |

**Overall:** historical recovery is feasible enough to justify a bounded prototype. Modern build and runtime feasibility remain unproven. The expected difficulty lies less in downloading a 5 MB archive than in reconstructing the historical compiler/graphics/window-system environment and distinguishing source defects from modern platform incompatibilities.

## 6. Prototype containment model

The first prototype is a read-only archive-audit utility and a disposable build sandbox plan. It must not:
- extract files into a home directory or system prefix;
- execute configure scripts, Makefiles, demos or post-install hooks automatically;
- invoke privileged commands;
- alter Guix profiles, host packages, display configuration or drivers;
- access cameras, microphones, headset sensors or network services;
- fetch dependencies implicitly.

After H1 and H2, build experiments should run in a disposable VM/container or equivalent isolated environment with:
- no privileged host mounts;
- no host home directory mounted writable;
- network disabled after dependencies are acquired and pinned;
- a dedicated source copy and build directory;
- explicit CPU, memory and disk limits;
- captured environment and command logs;
- no install phase unless redirected to a disposable staging prefix.

A sandbox is a containment aid, not proof that the source is safe.

## 7. Historical architecture questions to answer from source

The source audit must establish, rather than assume:
1. Which structures represent world objects, geometry, application data and interaction state?
2. What is the exact callback lifecycle and who owns callback data?
3. How are object classes, instances and methods registered or dispatched?
4. How are spatial queries, visibility and collision/interaction handled?
5. Which code is core and which is renderer/backend or demo code?
6. Which rendering calls target legacy OpenGL, GLU, Mesa-specific APIs or extensions?
7. Which window-system and input APIs are assumed?
8. What threading, event-loop and timing assumptions exist?
9. Which assets and file formats are bundled, and under what terms?
10. Which parts can be built/tested without graphics hardware?

Do not retrofit a modern microkernel interpretation onto a toolkit without source evidence. Preserve the original terminology and explain its historical meaning.

## 8. Compatibility strategy

Use a staged compatibility ladder:

1. **Unmodified source build** with historically appropriate dependencies where obtainable.
2. **Modern compiler build** with warnings captured; do not mass-edit source to silence warnings.
3. **Compatibility shims** for removed APIs only when behavior can be tested.
4. **Graphics compatibility path** using available Mesa/OpenGL compatibility facilities.
5. **Minimal source patches** with one concern per patch.
6. **Demo execution** using the smallest self-contained sample before larger demos.

Do not port to Vulkan or OpenXR as an early step. Those are separate ports, not historical revival. If the original renderer cannot operate on current systems, first preserve a reproducible historical VM image or container recipe, subject to licence and platform feasibility.

## 9. Acceptance criteria

The historical revival prototype is successful only if all applicable criteria are evidenced:

- Original archive and signature files are preserved with source URL and retrieval date.
- SHA-256 hashes are recorded; signature result and key fingerprint are explicit.
- Licence and third-party notices are reviewed.
- Build dependencies and exact versions are recorded.
- An unmodified build is attempted and result recorded.
- Any compatibility patch is isolated, justified and reversible.
- At least one original demo runs in the isolated environment, or a precise blocker is documented.
- Rendering and input behavior are observed and logged.
- No host-wide changes or unauthorized sensor/network access occur.
- A clean rebuild can be repeated from the preserved inputs.

A successful compilation alone is not a successful revival. Runtime and demo behavior are separate gates.

## 10. Current execution log — 24 December 2026

- Repository research reviewed: 3 December DEVA/MAVERIK dossier; 14 December XR research; 24 December Omniverse/OpenUSD addendum.
- Historical research corroborated against University of Manchester research metadata, Eurographics digital library metadata, GNU/mirror archive listings and Fossies package catalogue.
- GNU/MAVERIK 6.5 archive and detached-signature listing identified.
- Attempted archive retrieval in the execution environment; network name resolution failed. No archive bytes were obtained.
- No hash was calculated for the real archive; no signature was verified.
- No original source was extracted, compiled or executed.
- A standard-library, metadata-only archive inspection prototype was implemented and tested against a synthetic tar.gz fixture. It reports SHA-256, member paths/types, file sizes, extension counts and suspicious paths without extracting or executing members. This validates the helper's basic mechanics only; it does not validate MAVERIK itself.
- Prototype tool: prototypes/maverik-historical/tools/maverik-source-audit.py.

## 11. Risks and controls

| Risk | Control |
|---|---|
| Compromised or substituted archive | Verify detached signature and signer identity; compare mirrors and hashes |
| Ambiguous licence or bundled assets | Inspect COPYING, headers, notices and demo assets separately |
| Unsafe archive paths or links | Metadata audit before extraction; safe extraction policy |
| Old build scripts execute arbitrary commands | Never run before static inspection; isolated disposable environment |
| Legacy graphics APIs unavailable | Reconstruct historical stack; preserve compatibility VM as fallback |
| Modern compiler changes semantics | Start unmodified; record warnings; patch minimally |
| Demo binaries are architecture-specific | Treat binaries as evidence only; rebuild from source |
| Unmaintained code vulnerabilities | No network exposure or production use |
| Scope drift into a rewrite | Keep modern successor and engine comparisons outside this historical programme |

## 12. Decision register

| ID | Decision | Status |
|---|---|---|
| MAV-H-001 | Historical-only revival scope | AUTHORISED |
| MAV-H-002 | GNU/MAVERIK 6.5 first candidate | PROVISIONAL; compare earlier releases |
| MAV-H-003 | Prototype execution in isolation | AUTHORISED |
| MAV-H-004 | Host modification / system installation | NOT AUTHORISED |
| MAV-H-005 | Production adoption | NOT AUTHORISED |
| MAV-H-006 | Modern renderer or kernel rewrite | OUT OF SCOPE |
| MAV-H-007 | Preserve existing WARENA research and add cross-links | AUTHORISED |

## 13. Sources and research trail

- Hubbold et al., “GNU/MAVERIK: A microkernel for large-scale virtual environments,” Presence: Teleoperators and Virtual Environments, 10(1), 2001, pp. 22–34. DOI: https://doi.org/10.1162/105474601750182298. University of Manchester research record: https://research.manchester.ac.uk/en/publications/gnumaverik-a-microkernel-for-large-scale-virtual-environments/
- Howard, Hubbold and Murta, “MAVERIK: A Virtual Reality System for Research and Teaching,” Eurographics digital library record: https://diglib.eg.org/items/08ded232-2532-4fa8-b951-9bd19cc96d4c
- GNU archive directory: https://ftp.gnu.org/gnu/maverik/
- GNU/MAVERIK 6.5 archive: https://ftp.gnu.org/gnu/maverik/maverik-6.5.tar.gz
- GNU/MAVERIK 6.5 detached signature: https://ftp.gnu.org/gnu/maverik/maverik-6.5.tar.gz.sig
- GNU archive mirror index: https://ftp.kaist.ac.kr/gnu/maverik/
- Fossies 6.5 archive catalogue: https://fossies.org/linux/misc/old/maverik-6.5.tar.gz/index_sa.html
- Historical T2 package metadata (version 6.2; corroborative only): https://www.t2linux.com/packages/maverik

**Evidence note:** Search/catalogue metadata is not a substitute for direct inspection of original archive bytes. Record every subsequent claim against a specific file, line, hash, build log or runtime observation.
