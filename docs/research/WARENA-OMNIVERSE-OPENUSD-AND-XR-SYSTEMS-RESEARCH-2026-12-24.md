# WARENA — Omniverse, OpenUSD and XR Systems Research Addendum

**Date:** 2026-12-24  
**Status:** RESEARCH / ARCHITECTURE ADDENDUM  
**Authority:** WARENA owns systems engineering, graphics/runtime integration, spatial services, packaging and reproducibility. IKAI owns reflective interaction and participant-data semantics. GENJE owns movement, choreography and creative practice. FELOH Corpus owns shared governance and cross-project evidence.  
**Maturity:** Research only. No Omniverse or Isaac Sim installation, source build, Guix package qualification, XR device test, benchmark, procurement or deployment is claimed.

## 1. Purpose and relationship to existing research

This addendum extends, rather than replaces:

- [NeXTSTEP, GNUstep, DEVA3, GNU/MAVERIK and Native Spatial Computing (2026-12-03)](WARENA-NEXT-GNUSTEP-DEVA-MAVERIK-DESKTOP-AND-SPATIAL-ARCHITECTURE-RESEARCH-2026-12-03.md)
- [XR, Spatial Computing and Reflective Spatial Interface Research Update (2026-12-14)](WARENA-XR-SPATIAL-COMPUTING-AND-RSI-UPDATE-2026-12-14.md)
- [Desktop, Spatial Computing, Immersive XR and Opt-in Intelligence Architecture](../SPATIAL-COMPUTING-XR-AI-ARCHITECTURE-2026-11-20.md)
- [IKAI XR Platform and Development Compatibility Matrix](../IKAI-XR-PLATFORM-COMPATIBILITY-MATRIX-2026-11-18.md)

The 14 December report remains the historical evidence snapshot for OpenXR, Monado, GNU/MAVERIK, Godot, Bevy, Blender, Vulkan, glTF and OpenUSD. This addendum adds a current 24 December 2026 examination of NVIDIA Omniverse, Omniverse Spatial, Kit and Isaac Sim, and sharpens the WARENA disposition.

## 2. Terminology correction: DEVA, DEVA3 and GNU/MAVERIK

These names describe related historical work, not one combined package:

- **GNU/MAVERIK** is the GNU-distributed virtual-reality toolkit / microkernel and is the subject of historical source-recovery work. Its archived source is a historical candidate, not a modern supported runtime.
- **DEVA** is the higher-level distributed virtual-environment system discussed in the historical research lineage.
- **DEVA3** is the title/name associated with a 2000 architecture paper describing a later DEVA architecture; it is not a GNU package named “DEVA3 MAVERIK”.
- The GNU archive presence of MAVERIK 6.5 and a detached signature file does not prove signature validity, modern buildability, active maintenance, security, OpenXR support or Guix package availability.

The 3 December dossier remains the detailed historical account and source-recovery plan. Do not rewrite history by treating DEVA3 as a currently maintained engine or MAVERIK as a current production dependency.

Primary historical sources:
- GNU MAVERIK: https://www.gnu.org/software/maverik/
- GNU archive: https://ftp.gnu.org/gnu/maverik/
- MAVERIK 6.5 source: https://ftp.gnu.org/gnu/maverik/maverik-6.5.tar.gz
- DEVA3 architecture paper and references are recorded in the 3 December dossier.

## 3. NVIDIA Omniverse: correct system model

Omniverse should be understood as an ecosystem and application-development platform built around OpenUSD and NVIDIA technologies, not as a single 3D editor, XR runtime, operating system or universally open-source stack.

Separate the following layers:

| Layer / component | Responsibility | WARENA interpretation |
|---|---|---|
| OpenUSD | Composable scene description, references, variants, schemas and asset interchange | High-value open interoperability foundation; evaluate independently |
| Omniverse Kit SDK | Extensible application framework and extension runtime | NVIDIA-specific application platform; optional comparative target |
| RTX / rendering | NVIDIA GPU rendering and related acceleration | Hardware-vendor-specific acceleration |
| PhysX / simulation | Physics and simulation capabilities | Compare with portable physics and robotics alternatives |
| Nucleus / collaboration services | Shared asset and collaboration workflows, depending on product configuration | Do not make a central service authoritative for local work |
| CloudXR / Omniverse Spatial | Remote XR streaming and client tracking/input path | Specialized high-end streaming architecture |
| Isaac Sim | Robotics simulation, testing and synthetic-data framework built on Omniverse libraries | Valuable robotics research comparator; GPU and licence qualification required |
| Isaac Lab | Robot learning and task framework associated with Isaac workflows | Research only; not a general XR runtime |
| NuRec and capture workflows | Reconstruction and scene ingestion capabilities | Evaluate against independent reconstruction pipelines |

