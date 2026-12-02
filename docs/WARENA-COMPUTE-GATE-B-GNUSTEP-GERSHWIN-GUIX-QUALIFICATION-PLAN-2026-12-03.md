# WARENA COMPUTE — Gate B: GNUstep and Gershwin Guix Qualification Plan

**Plan date:** 3 December 2026  
**Parent:** [Gate A — Guix Foundation Qualification Plan](WARENA-COMPUTE-GATE-A-GUIX-FOUNDATION-QUALIFICATION-PLAN-2026-12-02.md)  
**Architecture baseline:** [WARENA COMPUTE research update](WARENA-COMPUTE-RESEARCH-UPDATE-2026-11-30.md)  
**Status:** PLAN / SOURCE REVIEW — NOT BUILT, NOT INSTALLED, NOT DEPLOYED

## 1. Purpose and boundary

Gate B qualifies the GNUstep application framework and Gershwin desktop component stack as separately packaged, reproducible software on GNU Guix. It is not a desktop migration or a decision to make Gershwin the production default.

Gate B has two workstreams:

- **B1 — GNUstep foundation:** Objective-C runtime, GNUstep Make, Base, GUI and display backend.
- **B2 — Gershwin desktop:** individual upstream desktop components, their source pins, build graph, runtime/session integration and recovery.

The Gate B work can begin in a disposable Guix build environment before the reference laptop passes Gate A. It must not be installed onto the reference laptop or used to justify host changes until Gate A and a separate operator review are complete.

No Guix package availability, successful build, ABI compatibility, GUI session, benchmark or deployment is claimed by this plan.

## 2. Decisions carried forward

- Guix is WARENA's reference system foundation; compatibility environments remain permitted.
- X.Org is the X11 compatibility/control baseline. XLibre is a separate experiment.
- GNUstep is an application framework, not a desktop environment or window manager.
- Gershwin is an integrated GNUstep/X11 desktop candidate and a first-class packaging target, not a production default.
- Package upstream components independently. Do not wrap Gershwin's root-oriented installer in a Guix derivation.
- Prefer upstream package definitions and transformations first. Add an overlay only after a documented gap is established.
- Preserve Objective-C runtime/ABI coherence. Do not mix objects and libraries built against incompatible Objective-C ABIs.
- Keep Window Maker as the simple X11 comparison/recovery baseline until Gershwin passes the required tests.

## 3. Current upstream source baseline

The official GNUstep download page, checked 3 December 2026, lists these current stable core sources:

| Component | Upstream release listed | Responsibility | Initial gate |
|---|---:|---|---|
| GNUstep Make (`tools-make`) | 2.9.4 | Build rules, configuration and GNUstep environment | B1.1 |
| libobjc2 | 2.3 | Modern Objective-C runtime | B1.0 |
| GNUstep Base (`libs-base`) | 1.32.0 | Foundation-style non-GUI APIs | B1.2 |
| GNUstep GUI (`libs-gui`) | 0.33.0 | AppKit/OpenStep-style GUI framework | B1.3 |
| GNUstep Backend (`libs-back`) | 0.33.0 | Display/event backend | B1.4 |

Use the exact release/tag currently offered by upstream when the build is performed; re-check before pinning. The GNUstep download page says many source packages are signed and directs users to the GNUstep project keyring. Verify signatures where available, in addition to source hashes. Do not treat a version string or GitHub tag alone as complete provenance.

Primary source: https://home.gnustep.org/resources/downloads.html

### 3.1 Objective-C runtime and ABI

The modern GNUstep runtime is designed for Clang and supports multiple Objective-C ABIs. GNUstep Make release notes document explicit runtime ABI selection, including `gnustep-2.0`; the runtime project warns that mixing libraries built for incompatible ABIs is unsupported.

Gate requirements:

- Pin the runtime source tag and all recursive submodules.
- Record Clang/LLVM, CMake, C++ standard library, linker and build-tool versions.
- Record the runtime ABI selected by GNUstep Make.
- Confirm that Base, GUI, Backend, Gorm, YCode and Gershwin applications use a coherent ABI and matching runtime.
- Do not enable legacy ABI compatibility by default without a demonstrated application requirement.
- Test Objective-C exceptions, ARC, blocks, selector dispatch, autorelease pools and runtime loading.
- Preserve runtime test output and the exact compiler flags.

The libobjc2 2.3 release notes describe updates to blocks runtime integration, AArch64 page-size handling, selector APIs, ABI calling conventions and memory-leak fixes. These are reasons to pin and test the runtime, not proof of compatibility with every GNUstep application.

References:
- https://github.com/gnustep/libobjc2
- https://github.com/gnustep/libobjc2/releases
- https://developer.gnustep.org/APIRefs/Make/ReleaseNotes.html

### 3.2 GNUstep Make and Base

The current GNUstep Linux build guide recommends Clang for Objective-C 2.0 support, then builds libobjc2, GNUstep Make and Base in that order. Its Base dependency list includes GNUstep Make, GnuTLS or OpenSSL, libffi, libxml2, libxslt, zlib, Avahi, ICU, tzdata and libcurl.

For Guix packaging, convert these into explicit derivation inputs. Do not source a mutable system-wide `GNUstep.sh` in a way that leaks host paths into the build. Use the package's installed environment and Guix store references; test `gnustep-config` outputs and all generated wrapper scripts for store-path correctness.

GNUstep Base is not based on CoreFoundation. GNUstep CoreBase is optional and its upstream documentation currently warns that it is less mature. Do not add CoreBase to the minimum foundation unless an application demonstrably needs it.

Reference: https://developer.gnustep.org/Guides/Setup/Linux/building-linux.html

### 3.3 GUI and display backend

GNUstep GUI is the platform-independent AppKit-style front end. The separate Backend supplies display-specific drawing and event handling.

The current GNUstep GUI documentation describes Cairo, Win32/GDI, experimental Wayland, deprecated Art and deprecated bare Xlib backend paths. For WARENA's X11-first direction:

- Evaluate the Cairo backend first for the X11 desktop path.
- Keep the bare Xlib backend as a compatibility/reference path only; do not silently treat its deprecated status as the preferred new integration.
- Do not adopt the experimental Wayland backend into the X11 profile.
- Keep display server, backend, window manager and desktop environment as separate layers.
- Verify which backend bundle is actually built and selected at runtime; a successful GUI library build alone does not prove a working display backend.

The upstream GUI documentation and Backend source should be checked again at implementation time because backend support and status may change.

References:
- https://github.com/gnustep/libs-gui
- https://github.com/gnustep/libs-back
- https://developer.gnustep.org/APIRefs/Gui/ProgrammingManual/AppKit.html

## 4. Guix package discovery — mandatory first task

**Current result: UNKNOWN.** No authoritative query against the exact WARENA Guix channel set has yet been run. The obsolete `guix-mirror/guix` GitHub repository explicitly says it is an obsolete mirror and redirects development to Codeberg; do not use that mirror as evidence of current package availability.

On a disposable Guix environment, first record the channel provenance:

```sh
guix --version
guix describe --format=channels
```

Then search the selected channel for each component:

```sh
guix search GNUstep
guix search gnustep-make
guix search libobjc2
guix search GNUstep Base
guix search GNUstep GUI
guix search GNUstep Backend
guix search Gershwin
guix search Coin3D
guix search OpenSceneGraph
guix search VulkanSceneGraph
guix search OGRE
guix search Panda3D
guix search VTK
```

For each search result, record the exact package name, version, synopsis, source origin, package module, channel commit and whether the result is in the selected official channel or a user overlay. Then inspect the package definition and dependency closure.

Do not conclude that a package is absent from Guix merely because a guessed package name returns no result. Search by project name, source repository, library name and relevant module; record negative results only after the exact channel and search method are recorded.

### 4.1 Discovery decision table

