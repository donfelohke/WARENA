# WARENA-00 — First-Principles Charter

**Status:** PROPOSED GOVERNING ARCHITECTURE · 24 December 2026  
**Authority:** WARENA systems and infrastructure practice  
**Shared ecosystem governance:** FELOH Corpus  
**Commercial boundary:** ONLY NAKEBUSEN TRANSACTS  
**Maturity:** Charter proposal; review and adoption pending

## 1. Purpose

WARENA is the practice of designing, assembling, operating and evolving computational systems that people can understand, control, maintain, repair and carry forward.

WARENA exists to increase human and community capability through durable computing and infrastructure. It does not exist to maximise the number of technologies adopted, produce a proprietary operating system for its own sake, or recreate mature upstream projects without a demonstrated need.

**Freedom Is a System.** Freedom must be reflected in ownership, interfaces, permissions, data custody, operational control, repair, migration and the ability to leave.

## 2. The problem WARENA addresses

Computational capability is often constrained by systems that users cannot inspect, repair, reproduce, migrate or govern; by unnecessary dependence on remote services; by undocumented operational knowledge; by fragile configurations; and by a mismatch between technical complexity and the capacity to maintain it.

WARENA addresses these constraints by assembling existing technology into coherent, documented, testable and recoverable systems, and by developing missing components only where evidence establishes a need.

## 3. Intended outcomes

WARENA aims to enable:

1. **Personal computing:** usable, maintainable and user-controlled workstations and devices.
2. **Reliable infrastructure:** servers, edge systems, storage, networks and local services with explicit operational boundaries.
3. **Reproducible environments:** traceable source, configuration, dependencies, builds and system state.
4. **Data custody and continuity:** user-controlled information, portable formats, backup, restoration and archival.
5. **Secure operation:** least privilege, explicit trust, bounded interfaces and tested incident/recovery procedures.
6. **Creative and research computing:** dependable environments for audiovisual work, livecoding, movement research, spatial computing and local inference.
7. **Community capability:** infrastructure that can be understood, shared, maintained and governed without assuming permanent dependence on one person or provider.
8. **Sustainable practice:** clear scope, honest capability claims and responsible handover.

These are intended outcomes, not claims that the capabilities are already implemented.

## 4. Non-negotiable principles

### 4.1 Human authority
People retain authority over goals, consequential decisions, permissions, identity, publication and use of their data. Automation may assist within explicit, bounded and revocable permissions; it does not acquire independent authority.

### 4.2 User freedom and software freedom
Prefer software and hardware interfaces that permit inspection, modification, sharing, replacement and exit. Record licence obligations, nonfree firmware, proprietary interfaces and other exceptions honestly. A licence label alone does not establish practical user freedom.

### 4.3 Sovereignty and custody
The responsible person or community must know who controls systems, credentials, data, keys, infrastructure and decision rights. Avoid dependencies that make essential operation contingent on an unaccountable provider.

### 4.4 Local utility and graceful disconnection
Essential functions should remain useful during loss of internet or external services wherever the workload permits. Network access is a capability with explicit dependencies, not an unexamined assumption.

### 4.5 Interoperability and replaceability
Prefer documented protocols, portable data formats and stable interfaces. Components should be replaceable without requiring wholesale recreation of the system.

### 4.6 Reproducibility and provenance
Record exact sources, revisions, configuration inputs, dependencies, toolchains, commands, outputs and validation results. Reproducibility is a demonstrated property, not an adjective.

### 4.7 Security and privacy
Apply least privilege, data minimisation, isolation appropriate to risk, secure defaults, explicit trust roots and reviewable access. Threat models must reflect the actual deployment and people affected.

### 4.8 Reliability, recovery and continuity
Design for failure. Maintain tested backups, restoration procedures, rollback paths, documentation and succession arrangements. A backup that has not been restored is not proven recovery.

### 4.9 Maintainability and restraint
Prefer the smallest system that satisfies the requirements. Reuse mature upstream projects; do not add dependencies, services, languages or layers without a defined responsibility and maintenance owner.

### 4.10 Evidence and accountability
Distinguish research, concept, implementation, test, qualification and operation. Preserve failed tests, uncertainty and superseded decisions. Never claim more than the evidence supports.

### 4.11 Repairability and material responsibility
Consider hardware serviceability, component availability, power, cooling, lifecycle, energy use and end-of-life handling alongside software architecture.

### 4.12 Human and community succession
Document knowledge so that systems can outlive their original author. Avoid architectures whose safe operation depends on undocumented personal expertise.

## 5. Fundamental system model

WARENA evaluates systems across eight connected domains:

1. **People and governance:** authority, roles, consent, policy, accountability and succession.
2. **Compute and execution:** hardware, firmware, operating systems, runtimes, processes and applications.
3. **Information and storage:** filesystems, databases, metadata, provenance, backup and archives.
4. **Communication:** links, networks, naming, discovery, protocols, federation and synchronization.
5. **Services and integration:** interfaces, service lifecycle, orchestration, automation and dependencies.
6. **Security and trust:** identity, authentication, authorization, isolation, cryptography and threat models.
7. **Physical infrastructure:** energy, cooling, devices, repair, physical access and environmental constraints.
8. **Operations and continuity:** inventory, configuration, observability, maintenance, incident response, migration and recovery.

