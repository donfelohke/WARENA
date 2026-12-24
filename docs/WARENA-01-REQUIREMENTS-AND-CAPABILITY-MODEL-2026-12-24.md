# WARENA-01 — Requirements and Capability Model

**Status:** INITIAL CAPABILITY FRAMEWORK · 24 December 2026  
**Authority:** WARENA · subordinate to WARENA-00 charter pending adoption  
**Maturity:** CONCEPT / RESEARCH FRAMEWORK; workload baselines and qualification targets not yet established

## 1. Purpose

This document translates WARENA's first-principles charter into a practical model for discovering requirements, selecting architecture and qualifying systems. It is not a product catalogue, service promise or implementation inventory.

The unit of planning is:

**User or community → activity → workload → requirement → capability → system boundary → candidate component → acceptance test → evidence.**

A technology is selected only after the requirement and acceptance test are understood.

## 2. Requirement classes

| Class | Question | Examples |
|---|---|---|
| Functional | What must the system do? | Compute, edit, store, communicate, render, publish |
| Quality | How well must it do it? | Latency, availability, throughput, usability |
| Freedom and control | What must the user be able to control? | Inspect, modify, export, replace, leave |
| Security and privacy | What must be protected and from whom? | Credentials, personal data, service integrity |
| Continuity | What happens when something fails? | Backup, restore, rollback, offline operation |
| Operational | Who maintains it and how? | Inventory, monitoring, updates, incident response |
| Physical | What constraints come from the material world? | Power, heat, space, repair, connectivity |
| Governance | Who can decide and authorise? | Ownership, permissions, review, consent |

Requirements should be specific, testable and traceable. Avoid vague requirements such as "secure", "fast", "sovereign" or "reproducible" without a threat model, workload, threshold or test method.

## 3. Capability domains

### A. People, authority and governance
- human decision authority and explicit approval;
- identity, roles and least-privilege delegation;
- consent, data ownership and access review;
- auditable changes and decision provenance;
- documentation, onboarding and succession.

### B. Compute and execution
- hardware and firmware inventory;
- operating-system installation and lifecycle;
- process, runtime and application execution;
- resource isolation and scheduling;
- device, display, audio, camera and input integration;
- build and development environments.

### C. Information and storage
- local files and portable formats;
- structured data and databases;
- metadata, provenance and versioning;
- backup, integrity checking and restoration;
- archival, export, migration and retention;
- secrets separation and key custody.

### D. Communication and networking
- wired and wireless connectivity;
- addressing, naming and service discovery;
- routing, firewalling and network segmentation;
- local communication and offline workflows;
- synchronization, replication and federation;
- remote access with explicit trust and authentication.

### E. Services and integration
- service definition, dependencies and lifecycle;
- stable interfaces and protocol compatibility;
- scheduling, automation and event handling;
- observability and operational status;
- deployment, update, rollback and retirement.

### F. Security and trust
- threat modelling and security boundaries;
- authentication and authorization;
- cryptographic identity and key management;
- sandboxing, isolation and privilege control;
- patching, vulnerability response and audit;
- incident handling and recovery.

### G. Physical infrastructure
- power source, quality and continuity;
- thermal management and environmental conditions;
- hardware serviceability and spare parts;
- device lifecycle and e-waste considerations;
- physical access and tamper assumptions.

### H. Operations and continuity
- asset and configuration inventory;
- documented runbooks and ownership;
- monitoring proportionate to purpose;
- tested backup, restore and rollback;
- capacity, performance and lifecycle planning;
- incident response, migration and succession.

## 4. Initial workload families

These are discovery categories. Their presence does not mean WARENA has qualified or committed to deliver them.

