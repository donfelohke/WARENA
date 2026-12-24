# WARENA — MAVERIK Historical Revival and VR Microkernel Feasibility Programme

**Date:** 2026-12-24  
**Status:** HISTORICAL RESEARCH / FEASIBILITY PROGRAMME  
**Scope classification:** Revival research is historical; any execution is limited to a separately authorised prototype.  
**Implementation:** No revived kernel, port, build, benchmark, hardware qualification or deployment is claimed.

## 1. Purpose

Investigate whether the historical MAVERIK VR microkernel has a technically defensible modern research or prototype path. Recover the original architecture and evidence before proposing a modern design. The programme must be willing to conclude that preservation as historical research is the correct outcome.

This programme supplements, and does not replace, WARENA's existing research record: `WARENA-NEXT-GNUSTEP-DEVA-MAVERIK-DESKTOP-AND-SPATIAL-ARCHITECTURE-RESEARCH-2026-12-03.md`. Preserve that record and its historical DEVA/DEVA3/GNU-MAVERIK terminology distinctions.

## 2. Questions

- What exactly was MAVERIK, and what problem and period did it address?
- Which original papers, theses, source archives, binaries, demos and institutional records survive?
- What was the kernel boundary, component model, scheduling approach and device model?
- Which VR workloads and latency assumptions shaped the design?
- What hardware, graphics, tracking and input interfaces did it depend on?
- What licence and third-party dependencies apply to surviving source?
- What remains technically meaningful against modern microkernels and XR runtimes?
- Can any prototype be built and evaluated without unsafe host modification or unsupported claims?

## 3. Evidence recovery

Create a primary-source register:
- original publications and technical reports;
- author/institutional records and archived project pages;
- source-code repositories and release archives;
- build instructions, dependency manifests and licences;
- demonstration videos and contemporary evaluations;
- later scholarly histories and citations.

Record exact version, date, archive location, retrieval date, checksum where possible, rights status and confidence. Distinguish contemporary documentation from later recollection. A missing source is an unresolved gap, not permission to reconstruct undocumented details as fact.

## 4. Architecture reconstruction

Document only what sources support:
- kernel and user-space boundary;
- address spaces, protection and capability model;
- IPC and service composition;
- scheduling and real-time assumptions;
- memory and resource management;
- graphics/display pipeline;
- tracking and input devices;
- audio/haptics if present;
- fault handling and recovery;
- networked/multi-user functions if present.

Separate original MAVERIK architecture from any proposed modern redesign.

## 5. Modern comparative systems

Compare relevant systems by actual requirements rather than branding:

| System | Comparison purpose |
|---|---|
| seL4 | Capability model, formal verification and isolation |
| L4Re | L4-family microkernel environment and user-space services |
| QNX Neutrino | Commercial real-time microkernel architecture |
| Fuchsia Zircon | Modern microkernel-derived system architecture |
| GNU Hurd / Mach lineage | Historical and translator-based operating-system comparison |
| Monado / OpenXR | XR runtime/API layer, not a microkernel substitute |
| Linux PREEMPT_RT | Practical real-time Linux baseline, not a microkernel |

Do not compare a kernel directly with an XR API as though they occupy the same architectural layer.

## 6. VR workload requirements

Define candidate workloads before selecting architecture:
- motion-to-photon latency and variance;
- display refresh and frame deadlines;
- tracking update rates and timestamp quality;
- sensor-to-render scheduling;
- input and haptic response;
- audio synchronisation;
- memory pressure and resource isolation;
- device hotplug and failure recovery;
- multi-process and multi-user workload isolation.

For each measurement, state hardware, clock source, sample count, p50/p95/p99, maximum, dropped frames and uncertainty. Do not import generic latency targets without tying them to a stated headset, display, tracking and interaction workload.

## 7. Prototype boundary

A future prototype, if separately approved, should be a bounded user-space or virtualised experiment first. It must not modify or deploy to the user's primary host. Define:
- disposable test environment;
- pinned source and dependency versions;
- build recipe and reproducibility evidence;
- synthetic or non-sensitive input data;
- minimal device scope;
- explicit rollback and isolation;
- test harness and acceptance criteria;
- human approval before any hardware or host-level action.

No implementation begins solely because this feasibility document exists.

## 8. Work packages

| ID | Work package | Deliverable |
|---|---|---|
| MAV-01 | Historical reconstruction | Source-backed chronology and bibliography |
| MAV-02 | Source, licence and dependency archaeology | Recoverability and rights report |
| MAV-03 | Architecture reconstruction | Original system/component diagrams |
| MAV-04 | VR workload analysis | Workload and timing requirements |
| MAV-05 | Modern comparative study | Layer-correct comparison matrix |
| MAV-06 | Security and isolation analysis | Threat model and boundary assessment |
| MAV-07 | Prototype specification | Disposable test design and acceptance criteria |
| MAV-08 | Feasibility decision | Preserve, abandon, or request bounded prototype authorisation |

## 9. Decision criteria

Proceed to a prototype only if:
1. primary historical evidence is sufficient to describe what is being revived;
2. source and dependency rights are understood;
3. a specific technical hypothesis survives comparison with modern alternatives;
4. the prototype has a bounded, safe and reproducible test environment;
5. acceptance criteria and rollback are explicit;
6. separate authorisation is obtained.

Otherwise preserve the historical research and document why revival is not justified.

## 10. Relationship to WARENA, IKAI and GENJE

WARENA owns systems and kernel research. IKAI and GENJE may provide future spatial/embodied workloads, but neither is evidence that MAVERIK is suitable. OpenXR/Monado, graphics engines, motion capture and spatial interfaces remain separate application/runtime layers. Any architecture must identify the interfaces between them.

**Decision status:** historical feasibility programme documented. No prototype execution, implementation, procurement or deployment is authorised by this document.
