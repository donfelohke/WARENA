# WARENA-XR-01 — Extended Reality and Spatial Computing Master Research Programme

**Date:** 2026-12-24  
**Status:** MASTER RESEARCH PROGRAMME / FEASIBILITY  
**Authority:** WARENA — systems engineering, graphics/runtime integration, spatial services, device abstraction, packaging, reproducibility and operations. IKAI — reflective interaction, participant-data semantics and consent. GENJE ZA WARENA — movement, choreography, performance and creative authorship. FELOH Corpus — shared governance, terminology, provenance and cross-project evidence.  
**Maturity:** Research and programme specification. No implementation, build, device qualification, benchmark, procurement, participant study or deployment is claimed.

## 1. Executive direction

WARENA should investigate XR as an optional spatial interaction capability built on interoperable layers, not as a headset-led platform or a single-vendor stack.

The applied research centre is **movement-centred spatial computing**: capture, describe, analyse, author, preserve, teach and embody human movement while keeping performers and communities in control of interpretation and publication.

The programme preserves the existing native-first, local-first, libre-first, reproducible and human-authority principles. XR must not become a desktop boot dependency. IKAI's physical mirror must remain useful with compute disabled. Cloud rendering, face recognition, emotion inference, appearance scoring and mandatory cloud identity are not architectural requirements and are excluded from the baseline.

### Strategic decisions

| Decision area | Programme position | Maturity |
|---|---|---|
| XR API | OpenXR as primary interoperability API to investigate | PRIORITY RESEARCH |
| GNU/Linux runtime | Monado as primary runtime candidate | NOT DEVICE QUALIFIED |
| Spatial scene data | OpenUSD for composable complex scenes; glTF for lightweight runtime interchange | EVALUATE BY WORKLOAD |
| Authoring | Blender as primary 3D authoring/content pipeline candidate | NOT WORKLOAD QUALIFIED |
| Application engine | Godot as practical engine candidate; Bevy as comparative native/Rust candidate; native libraries remain valid | NOT SELECTED |
| Spatial perception | RTAB-Map / ORB-SLAM3 / Open3D / PCL evaluated as separate capabilities | NOT QUALIFIED |
| Industrial simulation | NVIDIA Omniverse / Isaac Sim as optional comparative platforms | NOT FOUNDATIONAL |
| Movement semantics | Laban Movement Analysis and Kinetography/Labanotation treated as distinct but related human-authored knowledge systems | RESEARCH PRIORITY |
| Historical systems | GNU/MAVERIK and DEVA/DEVA3 retained as historical architecture research | NO PRODUCTION DEPENDENCY |
| Device abstraction | Reflective Spatial Interface (RSI) remains a WARENA proposal, not a standard or implementation | ARCHITECTURE PROPOSAL |

## 2. Purpose, scope and non-goals

### In scope

- XR, VR, AR, MR and spatial-computing terminology and standards.
- OpenXR API, loader, runtime, extensions, conformance and device qualification.
- Linux graphics, Vulkan, OpenGL, compositor and input paths.
- Spatial representation, scene graphs, ECS, spatial indexes, USD and glTF.
- 3D authoring, simulation, reconstruction, tracking, SLAM and motion capture.
- Laban Movement Analysis, Kinetography/Labanotation, movement archives and digital movement formats.
- IKAI reflective interface and calibration architecture.
- GENJE movement/choreography, stage, installation and performance workloads.
- Guix packaging feasibility, provenance, reproducibility and operational boundaries.
- Market sizing methodology, user segments, value hypotheses and MVP gates.

### Explicit non-goals

- Selecting or buying a headset before workload and compatibility gates.
- Building a new general-purpose XR engine before evaluating existing projects.
- Treating Omniverse, CloudXR, Isaac Sim, a browser or a cloud service as mandatory.
- Claiming that standards ratification implies runtime or device support.
- Treating pose estimation as Laban analysis, cultural interpretation or artistic authorship.
- Building biometric identification, emotion detection, beauty scoring or covert surveillance.
- Publishing movement/cultural records without consent, provenance, attribution and access rules.
- Making a market-size claim from unverified industry forecasts or conflating total XR spend with the addressable movement-data market.

## 3. System model: separate the layers