| Workload family | Required capabilities to investigate | Initial evidence |
|---|---|---|
| Personal workstation | Boot, compute, desktop, peripherals, storage, security, updates, recovery | Hardware inventory, host baseline, restore path, subsystem tests |
| Software development | Source control, toolchains, dependency pinning, builds, tests, artefacts | Clean checkout, build logs, dependency provenance, repeat run |
| Local server and edge | Services, networking, storage, access control, monitoring, power continuity | Topology, service checks, threat model, backup/restore |
| Data and knowledge work | File formats, databases, search, metadata, provenance, export | Sample dataset, integrity checks, export and migration tests |
| Creative and audiovisual work | Audio/video I/O, timing, rendering, device integration, media storage | Workload benchmark, latency and reliability observations |
| Reflective/spatial research | Sensors, local processing, display, privacy controls, human override | Component-level tests, data-flow map, consent and retention rules |
| Community infrastructure | Shared access, governance, federation, capacity, support, continuity | Stakeholder requirements, operating model, cost and risk study |

## 5. Cross-cutting acceptance criteria

Each workload receives a profile with explicit values and test methods for:

1. **Correctness:** required functions produce expected results.
2. **Performance:** defined workload meets agreed latency, throughput or resource limits.
3. **Availability:** required operating window and failure tolerance are stated.
4. **Offline behaviour:** dependencies and degraded-mode behaviour are known.
5. **Freedom and portability:** data export, configuration access and component replacement are demonstrated.
6. **Security:** threat model, access controls and security tests are recorded.
7. **Privacy:** data flows, collection, retention, disclosure and deletion are specified.
8. **Reproducibility:** inputs and build/configuration procedure are traceable and repeatable.
9. **Recovery:** restore and rollback procedures are exercised against stated objectives.
10. **Maintainability:** ownership, update path, documentation and replacement strategy exist.
11. **Physical suitability:** power, thermal, environmental and repair constraints are assessed.
12. **Cost and sustainability:** acquisition, energy, maintenance, support and end-of-life costs are considered.

No universal numerical thresholds are assumed. Set thresholds from actual workload and stakeholder needs.

## 6. Prioritisation method

Score candidate workloads only after discovery. Use a documented qualitative scale or measured values for:

- consequence of failure;
- number and importance of users affected;
- current pain or capability gap;
- feasibility with available hardware and skills;
- security, privacy and safety risk;
- cost and ongoing maintenance burden;
- dependency on external providers;
- reuse value across other workloads;
- ability to test and recover safely.

Do not use a composite score to conceal critical risks. Safety, privacy, authority and recoverability can be gating conditions rather than tradeable points.

## 7. Candidate reference target

The existing WARENA workstation research identifies an HP EliteBook 835 G8 / Ryzen 5 PRO 5650U as a candidate reference machine. This is a research reference only. Exact SKU, firmware, memory, storage, current operating system, condition and recovery path must be inventoried before qualification.

The first target should be deliberately bounded:
- read-only hardware and software inventory;
- verified backup and recovery media;
- non-destructive boot and device checks;
- isolated reproducible environment experiment;
- documented rollback;
- no live-host reconfiguration without explicit approval.

## 8. Requirements traceability record

For each requirement, record:

| Field | Description |
|---|---|
| Requirement ID | Stable identifier |
| Stakeholder/workload | Who needs it and for what activity |
| Statement | Specific requirement |
| Rationale | Why it matters |
| Priority | Critical / high / medium / low, with justification |
| Acceptance method | Test, inspection, analysis or demonstration |
| Threshold | Measurable pass condition, where applicable |
| System boundary | Components and external dependencies |
| Risk | Failure, security, privacy and operational implications |
| Candidate solution | Options, not an assumed decision |
| Evidence | Test record, source, commit and observation |
| Status | Proposed / accepted / implemented / verified / failed / superseded |
| Owner | Responsible maintainer or reviewer |

## 9. Open discovery questions

- Which actual workload should be qualified first?
- Who are its users and what would constitute failure for them?
- What data must remain local, exportable or private?
- What offline capability is essential?
- What recovery time and data-loss limits are acceptable?
- What hardware, power, connectivity and maintenance capacity are available?
- Which existing upstream systems already satisfy the requirements?
- Who will maintain and review the system after initial implementation?

## 10. Status

This framework establishes a consistent discovery and qualification method. It does not define final workload thresholds, approve specific technologies, or claim that any capability is implemented or tested.
