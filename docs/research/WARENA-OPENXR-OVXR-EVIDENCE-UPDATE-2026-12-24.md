# WARENA — XR Standards and Omniverse Evidence Update

**Date:** 2026-12-24  
**Status:** UPSTREAM EVIDENCE UPDATE / RESEARCH ONLY  
**Implementation:** No package qualification, build, device test, benchmark, procurement or deployment claimed.

## 1. OpenXR specification update

The Khronos OpenXR documentation changelog records **OpenXR Specification 1.1.65 dated 16 October 2026**. The changelog notes new ratified extensions, including updates to swapchain-style data flow, multi-vendor spatial entities and a permission string for detailed hand-tracking data.

Implications:
- Pin the exact OpenXR headers, loader and registry revision used by each experiment.
- Treat extensions as capabilities that must be queried and negotiated at runtime, not assumed from the base version.
- Review permission and privacy implications of detailed hand-tracking data before IKAI or GENJE use.
- Do not assume that Monado, a device driver or a headset supports every newly ratified extension.

Source: https://github.com/KhronosGroup/OpenXR-Docs/blob/main/CHANGELOG.Docs.md

## 2. Monado: runtime remains the Linux candidate

Monado describes itself as an open-source XR runtime implementing the OpenXR API, with development for GNU/Linux, Android and Windows. Its published material says most included hardware drivers are Linux-focused. The getting-started guide explains the OpenXR loader/runtime division and documents Vulkan and graphics-driver requirements; it also states that generic prebuilt binaries are not currently provided by its guide.

This confirms the correct architectural layering:
- OpenXR = application/runtime API.
- OpenXR loader = selects and loads a runtime.
- Monado = runtime/compositor and device-driver integration.
- Device driver = hardware-specific access.
- Engine/application = consumes the API and renders the experience.

Do not call Monado a kernel, a general-purpose XR engine or a hardware-agnostic guarantee.

Sources:
- https://monado.freedesktop.org/
- https://monado.freedesktop.org/getting-started.html
- https://monado.freedesktop.org/about-runtimes.html

## 3. NVIDIA OVXR early access

NVIDIA announced **OVXR 0.1 early access on 27 October 2026**. It is described as a C and Python library that presents NVIDIA Omniverse RTX scenes on OpenXR headsets for VR/AR. Announced features include head-tracked rendering, mono/stereo/four-view foveated configurations depending on runtime support, scene anchors and optional CUDA frame capture.

The announcement lists Windows x86_64 and Linux x86_64 packages. The Python package requires matching OVRTX and OVStage packages and a separately installed OpenXR runtime. NVIDIA explicitly describes the APIs as early access and subject to change.

Assessment:
- OVXR is an integration path between Omniverse RTX rendering and OpenXR presentation; it is not a replacement for OpenXR or Monado.
- It introduces NVIDIA RTX, CUDA and package/version dependencies.
- It does not demonstrate compatibility with Guix, non-NVIDIA GPUs, low-power edge hardware or IKAI's local-first target.
- It may be a useful optional reference for high-end remote visualization or digital-twin research.

Source: https://forums.developer.nvidia.com/t/introducing-ovxr-early-access-bring-omniverse-rtx-scenes-to-vr-and-ar/387141

## 4. Omniverse Kit and OpenUSD

NVIDIA's Kit 110.4 release notes (October 2026) describe point-cloud streaming, generative/CUDA meshing, virtual-factory integration, video texture support, broader USD/MDL compatibility and reliability improvements.

OpenUSD remains an open, extensible scene-description framework. It is not synonymous with Omniverse. WARENA may study USD interoperability independently of adopting Kit, RTX, Nucleus, CloudXR or vendor-specific extensions.

Source:
- https://docs.omniverse.nvidia.com/dev-guide/latest/release-notes.html
- https://developer.nvidia.com/openusd

## 5. Revised disposition