```text
Human / performer / practitioner
        |
        +-- Consent, intent, authorship and correction
        |
Sensors and input
(camera, depth, IMU, optical tracking, controllers, touch)
        |
Perception and estimation
(detection, pose, calibration, SLAM, uncertainty)
        |
Domain representation
(body model, movement event, LMA observation, notation)
        |
Spatial representation
(coordinate frames, geometry, scene graph, USD/glTF)
        |
Application and interaction
(IKAI reflection / GENJE authoring / teaching / performance)
        |
Output
(physical mirror, display, projection, desktop, XR headset, audio/haptics)
        |
Persistence and exchange
(local files, versioned records, provenance, export, optional federation)
```

No layer is permitted to silently assume the authority of another. Sensor observations are not semantic interpretation; a pose estimate is not a movement notation; a rendered scene is not canonical data; a runtime is not an application; a cloud session is not the owner of a participant's record.

### Core invariants

1. Human authority over capture, interpretation, correction, retention and publication.
2. Physical-world and offline operation remain meaningful without XR hardware or remote services.
3. Every spatial datum carries units, coordinate-frame identity, timestamp, provenance and uncertainty where applicable.
4. Application/domain records remain exportable and inspectable outside one engine.
5. Tracking loss, drift and estimation uncertainty are explicit states.
6. No single engine, runtime, scene format or vendor becomes the sole source of truth.
7. Reproducible source, build inputs, package channels and validation evidence are recorded.
8. Cultural movement knowledge is governed by its practitioners and source communities.

## 4. Technology and standards map

| Function | Candidates / standards | Evaluation questions |
|---|---|---|
| XR application API | OpenXR 1.1.x | Extension coverage, API/loader compatibility, conformance and runtime support |
| Linux runtime | Monado | Exact driver, compositor, device, firmware, Vulkan and extension support |
| Vendor runtime comparators | SteamVR, Meta, Android XR, vendor runtimes | Portability, device support, privacy and operational dependence |
| XR web standard | WebXR | Standards monitoring only under current native-first policy |
| Graphics | Vulkan, OpenGL, Mesa, vendor drivers | Enumerated hardware features, latency, power, portability |
| Scene description | OpenUSD | Layering, references, variants, schemas, animation, asset dependencies |
| Runtime asset format | glTF 2.0 | Mesh/material/animation fidelity, extensions and runtime cost |
| Authoring | Blender | Animation, geometry, camera, reconstruction, export and reproducibility |
| Application engines | Godot, Bevy | Native XR path, platform support, build graph, scripting, performance and licensing |
| Scene/rendering libraries | Coin3D, OpenSceneGraph, VulkanSceneGraph, OGRE, Panda3D | API style, maintenance, data loading, render path and integration cost |
| Scientific visualization | VTK | Volume, mesh, point-cloud and scientific-data workloads |
| Geometry / point clouds | Open3D, PCL | Registration, filtering, reconstruction and data scale |
| SLAM / mapping | RTAB-Map, ORB-SLAM3 | Sensor support, drift, loop closure, dataset reproducibility and licensing |
| Motion capture | Optical systems, IMU, depth cameras, OpenCV and pose-estimation models | Calibration, occlusion, accuracy, latency, privacy and model licence |
| Robotics simulation | Gazebo, MuJoCo, Webots, Isaac Sim | Physics, sensors, ROS integration, reproducibility and hardware requirements |
| Historical research | GNU/MAVERIK, DEVA/DEVA3 | Archive provenance, architecture lessons and recoverability |

**Category warning:** OpenXR is an API; Monado is a runtime; Vulkan is a graphics API; OpenUSD and glTF are data formats/ecosystems; Blender is an authoring system; Godot and Bevy are engines; SLAM systems estimate spatial state. They are not substitutes for one another.

## 5. OpenXR and Monado qualification

OpenXR specification and SDK releases must be tracked independently from runtime implementation. The 2026-10-16 OpenXR 1.1.65 release includes additional ratified spatial capabilities and a standardised permission string for detailed hand-tracking data. The 2026-09-01 1.1.63 release introduced spatial-container extensions for bounded and immersive application experiences. Ratification does not establish support in a particular runtime.

Monado's 2026-12-22 development changelog records device-role reassignment, derived-runtime build support and other internal changes. These are upstream development facts, not a WARENA release or device qualification. The Khronos runtime extension inventory identifies only the Simulated Device on Monado Linux as officially conformant in the reviewed snapshot; vendor-derived runtimes require their own conformance process.

### Required compatibility matrix

For every test record:

