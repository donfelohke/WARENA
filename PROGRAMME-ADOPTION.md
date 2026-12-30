# Programme adoption: WARENA

**Status:** Proposed engineering adoption profile. The authoritative programme charter is [Energy & Data Self-Determination Programme](https://github.com/donfelohke/Black-Afrika/blob/main/ENERGY-DATA-SELF-DETERMINATION-PROGRAMME.md).

## Scope

WARENA owns engineering research and implementation qualification for energy systems, cooperative communications, data infrastructure, distributed compute, federated intelligence, security and reproducible operations.

## GNU philosophy and digital sovereignty

WARENA applies the GNU four freedoms as an engineering capability test, not as a claim of GNU/FSF affiliation or a blanket rejection of every proprietary component. Evaluate whether users can run, study, modify and share software, then document the additional capabilities required for actual independence: source provenance, buildability, hardware/firmware access, energy, connectivity, repair, security, maintenance, migration, funding and accountable governance. The Black-Afrika [GNU Philosophy & African Digital Sovereignty Research Dossier](https://github.com/donfelohke/Black-Afrika/blob/main/docs/GNU-PHILOSOPHY-AND-AFRICAN-DIGITAL-SOVEREIGNTY-RESEARCH-DOSSIER-2026-12-30.md) is the shared research authority; WARENA retains engineering authority.

**Applied pathway:** [Local-First Reproducible Systems Practicum](docs/learning/LOCAL-FIRST-REPRODUCIBLE-SYSTEMS-PRACTICUM-2026-12-30.md) includes a GNU freedom and dependency pre-lab. No reproducibility, security, sovereignty or deployment claim is accepted without recorded tests and evidence.

## Engineering requirements

- GNU Guix first; Nix interoperability where required.
- Reuse upstream projects and documented standards; do not recreate functioning tools without evidence of need.
- Record hardware, operating-system, package, network and power assumptions.
- Prefer local-first and offline-capable services; document unavoidable external dependencies.
- Design for least privilege, recovery, degraded connectivity and maintainability.
- Measure energy, compute, storage and bandwidth costs.
- Separate research, proposal, prototype, implementation, validation and deployment claims.
- Never test disruptive power, storage, boot, network or encryption changes on production systems without authorisation and a recovery plan.

## Programme workstreams

P01 Energy; P03 Communications; P04 Data infrastructure; P05 Compute; P06 Federated intelligence. WARENA may provide engineering support to P02 Nuclear and P07 Territory research but does not replace competent regulators or legal authorities.

## Licensing

Preserve this repository's existing GPL-3.0 LICENSE. Apply GPL-3.0-only to new first-party software where the contributor controls the relevant rights. Use separate, explicit licences for manuals, hardware design files, datasets, model artefacts and third-party components. Do not assume the repository LICENSE covers third-party materials. Record SPDX identifiers and provenance; adopt REUSE only when file-level coverage can be validated.

## Coding and validation

Apply language-appropriate standards: Python PEP 8/257 with Ruff and tests; Rust rustfmt, Clippy and Cargo tests; ShellCheck and shfmt for shell; semantic and accessible web standards where relevant. Pin and review dependencies, validate configuration, keep secrets out of Git, and document exact test commands and observed results. Use CI checks proportionate to each component.

## Acceptance

An engineering change is accepted only when scope, assumptions, source provenance, licence, tests, security implications, rollback/recovery and known limitations are documented. A build is not called reproducible until independently repeated and compared.

**Boundary:** This file sets programme intent. It does not certify any hardware, energy installation, network, model or deployment.


## Programme-wide alignment · 30 December 2026

The integrated programme now has a 16-pillar architecture and linked work-package, governance, MEL, risk and standards registers in [Black-Afrika](https://github.com/donfelohke/Black-Afrika/tree/main/programmes/energy-data-self-determination). WARENA's specialist authority remains engineering and qualification.

### Required engineering work
- Model grid resilience and distributed generation as complementary options; do not presume grid replacement.
- Develop measured household, institutional and industrial critical-load profiles. Treat 48-hour autonomy as a defined critical-load design objective, not a universal battery size.
- Compare storage on usable energy, power, efficiency, degradation, safety, replacement, recycling and lifecycle cost.
- Integrate cooperative connectivity, lawful spectrum/backhaul, local services, offline continuity and operator economics.
- Evaluate local compute against energy, cooling, water, network, recovery, repairability and supply-chain constraints.
- Record manufacturing, repair, spares, workforce and vendor-exit requirements.

### Licence correction
For first-party software whose rights are controlled by the contributor, the canonical FELOH baseline is **GPL-3.0-only**. Preserve the repository's existing LICENSE and historical rights. AGPL/LGPL or other choices require a documented work-level decision; documentation, data, models, hardware and third-party dependencies remain separately licensed. This supersedes the earlier proposed GPL-3.0-or-later default in this adoption profile.

### Validation
Use the programme standards register. Report commands, tool versions, CI run URLs, observed results and limitations. A design, build or passing unit test does not validate field safety, grid compliance or operational reliability.


## Additional programme alignment · African Civilian Aerospace, Space & Autonomous Systems

WARENA's contribution to the [Black-Afrika civilian programme](https://github.com/donfelohke/Black-Afrika/tree/main/programmes/african-civilian-aerospace-space-autonomous-systems) is bounded to engineering methods, computing, electronics, embedded systems, reproducible data workflows, systems assurance, testing and maintainability.

- [Engineering contribution and safeguards](docs/AFRICAN-CIVILIAN-AEROSPACE-ENGINEERING-CONTRIBUTION-2026-12-30.md)
- [Civilian aerospace engineering research backlog](docs/AFRICAN-CIVILIAN-AEROSPACE-ENGINEERING-RESEARCH-BACKLOG-2026-12-30.md)
- [Black-Afrika research baseline and country evidence](https://github.com/donfelohke/Black-Afrika/blob/main/programmes/african-civilian-aerospace-space-autonomous-systems/RESEARCH-BASELINE-AND-SOURCE-REGISTER-2026-12-30.md)

### Engineering boundary

Black-Afrika retains programme-wide research, institutional and country-evidence authority. WARENA does not represent a government, regulator, aerospace manufacturer or flight operator. No aerospace prototype, qualification, flight activity, production capability or deployment is claimed by this adoption profile.

Before designing duplicate data infrastructure, ground facilities, training centres or incubation systems, review AfSA's existing surveys, the Africa–EU Space Partnership Programme, the Africa Business Innovation Lab and other documented initiatives. Reuse upstream tools and standards where appropriate; document gaps before proposing new engineering.

The programme is civilian and peaceful. Weapons engineering, missile systems, targeting, combat autonomy, weapon delivery and military drone operations are outside scope. Civilian safety, cybersecurity, privacy and authorised emergency applications remain subject to their own safety and legal reviews.


### Current programme evidence and coordination register

Use Black-Afrika's updated research records as the programme-wide evidence authority before proposing new engineering work:
- [AfSA institutional, programme and non-duplication audit](https://github.com/donfelohke/Black-Afrika/blob/main/programmes/african-civilian-aerospace-space-autonomous-systems/AFSA-INSTITUTIONAL-AND-CONTINENTAL-REPORT-AUDIT-2026-12-30.md)
- [National space law and regulatory register](https://github.com/donfelohke/Black-Afrika/blob/main/programmes/african-civilian-aerospace-space-autonomous-systems/INITIAL-NATIONAL-SPACE-LAW-AND-REGULATORY-REGISTER-2026-12-30.md)
- [Supplementary country profiles and governance findings](https://github.com/donfelohke/Black-Afrika/blob/main/programmes/african-civilian-aerospace-space-autonomous-systems/SUPPLEMENTARY-COUNTRY-PROFILES-AND-GOVERNANCE-FINDINGS-2026-12-30.md)

WARENA engineering proposals must state which existing AfSA/AESPP/JPO, national or regional assets and services they reuse or interoperate with; identify the verified gap; and record technical, regulatory, data-rights, lifecycle and maintenance dependencies. The existence of an agency, programme or policy is not evidence that a facility or service is operational. Do not design a replacement continental GNSS, EO registry, incubator, early-warning facility or ground network without a documented gap analysis and authority review.