| Component | Status | Next evidence gate |
|---|---|---|
| OpenXR 1.1.65 | Standards baseline to pin | Header/loader/registry and extension matrix |
| Monado | Primary GNU/Linux runtime candidate | Exact device, driver, firmware, Vulkan and compositor test |
| OVXR 0.1 | Optional early-access integration | Source/package/licence audit and RTX availability |
| Omniverse Kit 110.4 | Optional comparative platform | Exact component licences, hardware and portability audit |
| OpenUSD | Priority interchange research | Round-trip, schema, asset and provenance tests |
| glTF | Lightweight runtime interchange | Export/import and target renderer tests |

The baseline remains OpenXR + Monado investigation, OpenUSD/glTF as distinct interchange options, Blender for authoring, and Godot/Bevy as separate engine candidates. NVIDIA components remain optional and must not become hidden foundational dependencies.

## 6. IKAI and GENJE governance

Any future use involving body or hand tracking must:
- be explicit and revocable;
- avoid face recognition, identity inference, emotion inference or beauty scoring;
- disclose exactly what is processed and stored;
- default to local processing and minimal retention;
- distinguish raw sensor streams from human interpretation;
- preserve human authorship and participant consent.

The presence of a standard permission string does not itself establish that a use is ethical or legally authorised.

## 7. Evidence and acceptance protocol

Record exact source/tag, licence, operating system, kernel, GPU, driver, firmware, Vulkan implementation, headset, controller, runtime and extension set. Measure motion-to-photon and tracking latency only with a defined instrumented workload, clock source, sample count, p50/p95/p99, maximum, dropped frames and uncertainty. Record build recipe and dependency closure for Guix feasibility.

No performance or compatibility claim should be made from upstream release notes alone.


## Evidence refresh — 24 December 2026: runtime and conformance are device-specific

OpenXR 1.1.65 (16 October 2026) ratified additional spatial extensions, including object tracking, mesh tracking, plane semantic labels, entity archetypes, app-consumed swapchain data and the AOSP hand-tracking permission string. The permission extension is specifically an Android Open Source Project (AOSP) permission identifier for detailed hand-joint data. It is not a universal OpenXR consent system, does not apply automatically to every runtime/platform and does not establish informed consent or lawful authority.

The Khronos OpenXR runtime extension inventory adds a critical qualification distinction: for Monado Desktop/Embedded Linux, the inventory's conformance note states that only the **Simulated Device** is officially conformant; vendors building on Monado must follow the normal conformance process for their own devices. The inventory's listed Monado desktop extension set does not establish support for every 1.1.65 extension. Runtime version, extension availability and device conformance must be checked independently.

Monado's developer documentation further distinguishes platforms: most included hardware drivers are Linux-focused; Android's built-in phone IMU supports 3DoF experiences; Windows support is largely simulated HMD/controller drivers, with direct-mode access to existing headsets described as a major blocker. The 22 December 2026 changelog is evidence of active development, not broad hardware qualification.

**Required test record per configuration:** headset and controller model/revision; OS/kernel; GPU and driver; firmware; Vulkan/OpenGL capabilities; OpenXR loader and runtime versions; runtime JSON path; enumerated extensions; enabled extensions; interaction profiles; conformance status; calibration; tracking loss/recovery; timing and latency method; data flows; participant permissions; and exact test results.

Sources:
- [OpenXR Specification 1.1.65 changelog](https://github.com/KhronosGroup/OpenXR-Docs/blob/main/CHANGELOG.Docs.md)
- [Khronos OpenXR runtime extension support inventory](https://github.khronos.org/OpenXR-Inventory/runtime_extension_support.html)
- [Monado developer site and supported hardware](https://monado.freedesktop.org/)
- [Monado getting started — loader/runtime/driver and graphics prerequisites](https://monado.freedesktop.org/getting-started.html)
- [Monado changelog, 22 December 2026](https://monado.pages.freedesktop.org/monado/_c_h_a_n_g_e_l_o_g.html)

**Disposition:** OpenXR is an API/extension contract; the loader discovers a runtime; the runtime supplies compositor, device-driver and service functionality; device conformance and actual support are separate. No WARENA/IKAI headset, runtime, sensor, privacy or performance qualification is claimed.