- OpenXR specification and SDK revision;
- loader revision and manifest path;
- runtime name, version/commit and conformance status;
- runtime extension enumeration and enabled extensions;
- host CPU, GPU, kernel, Mesa or proprietary driver, Vulkan implementation;
- headset/controller model, firmware, connection mode and tracking configuration;
- compositor and display path;
- input binding and hand-tracking source;
- build flags, dependency closure and logs;
- observed failures, recovery and test repetition.

Never write “supports OpenXR” without naming the runtime/device/extension combination and evidence maturity.

## 6. Spatial data architecture

### OpenUSD versus glTF

| Dimension | OpenUSD | glTF |
|---|---|---|
| Primary strength | Complex, composable scene description and production/simulation workflows | Efficient delivery of 3D assets to runtime applications |
| Composition | Layering, references, variants and schemas | More compact asset-centric packaging |
| Runtime role | May be used directly in specialised pipelines, but not itself an XR runtime | Commonly consumed by real-time engines/viewers |
| WARENA role | Candidate authoring/interchange/archive representation for complex scenes | Candidate lightweight distribution/runtime asset format |
| Risk | Dependency weight, ecosystem complexity, asset/extension compatibility | Semantic loss when representing complex scene relationships or application-specific metadata |

Do not choose one universal format. Preserve source files and domain data; export derived USD/glTF views as required. Round-trip tests must document loss of materials, animation, hierarchy, coordinate conventions and metadata.

### Spatial records

At minimum, a spatial record should include:
- stable identifier;
- observation or authoring timestamp;
- coordinate-frame identifier and transform direction;
- units and handedness;
- geometry or pose payload;
- sensor/source or author provenance;
- uncertainty/confidence and validity interval;
- licence, consent and access policy where human/cultural data is involved.

## 7. Movement-centred spatial computing

This is the primary applied workload for the programme.

### Distinguish the knowledge systems

- **Laban Movement Analysis (LMA):** an analytical framework for observing and describing movement, including Body, Effort, Shape and Space.
- **Kinetography Laban / Labanotation:** a notation system for recording movement, including body parts, direction, level, duration and support.
- **Motion capture / pose estimation:** technical measurement or estimation of movement-related signals.
- **Choreographic authorship:** human creative decisions, structure, intention, interpretation and performance.

These categories can inform one another but are not interchangeable. A machine-generated skeleton is not Labanotation. A notation score is not a complete capture of a performer's lived experience or artistic intention.

### Proposed movement-data pipeline

```text
Capture / observation
    -> time-aligned sensor events
    -> body/joint estimates + uncertainty
    -> human review and correction
    -> movement description / LMA annotation
    -> notation authoring or transcription
    -> spatial / temporal visualisation
    -> choreography, teaching, archive or performance
```

### Research objects

1. **Movement event:** a bounded, timestamped observation or authored action.
2. **Body model:** named segments/joints, topology, units and coordinate conventions.
3. **Kinematic series:** position, orientation, velocity and acceleration where measured or derived.
4. **Effort/Shape/Space annotations:** human-authored or human-confirmed descriptions with source and confidence.
5. **Notation score:** symbols, stave conventions, timing, body-part assignments and editorial history.
6. **Performance score:** relationship between notation, music, space, staging and performer interpretation.
7. **Provenance record:** performer/author, source community, capture method, consent, rights, restrictions and transformations.

### Data formats to investigate

BVH, C3D, FBX, glTF animation, USD Skel, MotionBuilder/FBX interchange, OpenSim-compatible motion data, biomechanics formats, video with timecode, and native Labanotation digital representations. Each must be evaluated for semantics, licensing, documentation, round-trip fidelity and long-term readability. Do not infer that a file format carries Laban semantics simply because it stores joints or animation.

### Microsoft Research LabanotationSuite — concrete comparator