**OpenUSD is not synonymous with Omniverse.** WARENA can adopt or exchange USD assets without making Kit, Nucleus, RTX or CloudXR foundational dependencies. Conversely, a component described as open source does not make the entire Omniverse platform, every extension, every asset or every service OSI-free or vendor-independent.

### 3.1 Licensing and freedom

NVIDIA's current Omniverse licensing documentation states that Omniverse is available for development and production without an NVIDIA AI Enterprise subscription, while use remains governed by the NVIDIA Software License Agreement and applicable product-specific terms. Enterprise support is a separate commercial consideration.

Therefore record separate questions for each component:
1. Is its source available?
2. What exact licence applies to source and binaries?
3. Can it be modified and redistributed?
4. Are assets, models, extensions and connectors separately licensed?
5. Does the workflow require NVIDIA hardware, drivers, services or accounts?
6. Can the project be built, run, archived and recovered without NVIDIA infrastructure?

Do not label the entire Omniverse ecosystem “free software” merely because selected libraries are open source or the platform can be used without an enterprise subscription.

## 4. Omniverse Spatial and CloudXR: documented architecture

NVIDIA's current Omniverse Spatial documentation describes streaming USD scenes from a Kit application to XR headsets and tablets. The server renders stereo frames using RTX; the client sends head and hand tracking data back; application messages can use bidirectional data channels.

The documented client families include Apple Vision Pro, iPad, Meta Quest 2/3/3S, Pico 4 Ultra and desktop browsers. Tethered OpenXR devices are also described for non-streaming use cases.

The documentation distinguishes two CloudXR 6 paths:
- **Native:** Apple Vision Pro and iPad clients.
- **WebRTC:** Meta Quest, Pico and desktop-browser clients.

This is a server-rendered streaming architecture, not a local-first headset runtime. Browser clients in this particular NVIDIA transport path do not change WARENA/IKAI's native-first application policy.

### 4.1 Resource and network implications

The current Spatial prerequisites documentation (for Spatial Extensions, Kit 109.0.3+ and CloudXR 6) specifies, among other requirements:

- Server operating systems: Windows 10/11 or Ubuntu 22.04/24.04.
- NVIDIA RTX 6000 Ada or equivalent server GPU; the documentation specifies three hardware encoders and AV1 support for an equivalent.
- Minimum 64 GB RAM; 512 GB NVMe storage.
- NVIDIA driver 565.x or later in the listed baseline.
- Kit SDK 109.0.3 or newer.
- Recommended 200 Mbps network bandwidth, 100 Mbps minimum.
- Wi-Fi 6 at 5 or 6 GHz, with the server wired to the router and clients on the same subnet for local development.
- Recommended network latency below 20 ms; below 40 ms required in the documented setup.

These are product-specific published prerequisites, not generic XR minimums and not WARENA benchmarks. Recheck the live documentation before any future experiment because supported versions and requirements can change.

### 4.2 Consequence for WARENA

Omniverse Spatial is useful as a high-end reference for remote industrial visualization and collaborative USD review. It is a poor default foundation for IKAI or a general WARENA spatial stack because it introduces a high-cost RTX server, proprietary driver and platform dependencies, network latency, a client/server operational burden and a vendor-specific streaming path.

It may be tested as an optional edge/server service if a demonstrated use case justifies the infrastructure. The local physical mirror and local interaction path must remain functional without it.

## 5. Kit and Isaac Sim current evidence

The NVIDIA developer documentation lists Kit 110.4.2 release notes dated December 2026. The 110.4 feature branch (October 2026) highlights point-cloud streaming, generative and CUDA meshing, virtual-factory integration, video textures and expanded USD/material workflows. The 110.4.2 notes include further rendering and Fabric scene-delegate fixes.

