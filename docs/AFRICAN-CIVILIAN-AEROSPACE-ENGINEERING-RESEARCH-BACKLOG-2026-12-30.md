# WARENA — Civilian Aerospace Engineering Research Backlog

**Date:** 30 December 2026  
**Status:** Research plan and engineering boundary; no prototype or deployment is claimed.  
**Programme authority:** [Black-Afrika — African Civilian Aerospace & Space Capability Baseline](https://github.com/donfelohke/Black-Afrika/blob/main/programmes/african-civilian-aerospace-space-autonomous-systems/RESEARCH-BASELINE-AND-SOURCE-REGISTER-2026-12-30.md).

## 1. Engineering role

WARENA contributes systems engineering, computing, electronics, embedded systems, reproducible workflows, integration, testing and maintainability. Black-Afrika owns the continental evidence baseline and research conclusions. WARENA does not represent a government, regulator, space agency, manufacturer or flight operator.

## 2. Evidence-led engineering priorities

### E01 — Satellite and Earth-observation data systems
Research open geospatial formats, metadata, provenance, cataloguing, data ingestion, offline processing, reproducible transformations, uncertainty propagation and service interoperability. Do not assume imagery is openly licensed or unrestricted.

### E02 — Ground-segment computing
Study maintainable network, storage, compute, time synchronisation, observability, access control, backup, recovery and offline continuity architectures. Any facility-specific work requires authorised, non-sensitive information.

### E03 — Embedded electronics and instrumentation
Map publicly documented African capability in sensors, boards, power electronics, firmware, calibration, test fixtures, component sourcing, repair and lifecycle support. Separate design, assembly, manufacture and repair.

### E04 — Civilian robotics and UAS engineering
Study safe operating-domain definition, sensing, control interfaces, human oversight, failure handling, environmental robustness, maintainability and test methodology. Flight activity is out of scope without regulator approvals, qualified operators, airspace coordination and a documented safety case.

### E05 — Materials and production systems
Research composites, metals, machining, metrology, inspection, quality systems, supplier qualification and repair. Do not imply aerospace-grade certification from general industrial capability.

### E06 — Systems assurance
Develop reusable requirements traceability, interface control, configuration management, hazard analysis, verification planning, calibration records, test evidence and maintenance documentation.

## 3. Technology reuse

- Reuse established upstream software, standards and formats.
- GNU Guix first; Nix interoperability where technically justified.
- Prefer inspectable, reproducible, local-first tooling where feasible.
- Record imported components, supplier lock-in, firmware access, licensing, export restrictions and maintenance dependencies.
- Do not recreate an existing geospatial, telemetry, simulation or test tool without a documented gap analysis.

## 4. Proposed engineering experiments

| ID | Question | Candidate method | Acceptance evidence |
|---|---|---|---|
| W-AERO-01 | Can an EO data workflow be reproduced offline? | Public, openly licensed sample imagery; pinned toolchain; metadata and checksums | Repeated output comparison, provenance and licence audit |
| W-AERO-02 | How should geospatial pipelines express uncertainty? | Compare documented transformations and error propagation | Test fixtures, numeric results, limitations and peer review |
| W-AERO-03 | What is required for maintainable sensor instrumentation? | Literature and component/standards review | Calibration, traceability and lifecycle requirements |
| W-AERO-04 | What engineering evidence is needed for civilian robotics? | Standards and hazard-analysis review | Operating-domain definition, failure analysis and safety case outline |
| W-AERO-05 | What is the local supplier capability? | Use Black-Afrika verified industry directory | Process-level evidence for design, manufacture, assembly, test and repair |

These are candidate studies, not approved procurement or operational deployments.

## 5. Engineering evidence gates

Use the states: PROPOSAL → LITERATURE REVIEW → SIMULATION → BENCH PROTOTYPE → CONTROLLED TEST → INDEPENDENT REPLICATION → QUALIFICATION → AUTHORISED FIELD TRIAL → SUSTAINED OPERATION.

A state may be claimed only with dated records and acceptance criteria. Certification is issued only by the competent authority. A simulation does not prove flight safety; a prototype does not prove production readiness.

## 6. Safety and scope exclusions

Civilian purpose only. Exclude weapons, missile systems, weapon delivery, targeting, combat autonomy and military drone operations. Dual-use work requires a documented civilian use case, misuse analysis, legal/export-control review, safety case and independent approval. Do not publish enabling detail where risks cannot be bounded.

## 7. Initial sequence

1. Review AfSA's existing EO/geospatial and satellite-navigation infrastructure reports before designing duplicate tooling.
2. Map publicly evidenced African component, software, sensor and ground-system suppliers.
3. Select one low-risk, open-data civilian workflow.
4. Write requirements, threat model, hazard analysis and reproducibility plan.
5. Prototype only after the study has a named owner, resources and review.
6. Publish commands, versions, datasets, licences, measured results and limitations.

**Current status:** research backlog only. No WARENA aerospace prototype, certification, flight activity or deployment is claimed.

## 8. Existing continental initiatives to map before duplication

Black-Afrika's baseline records several active AfSA and Africa–EU initiatives that WARENA must assess before proposing parallel infrastructure:

- AfSA's 2026 baseline studies covering astronomy/space science, Earth observation, satellite communications and aerospace engineering.
- The AfSA / SatNav Africa Joint Programme Office survey of satellite-navigation and positioning infrastructure.
- The Africa–EU Space Partnership Programme (AESPP), including its Continental Innovation activity.
- The Africa Business Innovation Lab (ABIL), described by AfSA as a Kenya-based Earth-observation innovation and incubation initiative involving ESA and KSA.
- AfSA's December 2026 memorandum with RASCOM on satellite-communications cooperation.

Reference: [Black-Afrika initial research baseline and source register](https://github.com/donfelohke/Black-Afrika/blob/main/programmes/african-civilian-aerospace-space-autonomous-systems/RESEARCH-BASELINE-AND-SOURCE-REGISTER-2026-12-30.md).

For each initiative, record operator, funder, mandate, geographic coverage, programme dates, actual open calls, eligibility, delivered services, facilities, selected beneficiaries where public, funding commitments versus disbursements, technical outputs and independent evaluation. A published budget or announced hub is not proof of funds spent or a facility operating.

**Engineering decision rule:** do not build another data platform, incubation hub, training centre, satellite-navigation project or ground facility until the existing provision is mapped and a documented gap remains.