| Component | Required evidence | Current status |
|---|---|---|
| libobjc2 | Exact Guix package definition or verified absence | UNKNOWN |
| GNUstep Make | Exact Guix package definition or verified absence | UNKNOWN |
| GNUstep Base | Exact Guix package definition or verified absence | UNKNOWN |
| GNUstep GUI | Exact Guix package definition or verified absence | UNKNOWN |
| GNUstep Backend | Exact Guix package definition or verified absence | UNKNOWN |
| Gorm | Exact package definition or verified absence | UNKNOWN |
| libs-xcode / YCode | Exact package definition or verified absence | UNKNOWN |
| Gershwin components | Per-component package definitions or verified absence | UNKNOWN |
| Coin3D / OSG / VSG / OGRE / Panda3D / VTK | Exact package names and channel provenance | UNKNOWN |

A third-party Guix fork, old package index, another distribution's package list or an unpinned channel does not establish availability in WARENA's selected Guix channel.

## 5. Packaging sequence

The intended build order is a dependency sequence, not an assertion that Guix package names or recipes already exist.

| Order | Unit | Build boundary | Exit evidence |
|---:|---|---|---|
| 0 | Compiler/toolchain | Clang/LLVM, linker, CMake, Ninja/Make, pkg-config | Pinned and recorded toolchain |
| 1 | libobjc2 | Modern Objective-C runtime and ABI tests | Runtime tests pass; ABI documented |
| 2 | GNUstep Make | FHS-compatible package layout and GNUstep tools | `gnustep-config` resolves store paths |
| 3 | GNUstep Base | Foundation APIs and upstream tests | Base tests pass; runtime links correctly |
| 4 | GNUstep GUI | AppKit-style GUI library | GUI tests/build pass |
| 5 | GNUstep Backend | Cairo/X11 backend and bundle selection | Native GUI smoke test opens and exits cleanly |
| 6 | Gorm | Interface builder | Opens, saves and reloads a test interface |
| 7 | Developer tools | libs-xcode, YCode and related tools | Builds a small application and launches it |
| 8 | Gershwin components | Workspace, WM, services, preferences, terminal, text editor | Per-component build and session integration |
| 9 | Full desktop profile | Integrated X11 session | Login, launch, logout, restart and recovery tests |

Build each unit in a separate, reviewable package definition or upstream package where available. Keep dependencies explicit. Avoid broad propagated inputs where only build-time linkage is required.

### 5.1 Guix derivation requirements

- Source origin must use a fixed release or commit and a verified content hash.
- Git sources with submodules must pin and fetch them reproducibly.
- No network access during the build.
- No writes outside the build directory or declared outputs.
- No references to `/usr`, `/usr/local`, the host home directory or mutable host configuration in installed artifacts.
- No bundled dependency may be retained where Guix provides a suitable external package, unless the exception is justified and recorded.
- Preserve upstream licence files, source notices and any generated-code licensing.
- Split runtime libraries, development headers and tools only where it improves dependency closure and does not break GNUstep's required runtime environment.
- Test relocation assumptions through Guix store paths, wrappers, resource bundles and Objective-C framework lookup.
- Do not run upstream root-oriented install scripts inside derivations.

### 5.2 Build and lint evidence

For each package that exists in the selected channel:

```sh
guix show PACKAGE
guix lint PACKAGE
guix build --dry-run PACKAGE
guix build --rounds=2 PACKAGE
```

Replace `PACKAGE` only with the exact package name returned by the selected channel. Preserve the command, channel description, derivation path, build logs, result and failure details. If the installed Guix version does not support a flag, record the version and use its documented equivalent; do not silently omit the check.

For a WARENA overlay, use a focused branch and test it with `guix build -L PATH PACKAGE` only after the package definition and module path exist. Do not create a guessed overlay before package discovery and source/dependency inspection are complete.

## 6. Functional qualification

### B1 — GNUstep foundation

Required tests:

1. Build and run a minimal Objective-C Foundation command-line program.
2. Exercise strings, collections, file URLs, property lists, notifications and dates/time zones.
3. Exercise autorelease pools and memory-management paths.
4. Verify Objective-C runtime ABI and exception behavior.
5. Run the upstream Base and runtime test suites.
6. Confirm that installed tools and libraries resolve only declared Guix store inputs.
7. Build a minimal AppKit application with a window, menu, text field, file panel and clean exit.
8. Confirm that the selected Backend bundle is found and loaded.
9. Run under X.Org in an isolated graphical test session.
10. Repeat the tests after a fresh profile/build environment.

### B2 — Gershwin desktop

Test each component before assembling a complete session:

- Workspace/file manager and desktop services;
- window manager and focus policy;
- global menu service;
- Terminal and TextEdit;
- System Preferences and settings panes;
- launch/desktop-entry integration;
- application bundles and resource lookup;
- clipboard, drag/drop and file dialogs;
- fonts, scaling, multi-monitor and input;
- D-Bus and inter-process integration where required;
- keyboard navigation and accessibility;
- logout, restart, crash recovery and return to the fallback session.

Do not assume every GNUstep application uses the same ABI or backend bundle simply because it launches on the same desktop. Record application-specific compatibility findings.

### B3 — Desktop interoperability

On the same X.Org baseline, test representative native GNUstep, GTK and Qt applications. Record window decorations, focus, clipboard, file dialogs, scaling, keyboard shortcuts and drag/drop.

This is interoperability testing, not a requirement to make WARENA's application architecture web-based or to introduce JavaScript.

## 7. Reproducibility and maintenance gates

| Gate | Acceptance criteria |
|---|---|
| B-01 Source provenance | Exact tags/commits, hashes, submodules, signatures and licence review |
| B-02 Channel provenance | Guix version and complete channel revisions captured |
| B-03 Package discovery | Exact package names and module paths recorded; UNKNOWN preserved where unresolved |
| B-04 Dependency closure | No undeclared host dependency or network fetch |
| B-05 ABI coherence | Runtime, compiler and all GNUstep libraries agree on selected ABI |
| B-06 Base functionality | Foundation smoke test and upstream tests pass |
| B-07 GUI functionality | AppKit smoke test and backend load pass under X.Org |
| B-08 Gershwin component build | Every required component builds from pinned sources |
| B-09 Session integration | Login, launch, input, clipboard, dialogs, logout and restart pass |
| B-10 Reproducibility | Independent second build or `--rounds=2` evidence retained |
| B-11 Recovery | Fallback session and rollback path demonstrated |
| B-12 Maintenance | Upstream update procedure, patch inventory and owner recorded |

A build passing once is not proof of reproducibility. A GUI smoke test is not proof of a reliable desktop session. A successful login is not proof of recovery.

## 8. Graphics alternatives: package discovery remains separate

The scene-graph/rendering research dossier identifies Coin3D, OpenSceneGraph, VulkanSceneGraph, OGRE, Panda3D and VTK as workload-specific candidates. None is an automatic dependency of GNUstep or Gershwin.

Do not build all candidates. After package discovery, choose one small evaluation target based on the actual IKAI/GENJE workload. The first test should establish basic scene loading, rendering, input, data export and CPU/GPU behavior; only then expand into performance or XR.

OpenXR and Monado remain a separate native XR API/runtime track. They do not replace a scene graph, rendering engine or application framework.

## 9. Failure and rollback

| Failure | Response |
|---|---|
| Guix package unavailable | Inspect exact source/dependencies; assess upstream package or narrow overlay only after evidence |
| Source hash/signature cannot be verified | Stop; do not substitute an unverified moving branch |
| libobjc2 ABI mismatch | Stop dependent builds; reconcile compiler/runtime/Make ABI pins |
| GNUstep tools leak host paths | Fix derivation phases/wrappers; do not patch the host |
| GUI backend fails to load | Inspect bundle path, X11/Cairo inputs and runtime environment separately |
| Gershwin installer requires root/system writes | Do not run it; package component builds independently |
| GUI session crashes | Preserve logs and return to Window Maker or known-good session |
| Rebuild differs | Preserve both logs, identify nondeterministic inputs and keep reproducibility status failed |
| Recovery path untested | Do not promote the desktop profile |