The Isaac Sim documentation lists 6.3.0 with Kit SDK 110.4.2 and updated simulation components, including PhysX, Newton and Warp. It documents Ubuntu 26.04 support in that release. Isaac Sim is described as an open-source reference framework built on Omniverse libraries for robotics simulation, testing and synthetic data generation. Its own assets and client components may have distinct licensing terms.

**Evidence boundary:** release-note existence establishes upstream publication, not WARENA installation, compatibility, package availability or successful execution. Isaac Sim's “open source” description must be reconciled with exact repository and component licences before redistribution or adoption.

## 6. Alternatives and complementary projects

Choose by responsibility; do not compare unlike categories as if they were interchangeable.

| Requirement | Primary candidates to evaluate | Role / distinction |
|---|---|---|
| Portable scene interchange | OpenUSD, glTF | USD for composable, complex scenes; glTF for efficient runtime asset delivery |
| 3D authoring and animation | Blender | Authoring, procedural geometry, animation, rendering and reconstruction workflows |
| Interactive real-time application | Godot, Bevy | Application engines; evaluate native XR and renderer support separately |
| Linux XR runtime | Monado | OpenXR runtime candidate; device and extension support must be qualified |
| XR API | OpenXR | Application/runtime interoperability interface, not an engine or compositor by itself |
| Graphics and compute | Vulkan, OpenGL | Hardware/driver APIs; capability must be enumerated on the target |
| Scene graph / rendering framework | OpenSceneGraph, VulkanSceneGraph, OGRE, Panda3D, Coin3D | Different rendering and scene-management approaches; workload-specific comparison required |
| Scientific visualization | VTK | Scientific and spatial data visualization |
| Spatial data processing | Open3D, PCL | Point clouds, geometry processing and registration |
| Visual mapping / SLAM | RTAB-Map, ORB-SLAM3 | Localisation and mapping; separate from scene description and rendering |
| Robotics simulation | Gazebo, MuJoCo, Webots, Isaac Sim | Compare physics, sensors, ROS 2 integration, reproducibility and hardware requirements |
| Physics libraries | Bullet, MuJoCo, PhysX | Distinct simulation APIs and licensing/performance profiles |
| Motion capture / movement | MediaPipe, OpenCV, OpenPose and dedicated optical/IMU systems | Capture and pose estimation; not Laban analysis or cultural interpretation |

The existing WARENA XR report's proposed lightweight/native baseline remains: OpenXR + Monado for runtime investigation, Blender for content creation, Godot/Bevy as separate engine candidates, OpenUSD and glTF for different interchange needs, and independently qualified SLAM and spatial-data services.

## 7. WARENA disposition

| Component | Disposition | Gate |
|---|---|---|
| OpenUSD | PRIORITY INTEROPERABILITY RESEARCH | Licence, build, file round-trip, asset portability and Guix feasibility |
| glTF | PRIORITY LIGHTWEIGHT ASSET INTERCHANGE | Validate export/import and runtime workload |
| Blender | CONTENT PIPELINE CANDIDATE | Guix package, graphics backend, file formats and workload tests |
| OpenXR | PRIMARY XR API TO INVESTIGATE | Exact specification, loader, extensions and application tests |
| Monado | PRIMARY GNU/Linux RUNTIME CANDIDATE | Device, driver, Vulkan, extension and compositor qualification |
| Godot | SECONDARY INTERACTIVE ENGINE CANDIDATE | Native OpenXR workflow, export, packaging and performance tests |
| Bevy | COMPARATIVE ENGINE CANDIDATE | Rust dependency reproducibility, rendering and XR maturity |
| Open3D / RTAB-Map | SPATIAL PERCEPTION CANDIDATES | Dataset-based accuracy, CPU/GPU, latency and repeatability |
| NVIDIA Omniverse Kit | OPTIONAL COMPARATIVE PLATFORM | Licence, RTX dependency, Ubuntu/Guix boundary and source/build audit |
| Omniverse Spatial / CloudXR | SPECIALIZED HIGH-END STREAMING EXPERIMENT | RTX server, supported headset, network and end-to-end latency |
| Isaac Sim / Isaac Lab | ROBOTICS RESEARCH COMPARATORS | Exact licensing, hardware, ROS 2, physics and reproducibility |
| GNU/MAVERIK 6.5 | HISTORICAL SOURCE-RECOVERY ONLY | Signature/key verification, archive audit, historical build and architecture study |
| DEVA3 | HISTORICAL ARCHITECTURE REFERENCE | Paper/source verification; no package or implementation claim |

