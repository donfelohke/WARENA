# WARENA Research Dossier

## Software-Defined Vehicles & Software-Defined Everything

**Research baseline:** 2 December 2026  
**Status:** RESEARCH / ARCHITECTURE COMPARISON — NOT AN AUTOMOTIVE IMPLEMENTATION OR SAFETY CASE

> A software-defined vehicle is a vehicle whose capabilities and lifecycle increasingly depend on software architecture, compute platforms, networked electronic systems and controlled software updates. Software does not replace physical engineering: hardware, timing, energy, thermal limits, functional safety and cybersecurity remain decisive.

## 1. Research thesis

Software-Defined Vehicles (SDVs) are a useful case study in a wider Software-Defined Everything (SDx) transition. They expose hard versions of problems that also occur in general-purpose computing: hardware abstraction, distributed services, reproducible builds, secure updates, lifecycle support, software provenance and control over long-lived devices.

WARENA should study automotive platforms as a comparative domain, not assume that a desktop-oriented Guix stack can be transplanted into a safety-critical vehicle. The most useful output is a map of reusable engineering principles, mature upstream projects and boundaries where automotive assurance requirements are materially different.

## 2. SDV architecture

A contemporary SDV architecture commonly includes:

| Layer | Responsibilities | Engineering concerns |
|---|---|---|
| Physical platform | Sensors, actuators, ECUs, processors, power and thermal systems | Hardware variants, environmental qualification |
| Compute topology | Domain controllers, central computers, zonal controllers | Partitioning, bandwidth, fault containment |
| Operating systems | Automotive Linux, RTOS, hypervisors | Scheduling, isolation, lifecycle |
| Middleware | Service discovery, communication, vehicle abstraction | Determinism, versioning, interoperability |
| In-vehicle networks | CAN/CAN-FD, LIN, Automotive Ethernet | Latency, segmentation, fault handling |
| Applications | ADAS, body, powertrain, cockpit, connectivity | Safety classification and requirements traceability |
| Development infrastructure | Cross-compilation, simulation, CI, hardware-in-loop | Reproducibility, traceability, test coverage |
| Update and operations | Signed updates, A/B deployment, rollback, diagnostics | Authenticity, availability, recovery, fleet governance |

The shift is not simply “replace hardware with software”. It is a move toward more consolidated compute, stronger hardware abstraction, service-oriented software, continuous lifecycle engineering and coordinated update mechanisms.

## 3. Upstream ecosystem — verified status snapshot

### 3.1 Automotive Grade Linux (AGL) and SoDeV

AGL announced the initial Software-Defined Vehicle (SoDeV) reference platform in May 2026 as part of the Ultimate Unagi Unified Code Base release. AGL describes SoDeV as a pre-integrated combination of its UCB with Linux containers, VirtIO, the Xen hypervisor, Zephyr RTOS and other Linux Foundation projects. The stated goal is to decouple software development from hardware availability and support development on automotive SoCs, virtual machines and cloud-based processor environments.

AGL also states that Ultimate Unagi uses Yocto Project Scarthgap 5.0.16 and has a two-year support period. These are upstream project statements; they do not establish that a particular AGL configuration is qualified for a particular vehicle.

