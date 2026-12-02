# WARENA Research Dossier

## Software-Defined Vehicles & Software-Defined Everything

**RESEARCH BASELINE · 2 DECEMBER 2026 · ARCHITECTURE / EMBEDDED / SOVEREIGN COMPUTING**

### The vehicle becomes a continuously evolvable computing platform rather than a static mechanical product.

---

### Research thesis

Software-Defined Vehicles (SDVs) are a concrete instance of a larger technological transition: **Software-Defined Everything (SDx)**. The same architectural pressures that are reshaping vehicles — centralized compute, continuous software evolution, real-time constraints, long-lived ownership, and cybersecurity — also appear in networking, radio, infrastructure, robotics and manufacturing.

WARENA should treat SDVs as a high-signal case study for sovereign, libre-first, reproducible computing infrastructure that must operate under physical, safety and longevity constraints.

---

### 1. Software-Defined Vehicles (SDV)

An SDV combines multiple technological disciplines into a single, continuously maintainable system:

| Domain               | Function                                  |
| -------------------- | ----------------------------------------- |
| Automotive hardware  | Sensors, actuators, ECUs, processors      |
| Operating systems    | Vehicle computing and resource management |
| Middleware           | Communication between software components |
| Networking           | In-vehicle Ethernet, CAN, LIN             |
| Cloud infrastructure | Development, testing and deployment       |
| Cybersecurity        | Identity, isolation, integrity and trust  |
| OTA updates          | Remote software maintenance               |
| Data engineering     | Diagnostics, telemetry and analytics      |

The defining characteristic is that the vehicle’s behaviour is increasingly determined by software that can be updated, composed and reasoned about independently of the original mechanical product.

---

### 2. Technology stack and key open projects (status as of late 2026)

#### 2.1 Automotive Grade Linux (AGL)

- Collaborative Linux Foundation project focused on an open platform for software-defined vehicles.
- Released the initial **SoDeV (Software-Defined Vehicle) reference platform** in May 2026 as part of the “Ultimate Unagi” Unified Code Base release.
- Enables software-first development decoupled from specific hardware constraints; initial targets include Renesas Sparrow Hawk boards and cloud/VM environments.
- Latest stable release line includes Vibrant Vimba v22.0.0 (based on Yocto Project Wrynose).
- Strong emphasis on virtualization, safety and SoDeV architecture (featured at AGL AMM Europe 2026).

#### 2.2 Red Hat In-Vehicle Operating System

- Production-oriented Linux platform derived from Red Hat Enterprise Linux architecture.
- Achieved ISO 26262 ASIL-B certification as a Safety Element out of Context (SEooC), with mixed-criticality claims allowing safety-critical and quality-managed workloads on a shared kernel.
- Selected by Nissan as the foundation for its next-generation Central Vehicle Computer / Scalable Open Software Platform.
- Demonstrated mixed-criticality SDV solutions (AD/ADAS + digital cockpit) on Qualcomm Snapdragon Ride Flex platforms.
- Collaboration with Ferrous Systems to bring safety-qualified Rust toolchain support (Ferrocene) targeting general availability in 2027.

#### 2.3 Eclipse SDV / Eclipse S-CORE

- Open-source automotive ecosystem under the Eclipse Foundation.
- **Eclipse S-CORE** (Safe Open Vehicle Core) is the shared, safety-oriented onboard software platform for high-performance ECUs.
- Positioned as the first free and open-source platform focused on safety-critical automotive high-performance computing.
- Milestone releases through 2026; S-CORE 1.0 targeted for announcement in December 2026.
- Related projects include Eclipse Leda (Linux-based distribution integrating open components).
- Active community events (Munich Community Days, Seoul Meetup) and a published SDV Compendium covering architecture, safety, security and collaboration.

#### 2.4 Zephyr RTOS

- Scalable, open-source real-time operating system under the Linux Foundation.
- Strong growth in automotive and industrial embedded use.
- Zephyr 4.5 (October 2026) added Infineon TriCore (AURIX automotive MCUs) and Qualcomm Hexagon DSP support, multimedia pipelines, and SPDX 3.0 SBOM generation aligned with Cyber Resilience Act requirements.
- Expanding vendor support (TI full portfolio, Nordic, STMicroelectronics, etc.).
- Growing observability and runtime-monitoring ecosystem (Percepio Detect, Exein Runtime Agent).

#### 2.5 Additional foundational layers