No package or desktop change should be applied to the reference host without an independent backup, known-good bootable system generation and explicit human review.

## 10. Gate B decision record

| Field | Result |
|---|---|
| Review date | 3 December 2026 |
| Guix version / channels | NOT CAPTURED |
| Package discovery | NOT RUN AGAINST SELECTED CHANNEL |
| GNUstep release baseline | UPSTREAM SOURCE SNAPSHOT RECORDED |
| Source signatures/hashes | NOT VERIFIED FOR A BUILD |
| Package recipes | NOT CREATED |
| Derivation builds | NOT RUN |
| ABI tests | NOT RUN |
| GUI backend tests | NOT RUN |
| Gershwin component builds | NOT RUN |
| Session tests | NOT RUN |
| Recovery tests | NOT RUN |
| Gate B decision | **NOT PASSED — PLAN / SOURCE REVIEW ONLY** |

## 11. Immediate execution order

1. Complete Gate A's read-only host inventory and recovery readiness independently; do not install or repartition as part of Gate B.
2. In a disposable Guix builder, capture `guix --version` and `guix describe --format=channels`.
3. Run package discovery and preserve exact results for GNUstep, libobjc2, Gershwin and the graphics candidates.
4. Inspect each available Guix recipe, source origin, licence, patches, ABI flags and transitive closure.
5. Build the first available foundation component in isolation; do not create overlays for packages that already exist upstream.
6. If a required package is missing, prepare a minimal package proposal with a source hash, licence review, dependency graph and tests.
7. Build libobjc2, GNUstep Make, Base, GUI and Backend in the stated order.
8. Qualify a minimal Foundation and AppKit program.
9. Build Gershwin components individually, then test an integrated X.Org session in a disposable VM.
10. Update the stack register with exact evidence and maturity status. Do not promote any component to LIVE from a successful build alone.

## 12. References

### GNUstep upstream
- https://home.gnustep.org/resources/downloads.html
- https://developer.gnustep.org/Guides/Setup/Linux/building-linux.html
- https://developer.gnustep.org/APIRefs/Make/ReleaseNotes.html
- https://github.com/gnustep/libobjc2
- https://github.com/gnustep/tools-make
- https://github.com/gnustep/libs-base
- https://github.com/gnustep/libs-gui
- https://github.com/gnustep/libs-back
- https://github.com/gnustep/apps-gorm
- https://github.com/gnustep/libs-xcode

### Gershwin upstream
- https://github.com/gershwin-desktop/gershwin-desktop
- https://github.com/gershwin-desktop/gershwin-developer
- https://gershwin-desktop.github.io/docs/developer/architecture.html
- https://gershwin-desktop.github.io/docs/developer/building.html

### Guix
- https://guix.gnu.org/manual/en/
- https://codeberg.org/guix/guix
- https://bordeaux.guix.gnu.org/

### WARENA governing records
- [Technology Constitution](TECHNOLOGY-CONSTITUTION-2026-11-17.md)
- [Desktop architecture](DESKTOP-ARCHITECTURE.md)
- [Stack register](STACK-REGISTER.md)
- [Gate A — Guix Foundation Qualification Plan](WARENA-COMPUTE-GATE-A-GUIX-FOUNDATION-QUALIFICATION-PLAN-2026-12-02.md)
- [NeXTSTEP, GNUstep, DEVA3, GNU/MAVERIK & Native Spatial Computing research](research/WARENA-NEXT-GNUSTEP-DEVA-MAVERIK-DESKTOP-AND-SPATIAL-ARCHITECTURE-RESEARCH-2026-12-03.md)

---

**Status statement:** This is a qualification plan and upstream source review only. No Guix package discovery against the selected WARENA channels, package recipe, build, benchmark, installation, desktop session or host change has been performed. Gate B remains NOT PASSED until evidence is recorded.
