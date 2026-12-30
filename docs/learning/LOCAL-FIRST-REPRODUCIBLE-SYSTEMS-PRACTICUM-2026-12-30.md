# Local-First Reproducible Systems Practicum

**Programme ID:** WARENA-LFRS-001  
**Domain authority:** WARENA-Digital — Engineering & Technology  
**Status:** WORKING PRACTICUM DESIGN · EXECUTION EVIDENCE REQUIRED  
**Maintainer:** WARENA programme maintainer (appointment not implied)  
**Review cadence:** After each workload qualification; otherwise every six months or when the pinned toolchain changes.  
**Shared design contract:** [FELOH Subject Design & Knowledge Progression Standard](https://github.com/donfelohke/Black-Afrika/blob/main/docs/FELOH-SUBJECT-DESIGN-AND-KNOWLEDGE-PROGRESSION-STANDARD-2026-12-30.md)

## Purpose

This practicum is the engineering application pathway for the Black-Afrika [GNU Philosophy & African Digital Sovereignty Research Dossier](https://github.com/donfelohke/Black-Afrika/blob/main/docs/GNU-PHILOSOPHY-AND-AFRICAN-DIGITAL-SOVEREIGNTY-RESEARCH-DOSSIER-2026-12-30.md). It treats the GNU four freedoms as a capability test: can the learner run, study, modify and share the software, and can they actually build, operate, recover and maintain the resulting system?

Build the ability to specify, reproduce, inspect, operate and recover a bounded local-first computing workload. This pathway uses GNU Guix as the preferred reproducibility environment where appropriate, with Nix interoperability treated as a separate comparison rather than a second mandatory stack. Reuse upstream packages and documentation; do not recreate established tools.

## GNU freedom and dependency pre-lab

Before selecting the workload, choose one software component and determine whether it is free software under the [GNU definition](https://www.gnu.org/philosophy/free-sw.html). Record the exact licence, version, source availability, upstream, modification route, redistribution conditions, build inputs, firmware/hardware dependencies and external services. Distinguish a free-software licence from zero price, public availability, open standards and digital public goods qualification. Do not infer a project's licence from its name or from a repository-level licence alone.

**Output:** a four-freedom checklist, source/provenance record, dependency boundary and unresolved-rights list. This is a learning exercise, not legal advice or a certification.

## Learning outcomes

Learners should be able to:
- describe a workload and its user, boundary, dependencies and failure conditions;
- distinguish declarative configuration, package identity, source provenance and a reproducible result;
- record an immutable or otherwise verifiable toolchain baseline;
- reproduce a bounded environment in an isolated test context;
- test offline behaviour and recovery without risking a production host;
- produce an evidence-backed engineering decision and handover record.

## Concepts

1. Workload and stakeholder requirements before technology selection.
2. Operating-system, package, service, application and data boundaries.
3. Declarative configuration, channels/inputs, revisions, derivations and provenance.
4. Local-first and offline behaviour; network independence is a property to test, not a slogan.
5. Backup, snapshot, rollback and disaster recovery as distinct controls.
6. Security updates, trust roots, threat models and maintenance ownership.
7. Interoperability and exit paths; avoid hidden cloud, telemetry or DRM dependencies.

## Materials

Use the local [Foundations](../FOUNDATIONS.md), [Technology Constitution](../TECHNOLOGY-CONSTITUTION-2026-11-17.md), [Quality & Assurance](../QUALITY-AND-ASSURANCE-2026-12-03.md), [WGRP-001 Guix baseline programme](../research/WGRP-001-GUIX-BASELINE-PACKAGE-INVENTORY-2026-12-24.md), and the WGRP-002/003/004 specifications linked from the [documentation index](../README.md). Record exact source revisions and distinguish upstream documentation from WARENA's own decisions.

## Tools

- GNU Guix and its official documentation; use a pinned channel description or other recorded revision.
- Git, shell, checksums and a plain-text change/evidence log.
- An isolated VM, disposable machine or dedicated test profile; never experiment on a production host.
- Network controls for an offline test; a separate networked test for updates and dependencies.
- Existing upstream test, build and package-inspection tools selected for the workload.

Record tool versions, host/VM details, configuration revision, inputs, commands, outputs, errors and deviations. Nix may be used for a bounded interoperability comparison; it is not a reason to duplicate the Guix baseline.

## Guided practice

### Exercise 1 — Workload and boundary

Choose one non-critical workload (for example, a text-processing task or a local documentation site). Identify users, inputs, outputs, data sensitivity, dependencies, expected behaviour and failure consequences.

**Output:** workload statement, system-boundary diagram and requirements traceability table.

### Exercise 2 — Baseline and provenance

In a disposable environment, record the Guix version, channel configuration/revision and installed package inventory. Inspect the source and licence of one dependency. Do not claim reproducibility from a package name alone.

**Output:** baseline manifest, provenance record and dependency/licence note.

### Exercise 3 — Reproduce

Recreate the same bounded environment from the recorded inputs in a second clean test context. Compare declared inputs and observed outputs. Explain any non-determinism or environmental differences.

**Output:** reproduction log, diffs and unresolved variance list.

### Exercise 4 — Offline and recovery tests

Disconnect the test environment from external networks and exercise only the workload's stated offline requirements. Then test a documented recovery path using disposable data. Do not equate a snapshot with a verified backup.

**Output:** offline test record, recovery steps, observed result and failure analysis.

### Exercise 5 — Handover

Ask another person to reproduce the workload using only the record. Capture questions, missing assumptions and corrective changes.

**Output:** reviewed runbook and handover record.

## Assessment

A reviewer checks:
- stakeholder requirements are traceable to acceptance tests;
- system boundary and trust assumptions are explicit;
- inputs and toolchain revisions are recorded;
- reproduction occurs in a clean second context;
- offline claims are supported by a defined test;
- backup/recovery claims include an executed restore test;
- failures, deviations and unresolved risks are disclosed;
- the runbook supports independent handover.

Thresholds must be derived from the selected workload and stakeholders; do not invent universal performance or recovery targets. A successful build is not proof of production qualification.

## Progression

- **Curiosity:** map a familiar workload and its dependencies.
- **Competence:** complete the five exercises in an isolated environment and pass review.
- **Independent work:** own a workload specification, reproducible configuration, tests, runbook and recovery evidence.
- **Institutions:** maintain upstream contribution practices, release provenance, security response, succession and operational support with named owners and resources. This is a target, not a claim of current institutional capacity.

## Real-world application

Potential applications include local workstations, community networks, small organisations, educational labs, offline-capable services and recoverable infrastructure. Select the workload from a real stakeholder need and qualify it before deployment. **WARENA is engineering capability; ONLY NAKEBUSEN TRANSACTS commercially.**

## Review record and open work

For each run, create a dated record containing programme ID, learner, reviewer, workload, commit/revision, host boundary, materials, tool versions, test plan, raw outputs, deviations, failures, assessment, remediation and next review date. The first pilot must be reviewed before this practicum is described as validated.
