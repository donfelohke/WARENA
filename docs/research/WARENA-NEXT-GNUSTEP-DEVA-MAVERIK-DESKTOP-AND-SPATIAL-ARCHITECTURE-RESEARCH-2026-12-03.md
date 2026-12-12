# WARENA Research Dossier

## NeXTSTEP, GNUstep, Gershwin, DEVA3, GNU/MAVERIK and Native Spatial Computing

**Research baseline:** 3 December 2026  
**Status:** RESEARCH / ARCHITECTURE EVALUATION — NOT AN IMPLEMENTATION, PACKAGE QUALIFICATION OR DEPLOYMENT  
**Scope:** NeXT-derived native desktop architecture, GNUstep ecosystem, distributed virtual environments, 3D scene/rendering toolkits and WARENA/IKAI/GENJE integration boundaries.

> **Evidence discipline:** Historical publications and archived source releases establish what these systems were designed to do. They do not establish present-day maintenance, security, hardware compatibility, Guix packaging, or production readiness. Every WARENA adoption decision remains subject to source inspection, licence review, build qualification and workload-specific tests.

## 1. Executive findings

This research connects two related but distinct lineages:

1. **NeXTSTEP → OpenStep → GNUstep / Cocoa:** native application frameworks, object-oriented APIs, bundles, visual interface construction and a coherent workstation experience.
2. **GNU/MAVERIK + DEVA / DEVA3:** a virtual-reality microkernel for graphics, spatial management and interaction, paired with a higher-level distributed environment for multi-user, multi-application and persistent virtual worlds.

The second lineage is particularly relevant to IKAI and GENJE. GNU/MAVERIK is not a desktop window manager and DEVA3 is not a GNU package. **GNU/MAVERIK is the GNU-distributed VR toolkit; DEVA is the higher-level distributed virtual-environment system; DEVA3 is the title of a 2000 architecture paper describing a later DEVA architecture.**

### Principal recommendations

- Retain GNUstep as a native application-framework candidate, not as a complete desktop environment.
- Evaluate Gershwin as the integrated GNUstep/X11 desktop reference, but do not import its system installer directly into Guix.
- Treat DocWM and Nu-Gap's independent-window desktop work as interface-composition research.
- Preserve DEVA/MAVERIK as historical architecture references; do not adopt MAVERIK 6.5 as a production dependency without a modern compatibility and security audit.
- Evaluate modern scene-graph/rendering libraries by workload: Coin3D, OpenSceneGraph, VulkanSceneGraph, OGRE, Panda3D and VTK solve different problems.
- Keep OpenXR/Monado in the XR runtime/API category; they do not replace a scene graph or 3D engine.
- For WARENA, integrate mature components behind explicit interfaces. Do not create a new all-in-one 3D engine or distributed virtual-world runtime unless a demonstrated gap requires it.

## 2. Historical architecture: NeXTSTEP and GNUstep

### 2.1 What NeXT contributed

NeXTSTEP combined a UNIX foundation with a distinctive application framework and desktop model. Important ideas include:

- Objective-C and reusable object-oriented frameworks.
- AppKit/OpenStep-style application APIs.
- Application bundles and a consistent application lifecycle.
- Workspace as a coherent file/application environment.
- Visual interface construction through Interface Builder.
- Display PostScript as a historical graphics architecture.
- Integrated developer tools and a coherent user experience.

The lasting lesson is the separation of application logic, reusable frameworks, desktop services and the operating-system substrate. Display PostScript is a historical reference, not a recommendation to reproduce it as WARENA's renderer.

### 2.2 GNUstep's scope

GNUstep is an open-source implementation of OpenStep/Cocoa-style APIs. Its core is modular:

| Component | Responsibility | WARENA assessment |
|---|---|---|
| libobjc2 | Objective-C runtime and ABI support | Evaluate as GNUstep's modern runtime |
| GNUstep Base | Non-graphical Foundation-style APIs | Candidate native application foundation |
| GNUstep GUI | AppKit-style GUI classes | Candidate native GUI framework |
| GNUstep Backend | Platform-dependent graphics/event integration | Important display integration boundary |
| GNUstep Make | Build and packaging infrastructure | Must be integrated with Guix packaging |
| Gorm | Visual interface construction | Evaluate; do not assume every project needs nibs |
| YCode / libs-xcode | IDE and Xcode-project tooling | Evaluate as a developer workflow |
| GWorkspace / Nu-Gap Finder | Workspace and file-management work | Inspect separately from framework APIs |

GNUstep Base includes general-purpose objects, streams, notifications, distributed-object messaging and event-loop facilities. GNUstep GUI provides windows, controls, events, colors, fonts, pasteboards and images. The inspected project READMEs describe the library portions as LGPL-covered and identify GPL-covered tool/documentation areas; actual files and bundled dependencies must be checked individually.

Primary sources:
- [GNUstep project](https://www.gnustep.org/)
- [GNUstep Base source](https://github.com/gnustep/libs-base)
- [GNUstep GUI source](https://github.com/gnustep/libs-gui)
- [GNUstep Objective-C runtime](https://github.com/gnustep/libobjc2)
- [GNUstep Make](https://github.com/gnustep/tools-make)
- [Gorm](https://github.com/gnustep/apps-gorm)

### 2.3 GNUstep activity snapshot

The live GitHub histories inspected on 3 December 2026 show active maintenance in the core repositories:

- GNUstep GUI commits were present on 2 December 2026.
- libobjc2 commits were present on 2 December 2026, including Windows ARM64 CI work.
- GNUstep Base commits were present on 1 December 2026, including packaging and runtime fixes.

This is evidence of current source activity, not proof of release quality or WARENA compatibility. Track upstream default branches and tagged releases separately; do not build a long-lived WARENA package from an unpinned moving branch.

## 3. Gershwin and the integrated desktop

Gershwin is an integrated desktop environment built around GNUstep. Its upstream documentation describes Workspace, Terminal, TextEdit, System Preferences, an X11 window manager for X11 applications and a global-menu service for GNUstep/X11 applications.

The project advertises live images for FreeBSD, NextBSD, Debian, Devuan and Arch Linux, with release-candidate and development channels. Its developer installer documentation additionally lists OpenBSD, Artix, Ubuntu and Void as supported build targets. These are upstream claims and target lists, not WARENA qualification results.

### 3.1 Build and packaging findings

The documented build workflow uses a central developer checkout and a set of component repositories. Build targets include core libraries, Workspace, Window Manager, system components, System Preferences, Terminal and TextEdit.

Important engineering details:

- Core libraries are built before desktop components.
- Upstream library revisions are pinned by default because local patches target known upstream commits.
- Gershwin's own repositories track their selected branches.
- The build supports a `PINNED=0` path for testing against upstream HEADs.
- A `BRANCH` override supports coordinated development-branch testing.
- The current developer installation path requires root privileges and installs into a system domain under `/System`.
- Runtime requirements include X.Org or XLibre and component-specific dependency manifests.

### 3.2 WARENA packaging recommendation

Do not execute Gershwin's root-oriented `make install` workflow as a Guix package build phase. It is designed for its own system-domain installation model, not Guix's isolated, immutable store model.

Instead:

1. Use the upstream checkout/pin manifest to understand the source graph.
2. Identify each component's source repository, licence, patch set and exact revision.
3. Package core libraries independently.
4. Package Workspace, window manager and system components as separate outputs where practical.
5. Replace hard-coded system paths through supported configure/build options or narrowly scoped, reviewable patches.
6. Keep application data, user preferences and mutable state outside the store.
7. Test a disposable profile or VM before any host integration.
8. Record all patches and upstream commits; submit generic fixes upstream where appropriate.

**Current status:** research only. No Gershwin build, Guix package, VM boot or workstation session was executed in this audit.

Primary sources:
- [Gershwin Desktop](https://github.com/gershwin-desktop/gershwin-desktop)
- [Gershwin architecture](https://gershwin-desktop.github.io/docs/developer/architecture.html)
- [Gershwin build guide](https://gershwin-desktop.github.io/docs/developer/building.html)
- [Gershwin developer build workflow](https://github.com/gershwin-desktop/gershwin-developer)

## 4. Nu-Gap: applications and composable desktop objects

Nu-Gap (New GNUstep Application Project) is an application and library ecosystem, not a replacement for GNUstep itself.

The repositories inspected include:

- [StepDown](https://github.com/nu-gap/stepdown) — native GNUstep/Cocoa Markdown editor/viewer.
- [Prompt](https://github.com/nu-gap/apps-prompt) — Objective-C VT100/VT220 terminal with POSIX PTY I/O.
- [Finder / FileViewer](https://github.com/nu-gap/Finder) — native file manager and desktop-icon implementation.
- [Resound](https://github.com/nu-gap/apps-resound) — audio application preservation/porting.
- [Nu-Gap organization](https://github.com/nu-gap)

### 4.1 Repository and README observations

**StepDown**
- Uses GNUstep/AppKit and Objective-C.
- Renders Markdown with NSAttributedString rather than WebKit.
- Supports native document editing, printing, links and image loading.
- Has a GNUstep Make build path and test programs for document layout and image loading.
- Uses libcurl for remote image retrieval; WARENA should make remote fetching explicit and optional if adopting it in an offline-first profile.

**Prompt**
- Uses POSIX PTYs and asynchronous nonblocking I/O.
- Documents optional XComposite/XRender use for wallpaper/window sampling.
- Includes tests and offline help.
- Its X11 transparency feature is optional and should not be confused with a general compositor.

**Finder / FileViewer**
- Implements desktop icons as independent borderless windows.
- Documents window levels, alpha-derived X11 shapes, desktop icon positioning and drag/drop.
- This provides a concrete, inspectable reference for independent-window desktop composition.
- The current implementation should be tested for focus, accessibility, multi-monitor layout, restart persistence and behavior under different window managers.

### 4.2 WARENA assessment

Nu-Gap is a useful source of native application patterns and a practical upstream contribution surface. Prefer evaluating its applications individually instead of adopting the whole organization as a single dependency.

For every application, record:
- repository and commit;
- licence and third-party source notices;
- GNUstep version/runtime assumptions;
- build/test instructions;
- GUI backend assumptions;
- external process and network access;
- persistence and configuration locations;
- accessibility and localization status;
- packaging status and unresolved issues.

## 5. DEVA and DEVA3: the distributed virtual-environment architecture

### 5.1 Terminology correction

The names refer to related but distinct artefacts:

- **DEVA**: a distributed virtual-reality operating environment/system developed by the University of Manchester Advanced Interfaces Group.
- **DEVA3**: the title of the paper “DEVA3: Architecture for a Large-Scale Distributed Virtual Reality System”, presented at ACM VRST 2000.
- **GNU/MAVERIK**: the GNU-distributed VR microkernel/toolkit used by DEVA for rendering and spatial management.

DEVA3 is not a GNU package and should not be listed as a separate modern software package without new evidence.

### 5.2 DEVA's responsibilities

The historical DEVA work addressed large virtual environments with:

- many objects and complex object behavior;
- many geographically distributed users;
- multiple co-existing virtual environments;
- multiple applications interacting with shared environments;
- distribution of user actions and object behavior;
- persistent and concurrent environments.

The architecture separated the distributed world model and execution/distribution services from rendering and spatial-management facilities supplied by MAVERIK.

Historical descriptions present DEVA as logically client/server, with a world-server role and mirrored entity representations in clients. The implementation could dynamically delegate control to suitable parts of the system to improve perceptual and causal coherence.

### 5.3 DEVA3 and subjectivity

The DEVA3 paper describes the use of **subjectivity** to address synchronization limitations in geographically distributed virtual environments. The general idea is that not every participant needs an identical, globally synchronized representation of every event at every instant. The system can reason about the participant's perspective, relevance and the effects that must be coordinated.

This is a historical design concept, not a ready-made modern consistency algorithm. A WARENA implementation would need to define:
- authoritative state and ownership;
- what is global, local, private or participant-relative;
- event ordering and causal dependencies;
- relevance/interest filtering;
- conflict resolution and reconciliation;
- behavior under partitions, latency and reconnects;
- persistence and auditability;
- privacy and consent boundaries.

### 5.4 What WARENA should reuse conceptually

The most valuable DEVA lessons are architectural separation and explicit responsibility boundaries:

1. The world model is not the renderer.
2. Rendering is not the distribution system.
3. Application behavior is not the same as spatial geometry.
4. A participant's view is not necessarily the canonical shared state.
5. Distribution and execution should be explicit subsystems.
6. A stable operating system should provide ordinary process, memory, file and device services; a domain-specific runtime should not recreate them without cause.

This is directly aligned with WARENA's “Do Not Recreate Wheels” policy.

Primary historical references:
- [DEVA3: architecture for a large-scale distributed virtual reality system (VRST 2000)](https://doi.org/10.1145/502393.502397)
- [DEVA3 bibliographic record](https://www.researchgate.net/publication/314720053_DEVA3_architecture_for_a_large-scale_distributed_virtual_reality_system)
- [DEVA: a coherent operating environment for large-scale virtual reality applications (1997)](https://research.manchester.ac.uk/en/publications/deva-a-coherent-operating-environment-for-large-scale-virtual-rea/)
- [The Electronic Landscape in Practice — DEVA architecture chapter](https://citeseerx.ist.psu.edu/document?doi=975bf76bf9d0615716c9d3fed8d5760a428ef21d&repid=rep1&type=pdf)
- [Subjectivity and the Relaxing of Synchronization in Networked Virtual Environments](https://www.adrianwest.org/refs/r?cats=ajw_auth)

## 6. GNU/MAVERIK: historical toolkit assessment

### 6.1 What it was

GNU/MAVERIK is a 3D virtual-environment and VR application-development toolkit. It was not an end-user application, desktop shell or complete distributed VR operating environment.

The 2001 architecture paper describes it as a microkernel using callbacks and an object-oriented framework of classes, objects and methods. A notable design feature is that MAVERIK did not force every application into one universal internal representation of the virtual environment. It allowed application-specific data structures and semantics to inform rendering and interaction.

The toolkit provided or supported:
- rendering of different object types;
- spatial management and visibility/culling operations;
- navigation and interaction;
- integration with application data structures;
- custom rendering and interaction callbacks;
- OpenGL/Mesa rendering;
- support for different input devices and display configurations, including stereo.

This flexibility is more important than the old rendering API: MAVERIK attempted to integrate with an application's own model instead of requiring every application to convert its data into one rigid scene representation.

### 6.2 Source and age

The GNU archive contains releases through **MAVERIK 6.5**, dated 15 March 2013. The archive also contains separate demonstration archives. An inspected archive index lists source files for OpenGL, X11 and Qt-related graphics integration, an installation guide, FAQ, README and manuals.

The 2013 release date is the last release located in the inspected GNU archive; it is not proof that no later private or unofficial fork exists.

### 6.3 Current suitability

**Recommendation: HISTORICAL / RESEARCH ONLY.**

Before even attempting a build:
- inspect the complete source and build scripts;
- establish the exact GPL version and notices;
- identify bundled binaries and demo assets;
- inspect old OpenGL, X11 and Qt interfaces;
- check memory safety and integer/geometry handling;
- identify unmaintained dependencies and unsafe file parsers;
- build in a disposable, network-restricted environment;
- run the historical demos and tests, if possible;
- record compiler, library and platform constraints.

Do not expose the old toolkit to untrusted model, scene, network or media input without a modern security review.

Primary sources:
- [GNU MAVERIK project](https://www.gnu.org/software/maverik/)
- [GNU MAVERIK archive](https://ftp.gnu.org/gnu/maverik/)
- [MAVERIK 6.5 source archive index and file inventory](https://fossies.org/linux/misc/old/maverik-6.5.tar.gz/index_t.html)
- [GNU/MAVERIK: a micro-kernel for large-scale virtual environments (2001)](https://doi.org/10.1162/105474601750182298)
- [MAVERIK: A Virtual Reality System for Research and Teaching](https://diglib.eg.org/items/08ded232-2532-4fa8-b951-9bd19cc96d4c)
- [GNU Maverik — Linux Journal (2000)](https://www.linuxjournal.com/article/4035)

## 7. Modern alternatives and complementary projects

There is no single direct replacement for MAVERIK or DEVA. The alternatives below occupy different layers. Selection must begin with the workload.

| Project | Main abstraction | Strong fit | Important limitation / boundary |
|---|---|---|---|
| [Coin3D](https://github.com/coin3d/coin) | Open Inventor-compatible retained-mode scene graph | Engineering/scientific 3D visualization; classic scene-graph model | Not a distributed-world runtime or full VR platform |
| [OpenSceneGraph](https://github.com/openscenegraph/OpenSceneGraph) | Mature C++ scene graph and rendering toolkit | Simulation, large scenes, paging, VR and visualization | OpenGL-era architecture; upstream points to VulkanSceneGraph for new Vulkan work |
| [VulkanSceneGraph](https://github.com/vsg-dev/VulkanSceneGraph) | C++17 scene graph over Vulkan | Modern high-performance scene rendering, large datasets, Vulkan compute/graphics | Vulkan hardware/driver/toolchain requirements; not a full application/VR system |
| [OGRE](https://github.com/OGRECave/ogre) | Modular object-oriented rendering engine | Custom applications needing a rendering backend and flexible scene/rendering pipeline | Intentionally not a complete game/VR stack; physics, audio, networking and application logic are separate |
| [Panda3D](https://github.com/panda3d/panda3d) | C++ engine with Python bindings | Complete interactive 3D applications, simulation and rapid prototyping | Python is a major first-class workflow; assess fit with WARENA's preferred language boundaries |
| [VTK](https://github.com/Kitware/VTK) | Scientific visualization and data-processing toolkit | Scientific/medical data, geometry, volume and image visualization | Not a general-purpose virtual-world or desktop scene manager |
| [Godot](https://github.com/godotengine/godot) | Full application/game engine | Interactive 2D/3D creative tools, scenes, animation and prototyping | Larger integrated engine; evaluate runtime, scripting and distribution costs against a library-first approach |
| [OpenXR](https://www.khronos.org/openxr/) + [Monado](https://monado.freedesktop.org/) | XR API standard + Linux runtime | Device/runtime interoperability for head-mounted XR | Not a scene graph, physics engine or application framework |

### 7.1 Coin3D — closest retained-mode scene-graph reference

Coin3D is an open-source implementation of the Open Inventor API. It uses a retained-mode scene graph and has a long history in scientific and engineering visualization.

It is useful when WARENA needs:
- hierarchical scene representation;
- reusable 3D nodes and transformations;
- geometry, materials and interaction;
- a C++ library rather than a complete engine.

It is not a replacement for DEVA's distribution, execution or multi-user world-management services.

### 7.2 OpenSceneGraph and VulkanSceneGraph

OpenSceneGraph remains a mature, high-performance C++ toolkit for visualization, simulation, games and VR. Its own project website identifies version 3.6.5 as the current stable release and points users toward VulkanSceneGraph as the successor for modern Vulkan work.

VulkanSceneGraph is a modern C++17 scene graph over Vulkan. Its ecosystem includes vsgXchange for data import/export, examples, Qt integration, ImGui integration, point-cloud support and osg2vsg interoperability.

**Recommendation:** Evaluate VSG for new high-performance Vulkan scene rendering. Retain OSG where existing applications, data loaders or OpenGL-era integrations justify it. Do not assume VSG is a drop-in replacement for all OSG features.

### 7.3 OGRE

OGRE is a modular rendering engine, not a complete game engine. Its current project describes support for OpenGL, Vulkan and other graphics backends, with scene management, materials, animation, resource loading and rendering abstractions.

Its 14.6.0 release was published in September 2026. The project published a 2026 user survey in November 2026, indicating ongoing project activity.

**Recommendation:** Consider OGRE when WARENA needs a rendering subsystem that should remain independent from application logic and other engine services.

### 7.4 Panda3D

Panda3D is a mature C++ engine with Python bindings. It offers asset pipelines, profiling, scene-graph tools and integrations such as Bullet physics and Assimp.

**Recommendation:** Strong candidate for rapid interactive simulation and creative prototypes where Python is acceptable. Do not make Python the mandatory WARENA system language merely because Panda3D exposes a convenient Python interface.

### 7.5 VTK

VTK is a broad toolkit for scientific visualization, image processing and 3D data analysis. It is more appropriate for scientific, geometric, medical and sensor-data visualization than for a general desktop or multi-user virtual-world runtime.

**Recommendation:** Evaluate for IKAI's scientific/spatial data visualization tasks and WARENA's technical visualization needs, not as a universal XR engine.

## 8. DEVA/MAVERIK lessons translated into a modern architecture

A modern system should not collapse every responsibility into a single 3D engine. A proposed modular architecture is:

```text
WARENA / IKAI / GENJE applications
        |
        +-- Application model and domain semantics
        |
        +-- Interaction and event model
        |
        +-- Spatial model / scene representation
        |
        +-- Rendering backend
        |      +-- Coin3D / OSG / VSG / OGRE / VTK (by workload)
        |
        +-- Input and tracking adapters
        |      +-- native input / camera / tracking / OpenXR runtime
        |
        +-- Persistence and asset management
        |
        +-- Optional distribution and collaboration services
               +-- identity / permissions / synchronization /
                   replication / audit / offline reconciliation
```

### 8.1 Architectural invariants

- A scene graph is not the canonical application database.
- Rendered appearance is not authoritative state.
- Input sensing is not equivalent to identity or permission.
- A shared environment must distinguish canonical state from participant-specific presentation.
- Network synchronization must state its consistency and conflict model.
- Local use must remain useful when remote collaboration is unavailable.
- XR devices and runtimes must be optional capabilities, not desktop boot dependencies.
- Applications must not require cloud services to access or export their own data.

### 8.2 IKAI relevance

IKAI's ReflectiveIO model can use the architecture as a modular spatial pipeline:

- input: camera, depth, motion, touch or other explicitly selected sensors;
- interpretation: geometry, motion and spatial relations;
- representation: local, inspectable data structures;
- output: display, mirror, projection or XR device;
- persistence: user-controlled files and metadata;
- optional collaboration: explicit sharing and synchronization.

No biometric authority, covert capture, appearance scoring or AI inference is implied. Camera sensing remains optional and consent-bound.

### 8.3 GENJE relevance

GENJE can use the same infrastructure for:
- choreography and movement visualization;
- spatial staging and performance blocking;
- interactive installations;
- live audiovisual environments;
- 3D creative tools and performance interfaces.

The creative application should own its artistic and movement semantics. A rendering engine should not dictate the creative model.

## 9. Guix and packaging feasibility

No current official Guix-channel package availability was conclusively established for all candidate projects in this research pass. Do not infer package availability from a GitHub repository, an old Guix fork, or another distribution's package list.

Run the following against the exact Guix revision/channel selected for the WARENA reference system:

```sh
guix search gnustep
guix search coin3d
guix search openscenegraph
guix search vulkan-scene-graph
guix search ogre
guix search panda3d
guix search vtk
guix search godot
guix search maverik
```

For each result, record:
- package name and version;
- source origin, commit/tag and hash;
- licence expression and bundled notices;
- build system and inputs;
- supported architectures;
- tests enabled/disabled;
- patches and upstream status;
- whether the package builds in the selected Guix channel.

For missing packages, prepare a packaging feasibility study before authoring a recipe. Prefer upstream CMake/build support and upstreamable fixes. Avoid bundling libraries or downloading dependencies during the build.

## 10. Repository-level audit findings

### GNUstep core
- Current source activity was visible in Base, GUI and libobjc2 in the 1–2 December 2026 window.
- Base and GUI have distinct LGPL/GPL-covered file areas; review per file and bundled dependencies.
- Runtime ABI choice must be explicit and recorded; do not mix GCC and modern GNUstep ABI assumptions casually.

### Gershwin
- The upstream build orchestrator and developer workflow provide component-level build targets.
- Pinned upstream library revisions are used to keep local patches aligned.
- The developer installer is root-oriented and writes to a system domain; it needs a Guix-native packaging strategy rather than direct execution in a package build.
- The project currently documents X.Org/XLibre runtime requirements; this aligns with WARENA's X11-first research but does not prove compatibility with every XLibre version.

### Nu-Gap
- Recent changes were visible in StepDown, Prompt and Finder during November 2026.
- StepDown's tests include layout and image-loading coverage.
- Prompt documents PTY-based terminal behavior and optional X11 transparency.
- Finder/FileViewer's separate desktop-icon windows are a useful DocWM reference.
- Each repository needs its own licence, dependencies, test and security review.

### DEVA / MAVERIK
- The GNU archive provides a 6.5 source release from March 2013 and separate demos.
- No current upstream maintenance or modern platform support was established.
- DEVA3 is a historical architecture paper, not a current source repository or GNU package.
- Treat source recovery, modern buildability and safe execution as separate gates.

### 3D alternatives
- Coin3D, OSG, VSG, OGRE, Panda3D and VTK are not interchangeable.
- VSG is the most modern Vulkan-native scene-graph candidate in this set.
- OGRE is a rendering-engine candidate where modularity matters.
- Coin3D is relevant for retained-mode Open Inventor compatibility and scientific visualization.
- Panda3D is a more complete interactive engine, with Python as a prominent interface.
- VTK is the strongest fit for scientific/technical data visualization.

## 11. Qualification plan

| Gate | Work | Required evidence |
|---|---|---|
| Q0 — Source provenance | Identify exact source, commit/tag, licence, authors and archive signatures | Source manifest and rights review |
| Q1 — Build feasibility | Build each candidate in a disposable Guix environment | Reproducible command log and build result |
| Q2 — Native integration | Test display/backend, input, windowing and file dialogs | Compatibility matrix |
| Q3 — Rendering | Test scene loading, culling, large models, animation and GPU/CPU fallback | Benchmarks and visual correctness |
| Q4 — Interaction | Test keyboard, pointer, touch, camera and XR device paths | Input latency and failure tests |
| Q5 — Data integrity | Test serialization, export, versioning and recovery | Round-trip and corruption tests |
| Q6 — Distribution | Test latency, partition, reconnect, authority and conflict handling | Network fault-injection report |
| Q7 — Security and privacy | Audit parser exposure, device permissions, remote services and data retention | Threat model and permission matrix |
| Q8 — Adoption decision | Compare evidence with workload and maintenance cost | Dated architecture decision record |

A passing compile is not runtime validation. A working demo is not production readiness. A source archive is not proof of ongoing maintenance.

## 12. Decision register

| Decision | Status | Rationale |
|---|---|---|
| GNUstep as native application framework | EVALUATE / STRONG CANDIDATE | Fits NeXT/OpenStep lineage and native application requirements |
| Gershwin as X11 desktop reference | EVALUATE | Integrated GNUstep desktop; packaging and maintenance must be qualified |
| Nu-Gap as application source pool | EVALUATE | Useful native applications and desktop composition experiments |
| DEVA3 as historical architecture reference | ADOPT AS RESEARCH | Distributed environment, subjectivity and synchronization lessons |
| GNU/MAVERIK as production dependency | NOT APPROVED | Historical release, maintenance and compatibility unknown |
| Coin3D | EVALUATE BY WORKLOAD | Retained-mode scene graph / Open Inventor compatibility |
| OpenSceneGraph | EVALUATE FOR EXISTING WORKLOADS | Mature OpenGL-era scene graph |
| VulkanSceneGraph | PRIORITY EVALUATION FOR VULKAN | Modern Vulkan/C++17 scene graph |
| OGRE | EVALUATE FOR MODULAR RENDERING | Rendering engine rather than complete application stack |
| Panda3D | EVALUATE FOR PROTOTYPING | Complete engine; Python interface is a trade-off |
| VTK | EVALUATE FOR SCIENTIFIC VISUALIZATION | Specialized visualization and data processing |
| OpenXR + Monado | SEPARATE XR TRACK | XR API/runtime; not a rendering engine |

## 13. Immediate next actions

1. Preserve this dossier as a research baseline; do not change the X11-first desktop policy.
2. Inspect the current Guix channel for GNUstep and graphics package availability using the recorded commands.
3. Package and test GNUstep Base/GUI/runtime separately before attempting a full Gershwin desktop.
4. Build Gershwin in a disposable VM using upstream pins; record the exact source revisions.
5. Audit Nu-Gap Finder, Prompt and StepDown individually; do not treat the organization as one release unit.
6. Recover MAVERIK 6.5 and its demos only for archival inspection in an isolated environment; verify archive signatures and licence notices.
7. Build a small, native, offline 3D evaluation harness around one or two candidate libraries, with a documented data model and measurable tests.
8. Keep DEVA's distribution concepts in a separate research track until IKAI/GENJE have a concrete multi-user requirement.

## 14. Research source register

### NeXT / GNUstep / Gershwin
- https://www.gnustep.org/
- https://github.com/gnustep/libs-base
- https://github.com/gnustep/libs-gui
- https://github.com/gnustep/libobjc2
- https://github.com/gnustep/tools-make
- https://github.com/gershwin-desktop/gershwin-desktop
- https://gershwin-desktop.github.io/docs/developer/architecture.html
- https://gershwin-desktop.github.io/docs/developer/building.html

### Nu-Gap
- https://github.com/nu-gap
- https://github.com/nu-gap/stepdown
- https://github.com/nu-gap/apps-prompt
- https://github.com/nu-gap/Finder

### DEVA / DEVA3 / MAVERIK
- https://doi.org/10.1145/502393.502397
- https://research.manchester.ac.uk/en/publications/deva-a-coherent-operating-environment-for-large-scale-virtual-rea/
- https://citeseerx.ist.psu.edu/document?doi=975bf76bf9d0615716c9d3fed8d5760a428ef21d&repid=rep1&type=pdf
- https://www.gnu.org/software/maverik/
- https://ftp.gnu.org/gnu/maverik/
- https://fossies.org/linux/misc/old/maverik-6.5.tar.gz/index_t.html
- https://doi.org/10.1162/105474601750182298
- https://www.linuxjournal.com/article/4035

### Scene graphs / engines / XR
- https://github.com/coin3d/coin
- https://www.coin3d.org/
- https://github.com/openscenegraph/OpenSceneGraph
- https://www.openscenegraph.com/
- https://github.com/vsg-dev/VulkanSceneGraph
- https://vsg-dev.github.io/vsg-dev.io/features/
- https://github.com/OGRECave/ogre
- https://www.ogre3d.org/about/features
- https://github.com/panda3d/panda3d
- https://www.panda3d.org/features/
- https://github.com/Kitware/VTK
- https://www.khronos.org/openxr/
- https://monado.freedesktop.org/

---

**Status statement:** This document records research and upstream inspection only. It does not claim that any candidate has been built, packaged, benchmarked, security-audited, integrated, deployed or independently reproduced on WARENA hardware.