Primary source: [AGL releases the SoDeV reference platform (13 May 2026)](https://www.automotivelinux.org/announcements/automotive-grade-linux-releases-open-source-sodev-reference-platform-for-software-defined-vehicles-and-welcomes-five-new-members/).

### 3.2 Red Hat In-Vehicle Operating System

Red Hat describes its In-Vehicle Operating System as an automotive Linux platform based on Red Hat Enterprise Linux and Automotive Stream Distribution. Its datasheet states that the product is certified as a Safety Element out of Context (SEooC) under ISO 26262:2018 to support ASIL-B applications on a defined set of target hardware platforms. The certified scope, assumptions of use, supported hardware and included APIs/components matter: this is not a blanket claim that arbitrary Linux applications become ASIL-B compliant.

The datasheet describes mixed-criticality support, SELinux, secure boot, image signing, rollback protection, LUKS encryption, long lifecycle support and A/B update readiness. It also states that customer image construction uses Red Hat-signed binary packages rather than arbitrary source-built packages. This commercial delivery model is an important point for WARENA's freedom and reproducibility comparison.

**Nissan relationship — wording correction:** Red Hat's 11 May 2026 announcement describes an engineering initiative and says Nissan is evaluating Red Hat In-Vehicle OS for its next-generation Scalable Open Software Platform / Central Vehicle Computer. It should not be described as a completed production selection or deployment unless a later primary source establishes that outcome.

Primary sources:
- [Red Hat In-Vehicle OS datasheet (20 May 2025)](https://www.redhat.com/en/resources/in-vehicle-operating-system-datasheet).
- [Red Hat and Nissan engineering initiative (11 May 2026)](https://www.redhat.com/en/about/press-releases/nissan-and-red-hat-co-engineer-future-software-defined-vehicles).

### 3.3 Eclipse SDV and Eclipse S-CORE

Eclipse SDV is a vendor-neutral open-source ecosystem, not one monolithic vehicle operating system. Its project landscape spans middleware, communication, orchestration, vehicle abstraction, tooling and related infrastructure.

Eclipse Safe Open Vehicle Core (S-CORE) targets the shared inner software layers for high-performance automotive ECUs: between hardware abstraction and platform APIs consumed by vehicle-function applications. Its published scope explicitly excludes those differentiating vehicle applications and off-board cloud services. Its project page describes work toward ISO 26262 functional safety and ISO/SAE 21434 cybersecurity alignment.

**Release-date correction:** the Eclipse project page lists S-CORE 1.0.0 with a release date of 14 December 2026. As of this dossier's 2 December 2026 baseline, that date is in the future. Therefore, 1.0.0 must be recorded as scheduled, not already released. The project is still incubating in the inspected project metadata.

Primary sources:
- [Eclipse S-CORE project scope and status](https://projects.eclipse.org/projects/automotive.score).
- [S-CORE governance and project scope](https://projects.eclipse.org/projects/automotive.score/governance).
- [S-CORE 1.0.0 release record](https://projects.eclipse.org/projects/automotive.score/releases/v1.0.0).
- [Eclipse SDV Landscape](https://projects.eclipse.org/projects/automotive.sdv-landscape).

### 3.4 Zephyr RTOS

Zephyr is an open-source real-time operating system for resource-constrained and embedded systems. Zephyr 4.5 was announced as generally available on 28 October 2026. The release announcement reports new TriCore and Hexagon architecture support, multimedia pipeline work, expanded networking and SPDX 3.0 SBOM generation that records source and build-profile information.

The release notes are evidence of upstream capability, not proof that a given ECU, board, driver or safety use case is qualified. The availability of an architecture port does not by itself establish automotive functional-safety certification.

Primary source: [Zephyr 4.5 release announcement (28 October 2026)](https://www.zephyrproject.org/zephyr-rtos-4-5-now-available-two-new-architectures-multimedia-pipelines-sboms-and-more/).

### 3.5 Other standards and projects to map

- **AUTOSAR Classic and Adaptive:** automotive software architecture standards and platform specifications; distinguish the profiles and their intended ECU/application classes.
- **Yocto Project:** embedded Linux build framework; a major upstream building block for AGL and other embedded distributions.
- **ROS 2:** robotics middleware; potentially relevant to robotics and research, but not a substitute for automotive safety architecture.
- **Xen and other hypervisors:** virtualization and partitioning options; assess interrupt latency, device assignment, fault containment and assurance evidence.
- **CAN, CAN-FD and Automotive Ethernet:** in-vehicle communication technologies with different bandwidth, timing and fault-model properties.

## 4. Architectural implications

### 4.1 Centralized and zonal compute

Architectures are moving from many function-specific ECUs toward a mix of domain controllers, central high-performance computers and zonal controllers. Zonal controllers can aggregate nearby sensors and actuators while central compute hosts higher-level services. The topology is not universal; vehicle platforms may retain distributed ECUs for cost, safety, timing or legacy reasons.

### 4.2 Real-time and mixed-criticality execution

Hard real-time and safety-related workloads need bounded timing, explicit resource budgets, fault containment and validated scheduling behaviour. An ordinary container or process sandbox is not automatically a safety partition. A desktop Linux distribution, Bubblewrap profile or successful unit test is not a functional-safety argument.

### 4.3 Secure lifecycle and OTA

A secure update design needs more than network delivery. At minimum, investigate:
- authenticated update metadata and signed payloads;
- key provisioning, rotation, revocation and recovery;
- anti-rollback and version policy;
- A/B or equivalent recoverable installation;
- power-loss and interrupted-update behaviour;
- dependency and compatibility management;
- fleet staging, observability and incident response;
- end-of-support and vulnerability-handling policy.

OTA should be treated as a safety- and security-relevant lifecycle operation, not as an unrestricted remote shell.

### 4.4 Software supply-chain integrity

Long-lived products need durable provenance: source revisions, licences, build inputs, compiler versions, generated SBOMs, signed artifacts, vulnerability status and update history. Reproducibility, traceability and binary authenticity are related but distinct properties; none alone proves the others.

### 4.5 Ownership and long-term maintenance

A vehicle can remain physically serviceable long after its original software supplier, cloud service or commercial subscription changes. Digital sovereignty therefore includes repairability, local functionality, documented interfaces, independent security maintenance and transparent end-of-support commitments.

## 5. WARENA architecture comparison

| WARENA capability | Automotive analogue | Reuse boundary |
|---|---|---|
| GNU Guix declarative configuration | Pinned development environments and reproducible toolchains | Strong for developer infrastructure; not an automotive-certified OS claim |
| GNU Shepherd | Service lifecycle supervision | Concepts may transfer; vehicle timing and safety requirements differ |
| Git and source pinning | Traceable source and configuration history | Reuse directly, with controlled access and signed release processes |
| Reproducible builds | Deterministic toolchains and artifact provenance | Useful objective; validate toolchain, hardware and build environment |
| Bubblewrap / namespaces / seccomp | Process isolation and least privilege | Useful for development tooling; insufficient as a complete safety partition |
| Human-approved change control | Engineering authorization and release governance | Transfer the governance principle; safety processes require domain-specific evidence |
| Guix generations / rollback | Recoverable system updates | Conceptual analogue only; automotive update strategy needs power-loss, safety and fleet validation |
| IKAI local sensing | Driver-facing and context-aware interaction | Privacy principles transfer; sensing and driver-distraction constraints are additional |
| GENJE interface design | Human-centred cockpit interaction | Transfer design research, not safety certification |

### WARENA's practical role

WARENA should concentrate on:
1. reproducible development and CI environments;
2. open-source component and licence evaluation;
3. source/build provenance and SBOM workflows;
4. edge and local-first infrastructure;
5. human-governed automation and approval boundaries;
6. comparative testing of embedded Linux and RTOS ecosystems.

Do not start by designing a new vehicle operating system. First study AGL SoDeV, Yocto, Zephyr, Eclipse S-CORE and the relevant automotive standards.

## 6. Research work packages

| Work package | Question | Deliverable |
|---|---|---|
| SDV-01: platform comparison | What do AGL SoDeV, Red Hat In-Vehicle OS and Eclipse S-CORE actually provide? | Capability, licence, governance and delivery comparison |
| SDV-02: build systems | Where do Yocto and Guix differ in embedded image construction and provenance? | Reproducibility and maintenance comparison |
| SDV-03: real-time | Which workloads require RTOS, Linux PREEMPT_RT, hypervisor partitioning or dedicated controllers? | Workload-to-platform matrix |
| SDV-04: OTA | How are signing, anti-rollback, A/B update and interrupted recovery handled? | Threat model and update lifecycle review |
| SDV-05: supply chain | What evidence is generated by SPDX 3.0, build attestations and signed artifacts? | SBOM/provenance workflow |
| SDV-06: governance | How do project governance and commercial support affect long-term autonomy? | Upstream and lifecycle risk register |
| SDV-07: human interface | What privacy, accessibility and driver-distraction constraints apply? | IKAI/GENJE interface research brief |

## 7. Explicit exclusions

This dossier does not:
- select or certify an automotive platform for production;
- claim WARENA's Guix workstation stack is suitable for safety-critical vehicle control;
- treat containers as a replacement for a safety case or certified partitioning;
- claim Nissan has completed production selection or deployment of Red Hat In-Vehicle OS;
- claim Eclipse S-CORE 1.0.0 had shipped by 2 December 2026;
- claim a Zephyr architecture port is a safety certification;
- initiate vehicle, ECU, OTA or embedded deployment.

## 8. Source and evidence register

| Source | Date / state | Use in this dossier |
|---|---|---|
| AGL SoDeV announcement | 13 May 2026 | Initial SoDeV platform composition and Ultimate Unagi |
| Red Hat In-Vehicle OS datasheet | 20 May 2025 | Product scope, SEooC/ASIL-B statement, supported hardware and update model |
| Red Hat–Nissan announcement | 11 May 2026 | Engineering initiative and evaluation wording |
| Eclipse S-CORE project pages | Checked 2 Dec 2026 | Scope, incubating status and scheduled 1.0.0 date |
| Zephyr 4.5 announcement | 28 Oct 2026 | TriCore/Hexagon, multimedia and SPDX 3.0 release features |
| Eclipse SDV Landscape | Checked 2 Dec 2026 | Project discovery and ecosystem map |

Source claims should be rechecked before being used in a later dated decision. Vendor announcements establish what the vendor announced; they do not independently establish customer deployment, certification scope beyond the cited certificate, or WARENA qualification.

---

**WARENA · GRIT · LIBRE TECHNOLOGY · DIGITAL SOVEREIGNTY**

**Freedom Is a System.**  
**ONLY NAKEBUSEN TRANSACTS.**