No candidate above is approved for deployment by this addendum.

## 8. Evaluation protocol and next gates

1. **Source and licence audit:** pin exact source/tag/revision; record licence for code, binaries, assets, models, extensions and client applications.
2. **Interoperability test:** author a small synthetic scene; round-trip through USD and glTF where applicable; record semantic and material losses.
3. **Native XR baseline:** build the smallest native OpenXR test separately from any engine; enumerate loader, runtime and extension support.
4. **Linux runtime qualification:** test Monado with an exact device, firmware, kernel, Mesa/NVIDIA driver, Vulkan stack and controller configuration.
5. **Engine comparison:** run the same deterministic scene and interaction workload in Godot and Bevy; publish source, build environment, logs and measurements.
6. **Spatial perception test:** use public or synthetic datasets first; record tracking drift, mapping error, latency, CPU/GPU, memory and failure/recovery behaviour.
7. **Omniverse comparison:** only if an appropriate RTX workstation is available, run the documented USD viewer/SimulatedXR path before procuring a headset. Compare server-rendered streaming with local rendering using the same scene.
8. **Guix feasibility:** inspect existing package definitions and dependency closures; record unavailable proprietary drivers/firmware separately. Do not equate an upstream Linux binary with a reproducible Guix build.
9. **IKAI/GENJE governance:** keep sensor capture opt-in, raw streams ephemeral by default, movement interpretation human-directed, and cultural records subject to consent, provenance and attribution.

### Acceptance evidence

Every experiment must record: date; exact upstream revision; source URL and licence; Guix channel/commit if relevant; host CPU/GPU; kernel; driver and firmware; device; build flags; dependency closure; test dataset; protocol; raw logs; measurements; failures; and recovery procedure.

No performance numbers or device-compatibility claims are valid without this record.

## 9. Primary sources

- NVIDIA Omniverse Spatial overview: https://docs.omniverse.nvidia.com/xr/omniverse-spatial-docs/latest/index.html
- Omniverse Spatial prerequisites: https://docs.omniverse.nvidia.com/xr/omniverse-spatial-docs/latest/prerequisites.html
- Omniverse Spatial quick start: https://docs.omniverse.nvidia.com/xr/omniverse-spatial-docs/latest/quickstart.html
- NVIDIA Kit release notes: https://docs.omniverse.nvidia.com/dev-guide/latest/release-notes.html
- Kit 110.4.2 release notes: https://docs.omniverse.nvidia.com/dev-guide/latest/release-notes/110_4_2.html
- Isaac Sim: https://developer.nvidia.com/isaac/sim
- Isaac Sim release notes: https://docs.isaacsim.omniverse.nvidia.com/latest/overview/release_notes.html
- Isaac Sim reference architecture: https://docs.isaacsim.omniverse.nvidia.com/latest/introduction/reference_architecture.html
- Omniverse licensing: https://docs.omniverse.nvidia.com/dev-overview/latest/common/NVIDIA_Omniverse_License_Agreement.html
- Khronos OpenXR: https://www.khronos.org/openxr/
- Monado: https://monado.freedesktop.org/
- OpenUSD: https://openusd.org/
- Blender: https://www.blender.org/
- Godot: https://godotengine.org/
- Bevy: https://bevy.org/
- Open3D: https://www.open3d.org/
- RTAB-Map: https://github.com/introlab/rtabmap
- GNU MAVERIK archive: https://ftp.gnu.org/gnu/maverik/

---

**Decision summary:** Keep the WARENA foundation portable and standards-led. Treat OpenUSD as an independent interoperability candidate; OpenXR/Monado as the native XR path to qualify; Blender as the content pipeline; and Godot/Bevy as competing application-engine candidates. Treat Omniverse, CloudXR and Isaac as optional NVIDIA-specific research and integration targets, not foundational dependencies. Preserve DEVA3/MAVERIK as historical architecture and source-recovery work.


## 10. Current upstream delta — 24 December 2026

This dated supplement adds post-14-December upstream evidence to the existing XR research record. It does not replace the 14 December compatibility matrix or imply WARENA device qualification.

