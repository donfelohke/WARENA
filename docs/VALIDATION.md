# WARENA — Validation discipline

**Status:** ENGINEERING EVIDENCE CONTRACT · reviewed 6 December 2026  
**Purpose:** prevent architecture intent, upstream existence, successful CI or a partial test from being presented as a stronger operational claim than the evidence supports.

## 1. Claim-to-evidence ladder

| Claim | Minimum evidence | Does not prove |
|---|---|---|
| **DOCUMENTED** | Versioned source document and named scope | Implementation or operation |
| **UPSTREAM EXISTS** | Official upstream release/tag/commit and verification date | Guix package availability or local use |
| **PACKAGE AVAILABLE** | Exact Guix channel/revision and package resolution result | Installed package |
| **BUILT** | Exact source revision, toolchain, environment, commands, exit status and retained logs | Runtime correctness |
| **PROTOTYPE** | Controlled execution, test conditions, observed results and limitations | Production readiness |
| **HOST QUALIFIED** | Exact host identity (redacted publicly), configuration, subsystem test matrix and recovery evidence | General compatibility across other hosts |
| **LIVE** | Named operational host/service, resolved configuration, dated observation, service checks, owner/operator and tested recovery path | Unbounded reliability or support for untested configurations |
| **DEPLOYED** | Explicit deployment record, target, revision, date, rollout result and rollback path | Successful recovery unless recovery was exercised |

Do not skip levels. An upstream release is not an installed dependency; a package resolution is not a build; a build is not a runtime test; CI is not a host qualification; deployment is not proof of recovery.

## 2. Required validation record

For each material test, record:

- repository, branch and exact commit SHA;
- component and upstream source URL, tag/commit and licence;
- Guix channel names and exact revisions, where applicable;
- host/target class, hardware IDs and OS/kernel/toolchain versions;
- prerequisites and environment variables (with secrets redacted);
- exact commands and working directory;
- exit status, relevant logs and test output;
- expected result versus observed result;
- failures, deviations, skipped tests and known limitations;
- recovery/rollback procedure and whether it was actually exercised;
- date, operator/reviewer and evidence location.

Do not publish serial numbers, private IPs, MAC addresses, tokens, credentials, customer data or other sensitive host details.

## 3. Test classes must remain separate

1. **Static/documentation checks:** syntax, links, formatting, policy and metadata.
2. **Source/package checks:** upstream provenance, package resolution, dependency and licence review.
3. **Build checks:** clean checkout, pinned inputs, build logs and artifact identity.
4. **Runtime checks:** startup, normal operation, error paths, resource use and shutdown.
5. **Integration checks:** interfaces and interactions with the actual neighbouring components.
6. **Security checks:** threat model, privilege boundaries, adversarial tests and vulnerability handling.
7. **Recovery checks:** backup restoration, generation rollback, service recovery and data preservation.
8. **Operational checks:** monitoring, maintenance, update process, incident response and retirement.

A green documentation workflow validates only the checks that workflow actually runs. State the workflow name, run URL, commit and scope; do not turn it into a blanket quality or deployment claim.

## 4. Minimum subsystem gates

- **Guix foundation:** exact hardware inventory, independent backup and restore, installer provenance, hardware matrix, pinned channels, reproducible configuration and demonstrated generation rollback. See Gate A; it remains NOT EXECUTED until evidence is recorded.
- **Desktop/session:** clean build, login/logout, application launch, graphics/input, audio/display, accessibility, suspend/resume, failure recovery and rollback. Do not promote a window manager or desktop to LIVE on build success alone.
- **Network/services:** topology, access controls, firewall behaviour, service health, restart/recovery, backup and exposure review.
- **Storage/backup:** integrity checks plus a representative restore; snapshots on the same device are not independent backups.
- **Agents/AI:** explicit opt-in, least privilege, capability boundaries, read-only baseline, prompt/tool injection threat model, audit trail, revocation and human approval for consequential actions. No unrestricted shell or secret access.
- **Hardware/edge:** exact device IDs, firmware/licence provenance, thermal/power behaviour, workload and environmental assumptions.

## 5. Public status vocabulary

Use the WARENA [Evidence Status vocabulary](EVIDENCE-STATUS.md) and [Stack Register](STACK-REGISTER.md). Each component row should expose unknowns instead of filling them with assumptions. Date upstream snapshots and re-check them before implementation or release.

## 6. Release and change-control requirements

A release or deployment proposal must identify scope, dependencies, risk, security implications, operator, user impact, backup/recovery path, acceptance criteria and rollback trigger. Destructive disk, boot, firmware, network or encryption operations require a separate explicit operator decision after preflight review.

No claim of customer availability, service-level commitment, hardware support, regulatory compliance or production operation may be inferred from a research dossier or passing CI run.

## 7. Open validation baseline

As of this review, this file defines the evidence contract; it does not attest that any WARENA host, compute service, desktop session, package stack or edge deployment has passed it. The Gate A plan explicitly records NOT EXECUTED. Keep missing results as **NOT TESTED / UNKNOWN**, not PASS.

## Cross-document control · 24 December 2026

Apply the [repository-wide documentation reconciliation](WARENA-DOCUMENTATION-RECONCILIATION-2026-12-24.md) when reviewing claims across research, architecture, qualification plans and runbooks. A documentation check validates document structure or links only; it does not qualify a package, host, service, recovery path or deployment. Preserve the exact evidence level and date for every claim.
