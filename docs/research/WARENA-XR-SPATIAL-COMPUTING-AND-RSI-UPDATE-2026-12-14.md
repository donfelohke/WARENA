# WARENA — XR, Spatial Computing and Reflective Spatial Interface Research Update

**Date:** 2026-12-14  
**Status:** RESEARCH / ARCHITECTURE UPDATE  
**Authority:** WARENA owns systems engineering, graphics/runtime integration, device abstraction, packaging and reproducibility. IKAI owns reflective interaction and participant-data semantics. GENJE owns movement, choreography and creative practice. FELOH Corpus owns shared governance, evidence and cross-project provenance.  
**Maturity:** Research only. No source archive has been built, no XR device qualified, no performance benchmark run, no Guix package built and no system deployed by this update.

## 1. Executive findings

This update reconciles the existing 20 November spatial/XR architecture and 3 December DEVA3/MAVERIK research with upstream records available on 14 December 2026.

1. **Keep the existing layered architecture.** Desktop, spatial services, XR runtime, graphics API, asset interchange, authoring tools and optional intelligence remain separate responsibilities.
2. **Treat OpenXR as an interoperability API, not a complete spatial operating system.** Specification 1.1.65 (16 October 2026) ratifies additional spatial entity, object, mesh and permission-related extensions. Spatial containers were introduced in specification 1.1.63 (1 September 2026); SDK 1.1.65 adds an alternate Hello XR sample mode demonstrating them. These are distinct release facts.
3. **Monado remains the primary Linux runtime candidate, not a qualified WARENA dependency.** Its hardware, Vulkan and extension support must be evaluated per runtime build, driver, GPU, firmware and device.
4. **Retain GNU/MAVERIK 6.5 as a historical recovery candidate.** The GNU FTP archive contains the 6.5 source archive and a detached signature file. Archive presence is not signature validation, build success, current maintenance or modern graphics compatibility.
5. **Introduce RSI as a proposed device-independent interface.** A reflective mirror requires explicit physical, mirror, reflected, sensor and virtual coordinate frames. It is not merely a mirrored camera view or a headset.
6. **Preserve native-first policy.** WebXR is monitored as a web standard but is not promoted into the WARENA/IKAI application substrate; the existing IKAI compatibility policy excludes browser/JavaScript application architecture.
7. **Do not infer performance or compatibility.** No measured latency, frame rate, registration error, power, thermal, SLAM accuracy or hardware interoperability result is established here.

## 2. Upstream changes verified for this snapshot

### 2.1 Khronos OpenXR

