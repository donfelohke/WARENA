# WARENA Architecture

**Status:** Architecture orientation · governed by WARENA-00 charter pending adoption.

## Purpose

WARENA designs, assembles, operates and evolves computational systems that people can understand, control, maintain, repair and carry forward. The architecture is capability-led: requirements and workloads determine system boundaries and technology choices.

## Governing references

- [WARENA-00 — First-Principles Charter](WARENA-00-FIRST-PRINCIPLES-CHARTER-2026-12-24.md) — proposed governing purpose, principles, decision rules and boundaries; adoption pending.
- [WARENA-01 — Requirements and Capability Model](WARENA-01-REQUIREMENTS-AND-CAPABILITY-MODEL-2026-12-24.md) — workload discovery, capability domains and acceptance criteria.
- [Technology Constitution](TECHNOLOGY-CONSTITUTION-2026-11-17.md) — binding technology and software-freedom policy.
- [Validation discipline](VALIDATION.md) and [evidence status](EVIDENCE-STATUS.md) — claim-to-evidence requirements.

## Fundamental capability domains

1. People, authority and governance.
2. Compute and execution.
3. Information, storage and provenance.
4. Communication and networking.
5. Services and integration.
6. Security, privacy and trust.
7. Physical infrastructure, energy and repair.
8. Operations, recovery and continuity.

These are connected review domains, not a requirement to create eight separate products or subsystems.

## Architecture method

For each workload:

1. Identify users, activities and consequences of failure.
2. State functional, quality, freedom, security, privacy, physical and continuity requirements.
3. Define acceptance criteria and test methods before selecting components.
4. Inspect mature upstream projects and existing systems; include doing nothing as an option.
5. Define system boundaries, interfaces, dependencies and trust assumptions.
6. Select the least complex option that satisfies the requirements and existing policy.
7. Record implementation, test, qualification and operational evidence separately.
8. Document maintenance ownership, migration, replacement and recovery.

## Implementation lifecycle

1. **Inventory:** hardware, firmware, software, data, network and operational constraints.
2. **Design:** requirements, boundaries, interfaces, trust model and decisions.
3. **Construct:** configuration and integration from traceable inputs.
4. **Validate:** static checks, isolated builds, runtime, security, integration and recovery tests.
5. **Operate:** updates, monitoring proportionate to purpose, incident handling and maintenance.
6. **Continue or retire:** backup, restore, migration, replacement and knowledge transfer.
7. **Evidence:** exact revisions, commands, conditions, results, limitations and responsible reviewers.

## Technology selection

GNU Guix, GNU/Linux, Guile, RDE, GNUstep, X.Org, XLibre, Btrfs, Podman and other candidates are implementation options, not the purpose of WARENA. The Technology Constitution governs binding policy. Every adoption must have a workload, bounded responsibility, provenance, dependency review, validation plan and replacement path.

## Ecosystem interfaces

- **FELOH Corpus:** shared terminology, governance and decision provenance.
- **GENJE:** creative and embodied practice; WARENA may supply computing and performance infrastructure.
- **IKAI:** reflective-computing research, subject to its own privacy, physical and human-authority boundaries.
- **NAKEBUSEN:** sole commercial and transaction interface; customer records do not belong in this repository.

## Status discipline

A document is not an implementation. A configuration file is not proof it evaluates or builds. A successful build is not proof of runtime correctness. A successful deployment is not proof of recovery. Record each maturity level separately and retain failed, skipped and unknown results.

## Documentation authority and evidence

Read [repository-wide documentation reconciliation](WARENA-DOCUMENTATION-RECONCILIATION-2026-12-24.md) for document precedence, status interpretation and cross-document maintenance. The [Technology Constitution](TECHNOLOGY-CONSTITUTION-2026-11-17.md) remains binding. The WARENA-00 charter is proposed and not yet adopted; WARENA-01 is an initial requirements framework. Historical research remains useful as dated evidence, not automatically as current upstream truth.