- **AUTOSAR** — standardized automotive software architectures (Classic and Adaptive).
- **ROS 2** — robotics middleware increasingly relevant to autonomous and ADAS stacks.
- **Yocto Project** — the dominant method for building custom embedded Linux distributions used by AGL and many OEM platforms.
- **In-vehicle networking** — migration from dense CAN/LIN networks toward Ethernet-based zonal architectures.

---

### 3. Architectural implications

Five areas of particular importance:

1. **Compute decentralization → centralization / zonal architecture**  
   Movement from dozens of independent ECUs toward domain controllers and high-performance central computers with zonal gateways. This changes software deployment, isolation and update models.

2. **Real-time and mixed-criticality computing**  
   Predictable execution for safety-critical functions (braking, steering, sensing) coexisting with quality-managed workloads (infotainment, connectivity) on shared silicon. Requires isolation, scheduling guarantees and certified platforms.

3. **Software supply chains**  
   Reproducible builds, signed artifacts, secure boot, software bills of materials (SBOM), and long-term maintenance. Vehicles remain in service for 10–20+ years; the software foundation must be maintainable across that horizon.

4. **Distributed infrastructure**  
   Coordination between vehicle hardware, edge computing nodes, development/test infrastructure and cloud services. OTA pipelines, digital twins, continuous integration and remote diagnostics become first-class concerns.

5. **Long-term software ownership**  
   Who controls the software after the vehicle leaves the factory? Open platforms, transparent update mechanisms and the ability to replace or extend components without vendor lock-in are central to digital sovereignty.

---

### 4. WARENA / IKAI / GENJE research connections

#### WARENA — GRIT (Infrastructure and computing sovereignty)

- Embedded Linux infrastructure and custom distribution construction (Yocto, Guix-based approaches).
- Reproducible automotive and industrial software builds.
- Edge computing and distributed systems architecture.
- Hardware–software integration under real-time and safety constraints.
- Libre-first development infrastructure that can be audited, rebuilt and maintained independently.

#### IKAI — REFLECTION (Human–machine interaction and sensing)

- Driver interfaces and ambient computing.
- Camera, sensor and multi-modal input integration.
- Context-aware interfaces that respect privacy and local computation.
- Reflective systems that make vehicle state observable and understandable to the operator.

#### GENJE — EXPRESSION (Creative and experiential computing)

- Automotive interface design and digital dashboards.
- Human-centred interaction patterns.
- Creative technology applied to mobility environments.

The same principles that guide WARENA’s general computing work — reproducibility, human authority over automated change, libre-first components, and clear institutional boundaries — apply directly to vehicle and embedded platforms.

---

### 5. Software-Defined Everything (SDx)

SDVs are one instance of a broader pattern:

- Software-Defined Vehicles
- Software-Defined Networking
- Software-Defined Radio
- Software-Defined Infrastructure
- Software-Defined Manufacturing
- Software-Defined Robotics
- Software-Defined Computing

**Critical distinction:** “Software-defined” does not mean hardware becomes irrelevant. Physical constraints, real-time behaviour, safety engineering, energy limits and long-term maintainability remain fundamental. The software layer must respect and expose these constraints rather than abstract them away.

---

### 6. Research and architecture priorities for WARENA

Recommended areas of focused investigation:

1. Comparative analysis of AGL SoDeV, Red Hat In-Vehicle OS, Eclipse S-CORE and pure Yocto-based approaches with respect to reproducibility, licence transparency and long-term governance.
2. Mapping of zonal and centralized compute architectures onto Guix/Shepherd-style declarative system models.
3. Secure, reproducible OTA and update pipelines that preserve human oversight and recovery paths.
4. Isolation and mixed-criticality techniques (containers, virtualization, scheduling) under libre and auditable toolchains.
5. Application of Bubblewrap / namespace / seccomp patterns and Guix generation rollback to embedded and automotive contexts.
6. Privacy-preserving local sensing and interface architectures relevant to IKAI.
7. Documentation of software supply-chain practices (SBOM, signing, reproducible builds) suitable for long-lived physical products.

---

### 7. Scope boundary

This document is a research and architecture baseline. It does not claim production readiness of any platform, does not initiate vehicle or embedded deployments, and does not modify legal or regulatory status. All findings are subject to independent verification against primary sources and laboratory qualification.

**WARENA · GRIT · LIBRE TECHNOLOGY · DIGITAL SOVEREIGNTY**

**Freedom Is a System.**  
**ONLY NAKEBUSEN TRANSACTS.**