Primary records:
- [OpenXR specification changelog](https://github.com/KhronosGroup/OpenXR-Docs/blob/main/CHANGELOG.Docs.md)
- [OpenXR specification releases](https://github.com/KhronosGroup/OpenXR-Docs/releases)
- [OpenXR SDK releases](https://github.com/KhronosGroup/OpenXR-SDK/releases)
- [OpenXR SDK source releases](https://github.com/KhronosGroup/OpenXR-SDK-Source/releases)

**Specification 1.1.63 — 2026-09-01:** ratified `XR_EXT_spatial_container` and `XR_EXT_spatial_container_self_rendering`, enabling bounded and immersive application containers, multiple simultaneous applications and runtime-controlled container placement. It also added spatial entity image-tracking functionality.

**Specification and SDK 1.1.65 — 2026-10-16:** the specification changelog records ratification of:
- `XR_EXT_spatial_object_tracking`;
- `XR_EXT_spatial_mesh_tracking`;
- `XR_EXT_spatial_plane_semantic_label2`;
- `XR_EXT_spatial_entity_archetypes`;
- `XR_EXT_aosp_hand_tracking_permission`;
- `XR_EXT_app_consumed_swapchain` and `XR_EXT_enumerate_swapchain_formats2`.

The SDK 1.1.65 release adds an alternate Hello XR sample mode demonstrating `XR_EXT_spatial_containers`, plus loader robustness and API-layer fixes.

**Architectural reading:** OpenXR is gaining more standardised spatial capability and application-container semantics. Ratification defines an API contract; it does not prove that Monado, a particular headset or any WARENA device implements that contract. The 1.1.65 sample is demonstration code, not a conformance certificate for every runtime.

### 2.2 Monado and GNU/Linux XR

Primary records:
- [Monado project](https://monado.freedesktop.org/)
- [Monado getting started and runtime requirements](https://monado.freedesktop.org/getting-started.html)
- [Monado generated development changelog](https://monado.pages.freedesktop.org/monado/_c_h_a_n_g_e_l_o_g.html)
- [Khronos runtime extension inventory](https://github.khronos.org/OpenXR-Inventory/runtime_extension_support.html)

Monado is an open-source OpenXR runtime with Linux support and hardware-specific drivers. Its Linux compositor has Vulkan interoperation requirements; its documentation discusses external memory and semaphore capabilities and driver-specific testing. A listed headset or driver is not proof that every feature, controller, tracking mode or display path works.

The Monado development changelog is useful for identifying driver and userspace camera/SLAM work, but a driver entry is not end-to-end device qualification. The Khronos runtime-extension inventory should be checked for each extension of interest. In the inventory snapshot reviewed for this report, do not assume Linux Monado support for the new spatial-container or spatial-mesh features unless a current runtime build and device test demonstrates it. An absent inventory entry is not proof that experimental code cannot exist.

**Qualification record required:** Monado commit/release, runtime manifest, OpenXR loader version, GPU, kernel, Mesa or proprietary driver, Vulkan extension enumeration, headset model/firmware, tracking mode, controller mapping, enabled extensions, compositor path, test procedure and observed results.

### 2.3 WebXR

- [W3C WebXR publication history](https://www.w3.org/standards/history/webxr/)
- [WebXR Device API, Candidate Recommendation Draft, 2026-12-04](https://www.w3.org/TR/webxr/)

The 4 December 2026 publication is a Candidate Recommendation Draft, not a final W3C Recommendation. It describes browser access to VR/AR devices, sensors and head-mounted displays. This is relevant standards monitoring, not a reason to reverse IKAI's existing native-first/browser-exclusion decision. A web API draft does not establish browser/device interoperability or offline guarantees.

### 2.4 Engines and authoring tools

- [Godot release archive](https://godotengine.org/download/archive/): Godot 4.8 is listed stable, dated 10 December 2026. Its XR integrations remain engine-level application facilities, not a complete XR operating environment.
- [Bevy 0.20 release](https://bevy.org/news/bevy-0-20/): announced 8 October 2026. Bevy is a data-driven Rust engine. ECS is an application data model, not a substitute for a spatial index, tracking runtime, compositor or persistent world service.
- [Blender 5.3](https://www.blender.org/releases/5-3/): released 10 November 2026. The Blender Foundation highlights native 3D Gaussian Splatting support. Blender is an authoring, processing and content-production system, not an XR runtime.
- [Vulkan registry](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html): use the live registry and exact driver feature enumeration when qualifying a target. API version alone does not establish device capability.
- [glTF registry](https://registry.khronos.org/glTF/): glTF 2.0 is a runtime asset interchange format; it is not a complete semantic world database.
- [OpenUSD releases](https://github.com/PixarAnimationStudios/OpenUSD/releases): OpenUSD is a composable scene-description and interchange ecosystem. It is not a runtime, compositor or SLAM implementation.

## 3. Architecture roles — do not collapse layers

| Layer / project | Correct role | WARENA disposition |
|---|---|---|
| GNU/MAVERIK | Historical spatial/graphics framework; application-owned data and replaceable spatial services are relevant architectural ideas | Recover and study; do not adopt before source/build/licence review |
| OpenXR | Cross-vendor application/runtime API | Primary headset interoperability interface to investigate |
| Monado | OpenXR runtime, compositor and device integration | Primary Linux runtime candidate; not qualified |
| WebXR | Browser XR API | Standards comparator only under current native-first policy |
| Godot | Interactive application engine | Secondary application-engine evaluation |
| Bevy | Rust ECS/data-driven engine | Comparative application-framework candidate |
| Blender | 3D authoring, animation and reconstruction | Content pipeline |
| Vulkan | Graphics/compute API | Hardware/driver-dependent rendering foundation |
| glTF | Runtime asset exchange | First lightweight interchange candidate |
| OpenUSD | Scene description and composition | Complex scene interchange candidate |
| SLAM / tracking libraries | Localisation, mapping and pose estimation | Separate perception services; qualify independently |
| Spatial index / scene graph | Query acceleration and hierarchical scene organisation | Select by workload; neither is automatically the authoritative domain model |

A scene graph, ECS, spatial index, scene-description format and tracking map solve different problems. They may coexist. Application/domain data should remain authoritative outside any one engine where practical.

## 4. GNU/MAVERIK 6.5 source-recovery record

Primary archive:
- [GNU MAVERIK archive directory](https://ftp.gnu.org/gnu/maverik/)
- [MAVERIK 6.5 source archive](https://ftp.gnu.org/gnu/maverik/maverik-6.5.tar.gz)
- [Detached signature file](https://ftp.gnu.org/gnu/maverik/maverik-6.5.tar.gz.sig)
- [Historical GNU/MAVERIK project page](https://www.gnu.org/software/maverik/)

**Verified:** the archive directory exposes the 6.5 source archive and a corresponding detached-signature file.

**Not verified:** cryptographic signature validation against an independently established maintainer key; archive extraction; source-tree inventory; complete licence/dependency audit; original toolchain reconstruction; modern GNU/Linux compilation; runtime operation; Vulkan/OpenXR integration; benchmark results; Guix/RDE packaging.

### Recovery work packages

1. Preserve the original archive and signature; record retrieval URL, timestamp, byte size and SHA-256.
2. Establish the signing key fingerprint from an independent trusted source before verifying the detached signature.
3. Inspect the archive without modifying it; inventory build scripts, headers, examples, bundled code, licences and external dependencies.
4. Recover the Programmer's Guide and Functional Specification where available.
5. Reconstruct a historically faithful compiler/library environment separately from any modern port.
6. Record every patch as a named delta; do not silently rewrite historical source.
7. Evaluate spatial management structures against contemporary spatial indexes, scene graphs and ECS workloads.
8. Publish build and benchmark results only after reproducible runs.

**Decision:** HISTORICAL RESEARCH CANDIDATE. No WARENA dependency, fork or implementation is authorised by this document.

## 5. RSI — Reflective Spatial Interface proposal

**RSI is a proposed WARENA device abstraction, not an existing standard or implementation.**

The governing user-experience principle is: **the mirror is the interface; the physical environment is the canvas.**

A reflective device can combine optical reflection, displays/projectors, cameras, depth sensors, tracking, local computation and user-directed interaction. Research precedents include:
- [Reflected Reality (ACM UbiComp 2024)](https://doi.org/10.1145/3631431)
- [Mirror-transcending aerial imaging research (2026)](https://doi.org/10.1002/jsid.70045)

These precedents establish research directions, not a validated WARENA design or a ready-made optical assembly.

### 5.1 Coordinate frames

At minimum, keep distinct:
- (W): physical-world frame;
- (M): calibrated mirror-plane frame;
- (R): reflected-world frame;
- (S_i): each sensor frame;
- (V): virtual/application frame;
- (D): display/projector/optical output frame.

For a plane with point (p_0) and unit normal (n), reflection of point (p) is:

[
p' = p - 2n[n^T(p-p_0)]
]

The linear reflection component is (H=I-2nn^T), with (det(H)=-1). This is an orientation-reversing transform, not a proper rotation. A unit quaternion alone cannot encode reflection parity. Implementations must explicitly handle handedness, triangle winding, normals/tangents, skeletons, joint frames and interaction rays.

### 5.2 Service boundaries

| RSI service | Contract / evidence required |
|---|---|
| Calibration | Mirror plane, camera intrinsics/extrinsics, projector/display alignment, calibration procedure and uncertainty |
| Coordinate transforms | Named frames, transform direction, units, handedness, timestamps and uncertainty |
| Tracking | Position/orientation, source sensor, confidence, timestamps, loss-of-tracking and reacquisition |
| Spatial mapping | Mesh/point cloud/planes, provenance, resolution, update cadence and expiry |
| Anchors | Session vs persistent scope, local storage, drift and invalidation |
| Scene semantics | Labels with source, confidence and correction path; no unsupported inference |
| Rendering | Optical path, compositor, latency, occlusion and distortion correction |
| Interaction | Explicit modalities, activation, permissions and accessible alternatives |
| Data governance | Local processing, purpose, retention, export, deletion and participant control |

### 5.3 Data model principles

- Keep sensor observations, estimated state, interpreted semantics and authored content as separate records.
- Store coordinate-frame identity and timestamps with spatial data.
- Propagate uncertainty; never present stale/predicted pose as confirmed observation.
- Keep raw camera/depth streams ephemeral by default.
- Make persistent mapping opt-in and inspectable.
- Allow applications to export their own records in documented formats.
- Keep the device usable without cloud identity, face recognition, emotion inference or mandatory AI.

## 6. GNU/Linux, Guix and RDE feasibility

No current successful WARENA build or Guix package qualification is established by this report.

| Candidate | GNU/Linux evidence | Guix/RDE position |
|---|---|---|
| OpenXR loader/SDK | Upstream source and Linux build paths exist | Inspect current Guix channel/package definitions; pin exact revision and build |
| Monado | Linux runtime is an upstream target | Dependency closure, drivers and Vulkan interop require package/build qualification |
| Vulkan/Mesa | Linux graphics stack exists; features vary by GPU/driver | Pin Mesa, kernel and firmware/driver profile; proprietary components remain separately identified |
| Godot 4.8 | Official Linux release is published | Check channel version, build options and XR module dependencies |
| Bevy 0.20 | Rust ecosystem supports Linux targets | Pin Rust toolchain/crate graph and native libraries; no WARENA build claimed |
| Blender 5.3 | Official Linux release is published | Package and compute-backend qualification remain separate |
| MAVERIK 6.5 | Source archive exists | Historical toolchain reconstruction required; no package asserted |
| OpenUSD | Upstream cross-platform project | Dependency weight and build options require target-specific assessment |
| RSI services | Proposed | Package only after interface and dependency boundaries are specified |

Guix time-machine/channel pinning can help preserve package-definition state. It does not guarantee availability of external firmware, proprietary drivers, signing keys or remote source archives. RDE integration is a separate Home configuration question and is not established by package existence.

## 7. Compatibility and maturity rules

Every matrix row must distinguish:
- **SPECIFIED:** an API/format/extension is documented;
- **UPSTREAM IMPLEMENTED:** source code exists in a named project/revision;
- **PACKAGED:** an exact package definition exists in a named channel;
- **BUILT:** a recorded build succeeded;
- **DEVICE TESTED:** exact hardware/firmware/driver/runtime combination was exercised;
- **MEASURED:** published protocol and raw/summary results exist;
- **REPRODUCED:** another run/environment repeated the result.

Do not collapse these states into a generic “supported” label.

No benchmark figures are claimed in this report. Earlier proposed targets such as frame rate, touch latency, gesture response and registration error remain design hypotheses until a protocol and measurements are recorded.

## 8. Security, privacy and human control

- Camera/depth capture must be visibly active and physically disableable where the hardware permits.
- Sensor access must be scoped, revocable and application-specific.
- No face identification, biometric identity matching, emotion scoring, beauty scoring or diagnostic inference.
- Raw personal sensor data should not be retained by default.
- Local operation must not depend on cloud services.
- Applications must declare data collected, purpose, processing location, retention, export and deletion.
- Tracking failure and uncertainty must be visible to the application and user.
- Cultural and movement records require consent, provenance, attribution, licence and restrictions before publication.

## 9. Implications and ownership

- **WARENA:** systems, runtime, graphics, spatial services, packaging, security and reproducibility.
- **IKAI:** reflective experience, participant authority, mirror semantics and privacy.
- **GENJE:** movement, choreography, sound, performance and creative authorship.
- **FELOH Corpus:** shared terminology, evidence labels, provenance and cross-project decisions.

African heritage and movement applications are not a licence to extract community knowledge. Consent, provenance, attribution, access controls and community-defined restrictions are design requirements. No universal African movement ontology or cultural continuity claim is implied.

## 10. Next research gates

1. MAVERIK archive signature and source archaeology.
2. OpenXR extension-to-runtime matrix with exact Monado revision and device evidence.
3. RSI coordinate-frame, calibration and uncertainty specification.
4. Native synthetic-scene test harness before participant sensing or hardware procurement.
5. Guix package and source-reproducibility feasibility audit.
6. Engine comparison using identical workload and recorded environment.
7. GENJE movement data/provenance interoperability review.
8. IKAI privacy and participant-control threat model.

## 11. Primary source register

- Khronos OpenXR specification changelog: https://github.com/KhronosGroup/OpenXR-Docs/blob/main/CHANGELOG.Docs.md
- Khronos OpenXR SDK releases: https://github.com/KhronosGroup/OpenXR-SDK/releases
- Khronos runtime extension inventory: https://github.khronos.org/OpenXR-Inventory/runtime_extension_support.html
- Monado documentation: https://monado.freedesktop.org/
- W3C WebXR publication history: https://www.w3.org/standards/history/webxr/
- Godot release archive: https://godotengine.org/download/archive/
- Bevy 0.20 announcement: https://bevy.org/news/bevy-0-20/
- Blender 5.3 release: https://www.blender.org/releases/5-3/
- Vulkan registry: https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html
- glTF registry: https://registry.khronos.org/glTF/
- OpenUSD releases: https://github.com/PixarAnimationStudios/OpenUSD/releases
- GNU MAVERIK archive: https://ftp.gnu.org/gnu/maverik/
- Reflected Reality: https://doi.org/10.1145/3631431
- Mirror-transcending aerial imaging: https://doi.org/10.1002/jsid.70045

**Evidence note:** this document records a source-grounded research snapshot and architecture proposal. It does not claim that every linked page was independently archived, that every extension is implemented by Monado, or that any source, package, hardware, prototype or performance result has been validated on WARENA systems.
