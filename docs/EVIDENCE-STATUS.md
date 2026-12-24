# WARENA — Evidence status vocabulary

**Reviewed:** 6 December 2026  
**Alignment:** FELOH Corpus maturity labels and WARENA [Stack Register](STACK-REGISTER.md).

Use the strongest status fully supported by retained evidence, not the most optimistic description.

| Label | Meaning | Minimum evidence |
|---|---|---|
| **LIVE** | Currently operating in a named environment | Host/service identity, resolved configuration, dated operational observation, service check and recovery path |
| **PROTOTYPE** | Built and run in a controlled environment | Exact revision, environment, commands, observed behaviour, test scope and limitations |
| **RESEARCH** | Investigation, source review or architecture study | Research question, method, sources, date and uncertainty |
| **CONCEPT** | Specified or proposed, with no demonstrated implementation | Scope, assumptions and open questions |
| **UNKNOWN** | Evidence is absent, stale, ambiguous or insufficient | State the missing evidence and the next verification step |
| **NOT TESTED** | A defined test has not been run | Test identifier or acceptance criterion and explicit not-run status |
| **FAILED** | A test was run and did not meet its acceptance criterion | Test environment, expected/observed result, evidence and remediation state |
| **SUPERSEDED** | A newer dated decision or evidence record replaces the current recommendation | Link to replacement and retain historical context |

## Prohibited inference

- Concept or design → LIVE.
- Upstream release exists → installed or supported.
- Guix package resolves → package built or host configured.
- Successful build → runtime correct.
- Green CI → production deployed.
- Successful deployment → recovery demonstrated.
- One host works → all hardware/configurations supported.
- A plan exists → action was executed.
- No reported failure → test passed.

## Evidence record

For each material claim, retain the repository/commit, upstream reference and revision, verification date, host/target, configuration, exact test, observed result, limitations and recovery evidence. Redact secrets and private machine identifiers from public records.

## Promotion and demotion

Promote a component only when every required criterion for the target status is evidenced. Demote or mark UNKNOWN when evidence becomes stale, the tested configuration changes, a dependency is withdrawn, or the operational observation can no longer be reproduced. Keep failed and superseded results visible; do not erase them to make a status table appear cleaner.

See [WARENA Validation Discipline](VALIDATION.md) for the claim-to-evidence ladder and release acceptance requirements.

## Repository-wide interpretation

Use [WARENA documentation reconciliation](WARENA-DOCUMENTATION-RECONCILIATION-2026-12-24.md) for cross-document precedence and interpretation of legacy labels. In particular, labels such as ADOPTED, RETAINED, CONDITIONAL and DEFERRED in technology registers describe decisions or candidate disposition only; they do not prove installation, build, runtime, qualification or deployment. Historical snapshots remain historical until source and target evidence are refreshed.

