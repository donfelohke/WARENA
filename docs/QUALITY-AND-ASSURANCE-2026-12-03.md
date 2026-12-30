# WARENA — engineering quality and technical publication assurance

**Review date:** 2026-12-03  
**Purpose:** ensure that architecture, research, software and infrastructure documentation can be independently understood, reproduced and maintained.

## Technical publication model

Separate documents by maturity and purpose:

- **Research note:** question, prior art, method, evidence and uncertainty.
- **Architecture record:** requirements, constraints, components, interfaces and trade-offs.
- **Decision record:** context, options considered, decision, consequences and revisit trigger.
- **Implementation guide:** prerequisites, exact steps, expected output and recovery.
- **Reference:** versioned configuration, API, hardware or protocol facts.
- **Runbook:** operator actions, safety checks, observability and rollback.
- **Validation report:** environment, commit, commands, results, logs and limitations.

Never describe a proposal as implemented, a build as reproducible, or a component as supported without corresponding evidence.

## Engineering gates

1. Identify mature upstream projects, standards and existing components before proposing new implementation.
2. Record upstream URL, exact revision, licence, local patch delta and maintenance status.
3. Pin toolchains and dependencies where reproducibility requires it.
4. Build from a clean checkout in a documented environment.
5. Validate configuration evaluation and runtime behaviour separately.
6. Record hardware, kernel, display stack, firmware and relevant environment details.
7. Test failure, recovery, rollback and data-preservation paths.
8. Publish known limitations and untested configurations.

## Documentation and navigation

Organise the technical library by domain: GNU/Linux foundations; Guix and reproducible systems; services and configuration; display servers and window management; storage and distributed filesystems; networking; compute/HPC/edge; hardware; security and recovery. Provide a landing page for each domain and link conceptual explanations to procedures and reference pages.

## Specific validation priorities

- **dwl-guile:** compiler/dependency checks, clean build, Guile module loading, configuration evaluation, REPL interaction and compositor/runtime tests in a suitable environment.
- **home-service-dwl-guile:** channel provenance, package evaluation/build, service configuration, activation, source selection and rollback.
- **WARENA core:** reproducible build evidence, infrastructure runbooks, upstream register and explicit qualification gates for compute services.

These are required work items, not claims that tests have already passed.

## Release evidence

For each tested artifact record: repository and commit SHA; upstream revision; toolchain; host and target environment; exact commands; exit status; relevant logs; test coverage; known failures; reviewer; and date. A green CI badge must link to the workflow run and must not imply broader hardware compatibility than was tested.

## Policy boundary

Remain libre-first, local-first and interoperable. Reuse mature upstream work and honour its creators. Avoid cloud lock-in, telemetry, DRM and unnecessary web runtimes. Document justified exceptions rather than treating preferences as undocumented assumptions.

## Cross-document control · 24 December 2026

Apply the [repository-wide documentation reconciliation](WARENA-DOCUMENTATION-RECONCILIATION-2026-12-24.md) when reviewing claims across research, architecture, qualification plans and runbooks. A documentation check validates document structure or links only; it does not qualify a package, host, service, recovery path or deployment. Preserve the exact evidence level and date for every claim.

## Subject design and capability progression · 30 December 2026

Apply the [FELOH Subject Design & Knowledge Progression Standard](https://github.com/donfelohke/Black-Afrika/blob/main/docs/FELOH-SUBJECT-DESIGN-AND-KNOWLEDGE-PROGRESSION-STANDARD-2026-12-30.md) to substantive WARENA research programmes, architecture learning materials, implementation guides and technical training. Each subject must connect concepts, materials, tools, practice, assessment, real-world application and further references, and identify progression from curiosity to competence, independent work and maintainable institutional capability.

For each workload, retain the WARENA requirements chain: stakeholder/activity → workload → requirement → capability → system boundary → candidate component → acceptance test → evidence. Assessment must use declared acceptance criteria, actual test records, failure cases and recovery evidence. Do not substitute a tool list, architecture proposal or successful build for demonstrated operational competence. Thresholds must come from real workload and stakeholder requirements, not invented universal targets.

The Corpus portfolio audit records sampled findings; WARENA remains authoritative for engineering evidence and qualification. **ONLY NAKEBUSEN TRANSACTS.**
