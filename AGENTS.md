# WARENA contributor and agent instructions

## Scope and authority
- Read `README.md`, `GOVERNANCE.md`, `CONTRIBUTING.md`, `SECURITY.md`, and the relevant architecture/runbook before proposing changes.
- Shared ecosystem terminology and decisions belong to the [FELOH Corpus](https://github.com/donfelohke/Black-Afrika); WARENA owns its systems implementation and operational evidence.
- Consult the [WARENA Systems Engineer skill](https://github.com/donfelohke/Black-Afrika/blob/main/skills/warena-systems-engineer/SKILL.md) as guidance, not proof of access or capability.

## Engineering safeguards
- Prefer reproducible, inspectable, local-first and repairable approaches.
- State hardware, operating system, package, network, privilege, and version assumptions.
- Separate proposed, configured, tested, deployed, and independently reproduced states.
- Never claim reproducibility or recovery success without recorded commands and observed results.
- Treat disk, boot, encryption, routing, firewall, and network changes as potentially disruptive. Use a recovery plan and explicit operator awareness before production changes.
- Never commit secrets, private keys, customer data, or sensitive host/network details.

## Change control
- Inspect current files and tests first; preserve existing work.
- Use a focused branch and pull request for substantive changes.
- Include validation commands, observed results, failure modes, rollback/recovery notes, and unknowns.
- Do not write directly to `main`, bypass review, or claim deployment without evidence.


## Public copy and editorial standard
- Apply the [FELOH Public Copy & Editorial Standard](https://github.com/donfelohke/Black-Afrika/blob/main/standards/communication/SHOW-DONT-TELL-COMMUNICATION-AND-PRODUCTION-SYSTEM-2026-12-29.md) to public summaries, repository descriptions and project updates.
- Keep this repository's specialist facts, evidence and maturity authoritative here; link to the shared standard rather than duplicating it.
- Use the WARENA / GRIT register: Use precise engineering language: workload, system boundary, design decision, dependencies, reproducibility record, validation and operational constraints. Libre-first and local-first are principles, not guarantees. Never promote research or a proposed capability as implemented or deployed.
- Do not invent outcomes, metrics, credits, capabilities, permissions, releases or deployment status.
- Use focused branches and pull requests; preserve provenance and human review boundaries.