The Microsoft Research / Applied Robotics Research Library repository [microsoft/LabanotationSuite](https://github.com/microsoft/LabanotationSuite) is a concrete, inspectable reference rather than a general-purpose dance-notation platform. Its README describes a robot-gesture authoring pipeline associated with Baumert et al., *Describing Upper-Body Motions Based on Labanotation for Learning-from-Observation Robots* (International Journal of Computer Vision, 2018; DOI: https://doi.org/10.1007/s11263-018-1123-1).

The repository documents four principal elements:

| Component | Documented function | Architectural implication |
|---|---|---|
| KinectReader | Windows capture application; Kinect sensor input; exports human stick-figure joint positions as CSV and can capture synchronised RGB video/audio | A legacy sensor-specific capture adapter, not a neutral movement-data standard |
| KinectCaptureEditor | Timeline editing of joint-position CSV alongside optional video/audio | Useful precedent for time-aligned multimodal review and human correction |
| LabanEditor | Python application that extracts candidate keyframes from Kinect joint CSV, permits GUI selection/editing, and exports gesture JSON plus PNG diagrams | Semi-automated transcription aid; algorithmic keyframes must remain editable hypotheses, not authoritative notation |
| MSRAbot simulation | Browser-hosted JavaScript model that renders JSON gesture files for a humanoid robot | A robotics demonstration/output target, not a required WARENA runtime |

**Critical scope limit:** Microsoft's own FAQ says the capture workflow addresses only the upper human torso. Its published manual documents Windows 10 64-bit, Kinect Sensor v2, Kinect SDK v2.0+, OpenCV 3.4.3 and Visual C++ runtime dependencies. The toolchain is therefore a historically useful, hardware- and platform-constrained reference; it is not evidence of full-body capture, current hardware availability, Linux/Guix compatibility, current maintenance, or suitability for documenting dance as a whole.

**Disposition:** reuse the research questions and inspect the source, data model, keyframe extraction and editorial workflow. Do not adopt the Windows/Kinect stack as the foundation. Before any adaptation, audit the repository's MIT licence and file-level third-party notices, pin a commit, reproduce the documented environment in isolation, inspect CSV/JSON semantics, and test export fidelity. Preserve the distinction between observed joint coordinates, inferred keyframes, human-authored Labanotation, LMA interpretation and choreographic meaning.

Sources:
- Microsoft repository and README: https://github.com/microsoft/LabanotationSuite
- Microsoft project documentation: https://microsoft.github.io/LabanotationSuite/
- KinectReader manual and tested environment: https://microsoft.github.io/LabanotationSuite/GestureAuthoringTools/KinectReader/
- MSRAbot simulation description: https://microsoft.github.io/LabanotationSuite/MSRAbotSimulation/
- Baumert et al. (2018): https://doi.org/10.1007/s11263-018-1123-1

### Wider Microsoft ecosystem — separate product families

Continue investigating Kinect SDK v2, Azure Kinect DK, Azure Kinect Sensor SDK, HoloLens/Mixed Reality and newer body-tracking APIs as separate products with distinct lifecycle, hardware, platform and licence constraints. Do not treat Azure Kinect as a drop-in successor to Kinect v2, nor infer support from a Microsoft brand association. Record exact model/version, end-of-support status, driver availability, SDK licence, capture schema, offline behaviour and exportability before considering a connector.

## 8. IKAI — Reflective Spatial Interface

RSI remains a proposed device-independent abstraction.

### Coordinate frames

- W: physical-world frame;
- M: mirror-plane frame;
- R: reflected-world frame;
- S_i: individual sensor frame;
- V: virtual/application frame;
- D: display/projector/optical frame.

For a plane through point p0 with unit normal n, reflection of point p is:

`p' = p - 2n[n^T(p-p_0)]`

Reflection reverses orientation (determinant -1); it is not a rotation representable by a unit quaternion alone. Implementations must account for handedness, winding, normals, tangents, skeletons and interaction rays.

### RSI service boundaries

- calibration and calibration quality;
- coordinate transforms and uncertainty;
- sensor lifecycle and visible capture state;
- tracking and reacquisition;
- spatial mapping and expiry;
- scene semantics and user correction;
- display/optical rendering;
- interaction modalities and accessibility;
- local persistence, export and deletion.

Physical mirror operation must not depend on compute. Camera/depth capture is opt-in, visible and purpose-bound. Raw streams are ephemeral by default. No biometric identity, emotion or beauty authority is permitted.

## 9. GENJE — choreography and performance workloads

Evaluate the following without assuming that XR is the best medium for each:

- movement phrase authoring and notation;
- spatial staging and blocking;
- rehearsal review and teaching;
- interactive installation and projection;
- live audiovisual environments;
- movement-to-sound and movement-to-visual mappings;
- archive, annotation and intergenerational transmission;
- collaborative choreography and remote review.

The performer and choreographer remain authors. Tools may assist with visualisation, transcription or comparison but must expose uncertainty and permit correction. Community-owned movement knowledge requires community-defined consent, access, attribution and restrictions.

## 10. NVIDIA Omniverse and industrial simulation

Omniverse is a platform ecosystem built around OpenUSD and NVIDIA technologies, not an XR standard or runtime. OpenUSD can be evaluated independently.

The 24 December 2026 upstream snapshot identifies Kit 110.4.2 and Isaac Sim 6.3.0. Isaac Sim 6.3.0 documents Kit 110.4.2, Ubuntu 24.04/26.04 and Windows 11 x86-64 support, with Linux ARM64 support documented for DGX Spark. Omniverse Spatial documents server-side RTX rendering and CloudXR streaming to supported clients, with a substantial RTX/network prerequisite.

Disposition:
- OpenUSD: independent interoperability candidate.
- Kit: optional NVIDIA-specific application platform.
- Omniverse Spatial/CloudXR: high-end remote-rendering comparator.
- Isaac Sim/Isaac Lab: robotics simulation and synthetic-data comparator.
- NVIDIA drivers, GPU, extensions, assets, models and services: each requires separate licence and dependency review.

No NVIDIA-specific component becomes a foundational WARENA dependency without a demonstrated workload, cost and portability case.

## 11. TAM, market segmentation and feasibility

A credible TAM cannot be inferred from broad XR market forecasts alone. WARENA's addressable problem is narrower: movement data, notation, embodied learning, choreography, spatial performance, reflective interfaces and specialist spatial tooling.

### Segments

| Segment | Need | Buyer/user distinction | Evidence needed |
|---|---|---|---|
| Dance schools and movement educators | Teaching, notation, feedback and archives | Institution, teacher, learner | Workflow interviews, procurement, willingness to pay |
| Choreographers and performers | Authoring, staging, rehearsal and creative control | Practitioner, company, festival | Practice observation, adoption friction, rights model |
| Universities and research labs | Reproducible movement datasets and analysis | Lab, PI, institution, participant | Research protocols, data governance, grants |
| Cultural institutions and archives | Preservation, access control and provenance | Institution and source community | Rights, stewardship, long-term formats |
| Theatre and live production | Spatial staging, visualisation and immersive scenes | Production house, venue, artist | Production workflow, equipment and service costs |
| Physiotherapy/biomechanics | Measurement and clinical workflows | Licensed provider and patient | Separate clinical validation and regulatory review; not initial target |
| Industrial simulation | Robotics, digital twins and spatial review | Enterprise engineering team | Competing platforms, GPU/network budget and ROI |
| Individual digital creators | Accessible authoring and visualisation | Individual creator | Pricing sensitivity and workflow fit |

### TAM/SAM/SOM method

- **TAM:** all organisations/practitioners with the defined movement/spatial workflow, globally, multiplied by validated annual spend per segment.
- **SAM:** the subset reachable through supported languages, geography, hardware, connectivity, legal rights and actual product capability.
- **SOM:** realistically serviceable share based on distribution, capacity, procurement cycles, competition and adoption evidence.

Do not publish currency totals until segment counts and spend assumptions have source citations and sensitivity ranges. Keep the general XR market as contextual evidence, not a proxy for movement-computing demand.

### Commercial boundary

WARENA is not a separate checkout or commercial enterprise. Any future customer-facing transaction belongs to NAKEBUSEN under its approved commercial scope. IKAI and GENJE remain research/creative practices, not silently reclassified as standalone products or shops.

## 12. MVP definition and staged prototypes

The MVP should first prove a useful movement workflow without requiring a headset.

### MVP-0 — Movement Record Workbench (preferred first experiment)

A local-first desktop workbench that can:
- import one or more documented motion formats;
- inspect time series and skeleton/trajectory views;
- attach human-authored LMA annotations;
- create/edit a simple notation record with provenance;
- export source data and metadata;
- preserve a reproducible project directory and audit trail.

No automatic Laban interpretation, biometric identity, cloud sync or XR hardware requirement.

### MVP-1 — Spatial rehearsal view

Add a real-time or offline 3D scene and choreographic staging view. Compare Blender and Godot; keep domain data outside the engine. Use glTF for runtime assets and assess USD where complex composition is required.

### MVP-2 — Native XR interaction

Only after MVP-1 proves a use case, test OpenXR + Monado with one specifically identified device. Record runtime/extension support, latency, tracking loss, comfort and recovery. XR remains optional.

### MVP-3 — IKAI reflective prototype

Build a synthetic-data calibration and coordinate-transform demonstrator before camera-based participant trials. Test mirror-plane reflection, handedness, display registration and uncertainty. The physical mirror remains functional with compute off.

### MVP-4 — GENJE performance/installation prototype

Test a bounded choreography or projection workload with explicit performer authorship, consent, cultural provenance and export. Compare physical projection/display against head-mounted XR rather than assuming immersion is superior.

## 13. Feasibility and risk register

| Risk | Consequence | Mitigation / gate |
|---|---|---|
| Hardware fragmentation | Runtime/device incompatibility | Exact device matrix; no generic support claims |
| GPU/driver dependency | Reduced portability, high cost | CPU-capable fallback; Mesa and vendor paths recorded |
| Proprietary XR stacks | Lock-in and restricted portability | OpenXR and open formats; optional adapters only |
| Tracking error/drift | Misleading movement representation | Calibration, uncertainty, human correction and failure states |
| Semantic overclaim | Pose data mistaken for Laban or cultural meaning | Separate capture, annotation, notation and authorship |
| Privacy and surveillance | Participant harm and loss of trust | Opt-in capture, local processing, minimal retention and deletion |
| Cultural appropriation | Unauthorised extraction/publication | Community governance, attribution, rights and access controls |
| Format fragmentation | Loss of archival meaning | Documented canonical records, export tests and provenance |
| Engine lock-in | Domain logic trapped in engine | Independent domain model and interchange tests |
| NVIDIA infrastructure cost | High capex and operational burden | Treat Omniverse as optional comparison |
| Guix package gaps | Unreproducible workstation/runtime | Package audit and isolated build gates |
| Overbuilding | Excessive platform scope before user value | Start with MVP-0 and evidence-led stage gates |

## 14. Research programme work packages

| ID | Work package | Output | Priority |
|---|---|---|---|
| XR-01 | Standards and runtime | OpenXR spec/extension/runtime/device matrix | P0 |
| XR-02 | Linux/Guix feasibility | Source/package/dependency/build audit | P0 |
| XR-03 | Spatial data | USD/glTF/scene-graph interchange tests | P0 |
| XR-04 | Movement knowledge | LMA/Labanotation concepts, sources and digital representation survey | P0 |
| XR-05 | Movement formats | BVH/C3D/FBX/glTF/USD Skel and related data-format crosswalk | P0 |
| XR-06 | Toolchain audit | Blender/Godot/Bevy/native library comparison | P1 |
| XR-07 | Microsoft ecosystem | Exact product/version/lifecycle/licence/export audit | P1 |
| XR-08 | Omniverse/Isaac | NVIDIA platform, licensing, hardware and workflow comparison | P1 |
| XR-09 | IKAI RSI | Coordinate frames, calibration, privacy and device abstraction | P1 |
| XR-10 | GENJE workloads | Choreography, rehearsal, staging and performance use cases | P1 |
| XR-11 | Market feasibility | Segment counts, buyer evidence, TAM/SAM/SOM assumptions | P1 |
| XR-12 | MVP-0 design | Local-first movement workbench specification and acceptance tests | P1 |

## 15. Qualification gates and evidence maturity

| Gate | Requirement | Exit evidence |
|---|---|---|
| G0 — Scope | Define workload, users, non-goals and authority | Approved problem statement |
| G1 — Source | Pin source, licence, version and provenance | Source/rights register |
| G2 — Package/build | Build in disposable reproducible environment | Commands, logs, closure and result |
| G3 — Interchange | Round-trip representative data | Loss report and fixtures |
| G4 — Runtime | Exact OpenXR app/runtime/device test | Compatibility record |
| G5 — Perception | Dataset-based calibration/tracking evaluation | Accuracy, drift, latency and failure report |
| G6 — Human factors | Practitioner-led usability and correction | Protocol, consent and findings |
| G7 — Security/privacy | Threat model, permissions, retention and export | Review and mitigations |
| G8 — Market | Validate buyer, user, workflow and willingness to pay | Interview/market evidence |
| G9 — Adoption | Compare value, maintenance, freedom and cost | Dated architecture decision record |

Evidence labels must remain distinct: SPECIFIED, UPSTREAM IMPLEMENTED, PACKAGED, BUILT, DEVICE TESTED, MEASURED and REPRODUCED. A passing compile is not device qualification; a demo is not a product; a market forecast is not customer validation.

## 16. Immediate execution sequence

1. Reconcile the existing 3 December, 14 December and 24 December WARENA research documents; preserve all source history.
2. Maintain a dated OpenXR/Monado runtime-extension matrix; explicitly mark unimplemented or unverified features.
3. Conduct the movement-knowledge literature and digital-format survey before choosing a motion-capture device.
4. Define MVP-0 data model, import/export fixtures and human annotation workflow.
5. Audit current Guix package definitions and dependency closures; do not install or deploy.
6. Compare Blender, Godot, Bevy and native libraries against one deterministic scene workload.
7. Audit Microsoft tools by exact product/version and support lifecycle.
8. Run Omniverse/Isaac comparison on paper first; do not procure RTX hardware absent a validated requirement.
9. Prepare IKAI coordinate/calibration specification and GENJE movement governance requirements.
10. Produce TAM/SAM/SOM only after source-backed segment sizing and primary user evidence.

## 17. Source register

### Standards and runtime
- OpenXR specification releases: https://github.com/KhronosGroup/OpenXR-Docs/releases
- OpenXR changelog: https://github.com/KhronosGroup/OpenXR-Docs/blob/main/CHANGELOG.Docs.md
- Khronos runtime extension inventory: https://github.khronos.org/OpenXR-Inventory/runtime_extension_support.html
- OpenXR spatial containers: https://www.khronos.org/blog/openxr-spatial-containers
- Monado changelog: https://monado.pages.freedesktop.org/monado/_c_h_a_n_g_e_l_o_g.html
- Monado: https://monado.freedesktop.org/

### Spatial data and engines
- OpenUSD: https://openusd.org/
- glTF: https://registry.khronos.org/glTF/
- Blender: https://www.blender.org/
- Godot XR: https://docs.godotengine.org/en/stable/tutorials/xr/
- Bevy: https://bevy.org/
- Vulkan: https://registry.khronos.org/vulkan/

### NVIDIA
- Omniverse Spatial: https://docs.omniverse.nvidia.com/xr/omniverse-spatial-docs/index.html
- Kit release notes: https://docs.omniverse.nvidia.com/dev-guide/latest/release-notes.html
- Isaac Sim release notes: https://docs.isaacsim.omniverse.nvidia.com/latest/overview/release_notes.html

### Movement and capture
- Labanotation overview: https://en.wikipedia.org/wiki/Labanotation (discovery lead; verify primary scholarly and institutional sources)
- Laban Movement Analysis: investigate Laban/Bartenieff Institute publications and primary texts.
- Motion capture interchange: BVH, C3D, FBX, glTF animation and USD Skel specifications/documentation.
- Microsoft motion capture and spatial computing: verify exact Microsoft Research publications, Kinect/Azure Kinect lifecycle and Mixed Reality documentation before adoption.

### Historical architecture
- GNU/MAVERIK: https://www.gnu.org/software/maverik/
- GNU/MAVERIK archive: https://ftp.gnu.org/gnu/maverik/

### Existing WARENA records
- [NeXTSTEP, GNUstep, DEVA3, GNU/MAVERIK & Native Spatial Computing](WARENA-NEXT-GNUSTEP-DEVA-MAVERIK-DESKTOP-AND-SPATIAL-ARCHITECTURE-RESEARCH-2026-12-03.md)
- [XR, Spatial Computing and Reflective Spatial Interface Research Update](WARENA-XR-SPATIAL-COMPUTING-AND-RSI-UPDATE-2026-12-14.md)
- [Omniverse, OpenUSD and XR Systems Research Addendum](WARENA-OMNIVERSE-OPENUSD-AND-XR-SYSTEMS-RESEARCH-2026-12-24.md)

---

**Decision summary:** Movement-centred spatial computing is the primary applied research direction. OpenXR/Monado, OpenUSD/glTF and Blender form the standards-led investigation baseline; Godot and Bevy remain comparative engines; Omniverse/Isaac remain optional industrial comparators. Begin with a local-first, non-headset Movement Record Workbench. No software, device, package, market position or deployment is approved by this programme document.


## 18. Microsoft Labanotation Suite — specific upstream audit

The phrase “Microsoft labannotation suite” resolves to Microsoft's **LabanotationSuite**, a public repository in the Microsoft Applied Robotics Research Library. It is directly relevant and should be added to the movement-technology shortlist, but its stated scope is narrower than a general dance-notation or whole-body movement platform.

### 18.1 What the suite contains

The repository describes a robot-gesture authoring system supporting the 2018 paper *Describing Upper-Body Motions Based on Labanotation for Learning-from-Observation Robots* (International Journal of Computer Vision, DOI: 10.1007/s11263-018-1123-1).

Its documented components are:

- **KinectReader:** Windows application using Kinect v2 to capture upper-body joint data; optional RGB video and audio capture.
- **KinectCaptureEditor:** timeline-oriented editing/trimming of joint sequences and associated audio/video.
- **LabanEditor:** Python application that loads joint CSV, offers algorithmic keyframe extraction options, lets a human select/modify keyframes, and exports gesture JSON plus chart/diagram images.
- **MSRAbot simulation:** browser-hosted robot simulation that consumes gesture JSON.

The documented KinectReader output contains a timestamp and 25 Kinect v2 joints, with XYZ camera-space coordinates and tracking state (untracked, inferred or tracked). This is useful provenance/quality information. The manual documents Windows 10 64-bit, Kinect v2, Kinect SDK 2.0+ and OpenCV 3.4.3 as its tested baseline.

### 18.2 Scope and limitations

Microsoft's own FAQ states that the capture system addresses **upper-torso movement**, not the complete human skeleton. The project is explicitly framed around service-robot gestures, not a complete Labanotation editor for dance, whole-body choreography, archival notation or all LMA domains.

Therefore:
- It is a valuable reference implementation and dataset/workflow precedent.
- Its algorithmic keyframe extraction is assistive; the editor retains human selection and modification.
- Its Kinect v2 / Windows 10 baseline is legacy hardware/software and must be lifecycle-audited before any experiment.
- The browser-based MSRAbot simulator is a reference component, not a reason to adopt browser/JavaScript as WARENA's native application substrate.
- Its JSON gesture representation should not be assumed to be a universal Labanotation interchange format.
- MIT licensing is indicated by the repository, but each dependency, dataset, model, asset and media file still requires separate rights review.

### 18.3 Disposition for WARENA

**ADOPT AS A RESEARCH REFERENCE; DO NOT ADOPT AS THE COMPLETE MOVEMENT PLATFORM.**

Use it to inform:
1. a staged capture → timeline edit → keyframe review → notation/gesture export workflow;
2. preservation of sensor timestamps, coordinate conventions and tracked/inferred/missing joint states;
3. human correction of algorithmically proposed keyframes;
4. a test fixture for comparing upper-body movement representations;
5. an audit of legacy Kinect v2 dependencies and data portability.

Do not make Kinect v2 a procurement recommendation. First compare contemporary RGB-D/IMU/optical capture options and public/synthetic datasets. A future capture backend must expose sensor metadata and uncertainty while keeping the annotation/notation model independent of the sensor.

### 18.4 Adjacent Microsoft research and tools

- **Azure Kinect Body Tracking SDK / Microsoft Research skeletal tracking:** relevant historical RGB-D body-tracking research; hardware/SDK lifecycle and redistribution must be checked.
- **Kinect Studio / Visual Gesture Builder:** historical recording, tagging and gesture-detection workflow; not equivalent to Labanotation authoring.
- **MoveBox:** Microsoft Research publication/toolbox for mapping captured motion to Rocketbox avatars; relevant to retargeting and visualisation, not notation semantics.
- **EASEL:** research on assisted video/gesture annotation and segmentation; useful for timeline annotation workflow comparisons, not a Labanotation system.

These should be tracked as distinct products/papers, with exact repositories, versions, licences and hardware support checked before any implementation.

### 18.5 Primary sources

- Microsoft LabanotationSuite repository: https://github.com/microsoft/LabanotationSuite
- Microsoft LabanotationSuite documentation: https://microsoft.github.io/LabanotationSuite/
- KinectReader manual: https://microsoft.github.io/LabanotationSuite/GestureAuthoringTools/KinectReader/
- Microsoft Applied Robotics Research Library: https://github.com/microsoft/AppliedRoboticsResearchLibrary
- Ikeuchi et al. (2018), DOI: https://doi.org/10.1007/s11263-018-1123-1
- Microsoft Research — Azure Kinect skeletal tracking: https://www.microsoft.com/en-us/research/project/skeletal-tracking-on-azure-kinect/
- Microsoft Research — MoveBox: https://www.microsoft.com/en-us/research/publication/movebox-democratizing-mocap-for-the-microsoft-rocketbox-avatar-library-2/
- EASEL gesture annotation paper: https://www.ruizlab.org/wp-content/uploads/2023/05/EASEL-Easy-Automatic-Segmentation-Event-Labeler.pdf

**Research consequence:** Microsoft's LabanotationSuite is the strongest directly relevant existing software lead identified in this pass. It demonstrates that capture, temporal editing, keyframe extraction, human review, Labanotation-derived gesture output and robot simulation have been integrated in one research workflow. Its upper-torso/robotics scope is a useful starting precedent, not the target scope for GENJE's whole-body movement, dance notation, LMA, cultural archives or performer-led creative practice.