These domains are a requirements and review model, not a mandate to build a separate product or subsystem for each.

## 6. Architecture decision rules

For each proposed component or technology, document:

- the user, workload and problem being served;
- the required capability and acceptance criteria;
- alternatives, including doing nothing;
- upstream maturity, maintenance, licence and provenance;
- system boundary, interfaces and dependencies;
- hardware, energy, network, privilege and data assumptions;
- offline behaviour and external service dependencies;
- security and privacy implications;
- build, test, operational and maintenance costs;
- portability, replacement and exit path;
- failure modes, recovery and rollback;
- evidence required to promote its maturity status.

Select the least complex option that satisfies the verified requirements. A preferred technology is not automatically the correct technology for every workload.

## 7. Technology policy and implementation

The Technology Constitution remains the detailed authority for binding WARENA technology policy, including its native-first and JavaScript-exclusion rules. This charter does not silently repeal or weaken that policy.

Technology choices must nevertheless be workload-led and evidence-based. GNU Guix, GNU/Linux, Guile, RDE, GNUstep, X.Org, XLibre, Btrfs, Podman and other candidates are evaluated as means to meet requirements, not as the purpose of WARENA.

No technology becomes an approved dependency merely because it appears in a research document or stack register. Adoption requires a documented decision and proportionate qualification.

## 8. Scope and boundaries

- **WARENA:** systems engineering, computing infrastructure, technical research, implementation and operational evidence.
- **NAKEBUSEN:** the ecosystem's sole commercial and transaction interface. WARENA does not create a separate checkout or imply a service commitment.
- **IKAI:** reflective-computing research, subject to its own human-authority, privacy and physical-interface boundaries.
- **GENJE ZA WARENA:** creative, audiovisual and embodied practice; WARENA may provide infrastructure without absorbing the creative practice.
- **FELOH Corpus:** shared canon, cross-project terminology, governance and provenance.

Customer records, secrets, credentials and private keys do not belong in this repository.

## 9. Maturity and evidence

Use the repository's evidence vocabulary and validation discipline. At minimum distinguish:

- **CONCEPT:** an idea or defined direction.
- **RESEARCH:** source review, comparison or investigation.
- **SPECIFIED:** requirements or design documented.
- **IMPLEMENTED:** source/configuration exists and its implementation is identified.
- **BUILT:** a specific build completed with retained evidence.
- **PROTOTYPE:** controlled execution observed and documented.
- **QUALIFIED:** defined acceptance criteria passed for a specific target and conditions.
- **LIVE:** currently operating in a named environment with operational and recovery evidence.
- **DEPLOYED:** a recorded deployment with target, revision, result and rollback path.
- **UNKNOWN / NOT TESTED / FAILED / SUPERSEDED:** use when those states accurately describe the evidence.

Do not infer one state from another. A green documentation workflow is not a system qualification.

## 10. Goals and measures

WARENA should measure outcomes rather than activity volume. Candidate measures include:

- proportion of critical systems with complete, current inventories;
- proportion of critical configurations with pinned and traceable inputs;
- successful independent reconstruction of selected environments;
- successful restore tests against defined recovery objectives;
- number and severity of unowned external dependencies;
- documented offline capability for essential workflows;
- time and steps required to replace a critical component;
- security findings, remediation status and access-review coverage;
- proportion of operational procedures exercised by someone other than the original author;
- maintenance effort and energy/resource cost relative to delivered capability.

Baselines, targets and measurement methods must be established before reporting numerical progress. Do not invent targets or metrics.

## 11. Change governance

Substantive changes follow a focused branch and pull request. Decisions that alter shared FELOH canon are linked to the FELOH Corpus. WARENA-specific implementation and evidence remain authoritative here.

Every material decision records context, options, rationale, consequences, owner/reviewer, date, status and supersession path. Preserve historical evidence; do not silently rewrite past claims.

No live-host, production-network, destructive storage, boot, firewall or deployment change is authorised by this charter. Such work requires explicit scope, operator awareness and a tested recovery path.

## 12. Initial programme sequence

1. Adopt and reconcile this charter with existing governance and the Technology Constitution.
2. Build a requirements-to-capabilities map from actual workloads and intended users.
3. Audit existing systems, upstream projects, documents, decisions and evidence.
4. Establish a reference architecture and decision register.
5. Qualify one recoverable workstation as the first bounded engineering target.
6. Extend to services, networks, storage, research and community infrastructure only as requirements and evidence justify.

## 13. Open questions before adoption

- Which workloads and users are the first qualification priorities?
- What are the initial service and recovery objectives for the reference workstation?
- Which responsibilities require a named maintainer or operational owner?
- Which existing policies require explicit reconciliation with this charter?
- Which measures can be collected without introducing intrusive monitoring?

## 14. Adoption status

This document is a proposed governing charter submitted for review. It does not itself amend the FELOH Corpus, change the Technology Constitution, establish an organisation, grant commercial authority, configure infrastructure or certify any system as operational.

**Proposed governing statement:** WARENA exists to make computational capability understandable, controllable, maintainable, reproducible, recoverable and transferable—under human authority.