### 10.1 OpenXR 1.1.65 and spatial containers

The Khronos OpenXR-Docs release and changelog identify specification 1.1.65 dated 16 October 2026. The release records additional ratified extensions for runtime-to-application swapchain-style data flow, multi-vendor spatial entities and a standardised permission string for detailed hand-tracking data. The 1.1.63 changelog (1 September 2026) records `XR_EXT_spatial_container` and `XR_EXT_spatial_container_self_rendering`, supporting bounded and immersive application containers, multiple simultaneous applications and runtime-controlled container placement. These are specification-level facts; runtime and device implementation must be checked independently.

Sources: https://github.com/KhronosGroup/OpenXR-Docs/releases ; https://github.com/KhronosGroup/OpenXR-Docs/blob/main/CHANGELOG.Docs.md ; https://www.khronos.org/blog/openxr-spatial-containers

### 10.2 Monado development state

The Monado generated changelog identifies a vNEXT entry dated 22 December 2026. Notable changes include device-role reassignment through environment variables, improvements to hand-mask handling, and CMake support for building installable OpenXR runtime libraries from derived runtimes. This is development-branch evidence, not a stable release declaration, conformance result or WARENA build. The exact commit and target hardware must be pinned for any test.

Source: https://monado.pages.freedesktop.org/monado/_c_h_a_n_g_e_l_o_g.html

### 10.3 Runtime conformance boundary

The Khronos runtime extension inventory lists Monado Desktop/Embedded Linux and distinguishes its extension list from the conformance note: only the Simulated Device on Monado Linux is identified as officially conformant in the reviewed inventory snapshot. A runtime's listed extension support does not certify every physical device/driver combination. Derived runtimes must follow the conformance process for their own devices.

Source: https://github.khronos.org/OpenXR-Inventory/runtime_extension_support.html

### 10.4 NVIDIA Kit and Isaac Sim

The current NVIDIA Kit release notes identify Kit 110.4, dated October 2026, with point-cloud streaming, virtual-factory workflows, generative/CUDA meshing, video textures and USD/material improvements. Isaac Sim 6.3.0 release notes identify Kit SDK 110.4.2 and document Ubuntu 24.04/26.04 and Windows 11 x86-64 support; the same notes describe specific ARM64 support on NVIDIA DGX Spark. These facts do not establish Guix packaging, compatibility with WARENA hardware or licence suitability. Isaac Sim's assets and client components may have distinct terms.

Sources: https://docs.omniverse.nvidia.com/dev-guide/latest/release-notes.html ; https://docs.isaacsim.omniverse.nvidia.com/latest/overview/release_notes.html

### 10.5 Omniverse Spatial prerequisites

The Omniverse Spatial documentation describes a server-rendered RTX/CloudXR path, with head and hand tracking returned from clients. Its documented requirements include an RTX 6000 Ada-class server or equivalent, substantial memory/storage, a wired server and high-bandwidth low-latency local network. These are product-specific requirements, not generic XR minimums. This reinforces the disposition of Spatial/CloudXR as an optional high-end streaming comparator rather than WARENA's local-first baseline.

Source: https://docs.omniverse.nvidia.com/xr/omniverse-spatial-docs/index.html

### 10.6 Godot renderer guidance

The current Godot XR setup documentation recommends the Mobile renderer for desktop VR and standalone headsets such as Meta Quest 3, while noting that Forward+ is less optimised for XR in the documented workflow. Treat this as engine guidance to verify against the exact Godot version, target GPU and runtime; it is not a universal benchmark or a WARENA engine selection.

Source: https://github.com/godotengine/godot-docs/blob/master/tutorials/xr/setting_up_xr.rst

### 10.7 Programme-level consequence

The new evidence strengthens the case for a layered, standards-led architecture but does not change the adoption status: OpenXR and Monado remain qualification candidates; OpenUSD and glTF remain complementary data formats; Omniverse/Isaac remain optional NVIDIA-specific comparators. The primary applied workload remains movement-centred spatial computing. Start with the non-headset, local-first Movement Record Workbench before any headset, cloud-streaming or participant-sensing experiment. See [WARENA-XR-01 master programme](WARENA-XR-01-EXTENDED-REALITY-AND-SPATIAL-COMPUTING-MASTER-PROGRAMME-2026-12-24.md).
