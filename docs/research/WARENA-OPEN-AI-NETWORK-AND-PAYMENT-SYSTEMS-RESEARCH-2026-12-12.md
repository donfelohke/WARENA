# WARENA — Open AI, Decentralised Networking and Digital Payment Systems Research

**Document ID:** R-WAR-OPEN-SYSTEMS-2026-12-12  
**Date:** 12 December 2026  
**Status:** RESEARCH / COMPARATIVE PROGRAMME  
**Authority:** WARENA technical research and engineering evidence. Shared taxonomy and provenance remain with FELOH Corpus.  
**Governing rules:** LIBRE-FIRST · LOCAL-FIRST · DO NOT RECREATE WHEELS.

## 1. Purpose

Consolidate three connected but technically distinct research fronts: free/libre and genuinely open AI/ML systems; decentralised networking and naming systems including GNUnet; and privacy-preserving digital payment systems including GNU Taler.

The programme does not assume one technology can replace another. It does not select a model, network, wallet, payment provider or production stack.

## 2. AI/ML freedom: evaluate the complete system

A model's downloadable weights are not sufficient evidence that the complete system is free, open, reproducible or sovereign.

The Open Source Initiative's Open Source AI Definition 1.0 specifies four freedoms—use, study, modify and share—and identifies the preferred form for modifying a machine-learning system as including data information, complete training and inference code, and model parameters. Use this as a comparison baseline alongside the GNU Free Software Definition and the existing FELOH GPL governance decision.

### 2.1 Artefact-by-artefact freedom matrix

| Layer | Questions to record |
|---|---|
| Application and orchestration code | Is complete source available? Which licence? Are build inputs and dependencies available? |
| Model architecture | Is the architecture specified sufficiently to inspect and modify? |
| Weights / parameters | Are all relevant parameters available? Under what legal terms and technical access conditions? |
| Training data | Is provenance, composition, collection method, filtering, labelling and access documented? Can rights be exercised? |
| Training pipeline | Are preprocessing, training scripts, hyperparameters, evaluation and checkpoints available? |
| Inference runtime | Can the runtime be built and operated locally? What hosted or proprietary dependencies remain? |
| Evaluation | Are test sets, methods, limitations, bias and reproducibility documented? |
| Distribution | Can users copy, modify, redistribute and deploy without discriminatory restrictions? |
| Governance | Who controls releases, access, keys, telemetry and roadmap? |
| Hardware | What CPU, RAM, GPU/accelerator, storage, power and thermal envelope is required? |

Classify each system as: free software application; open-source AI system under OSAID; open weights; source-available; research-only; hosted proprietary service; or unknown. Do not use “open source” as a loose synonym for downloadable, gratis or inspectable.

### 2.2 Licence and rights controls

Keep distinct legal objects distinct: software source code and build scripts; model weights and parameters; training and evaluation datasets; documentation and publications; generated outputs and user inputs; trademarks and names.

GPLv3 is a candidate default for original WARENA software where its copyleft obligations fit the intended distribution model. AGPLv3 may be considered where network interaction is a relevant boundary. LGPL, Apache-2.0, MIT/BSD and other upstream licences may fit different libraries or compatibility needs. These are not interchangeable recommendations: inspect the actual licence, dependencies, linking, notices, patent clauses, network-use terms and redistribution obligations.

Do not assume GPL licensing of application code automatically licenses model weights, training data or generated outputs. Dataset rights, personal information, privacy, consent, database rights, provenance and access terms require separate review. A licence label does not prove that the licensor had authority to grant the rights.

### 2.3 Local-first evaluation

Use workload-specific tests:
- Offline installation and inference.
- Memory footprint and model quantisation effects.
- CPU-only and accelerator paths.
- Latency, throughput, energy use and thermal stability.
- Language and domain performance on disclosed evaluation sets.
- Retrieval and context-window behaviour.
- Data retention, telemetry and network egress.
- Reproducibility of model and runtime versions.
- Update, rollback and recovery.
- Security, prompt-injection resistance and permission boundaries.

Hardware candidates in the existing WARENA inventory are qualification targets, not proof of supported AI workloads. Record exact device, RAM, storage, accelerator, firmware, runtime, model quantisation and test conditions. Do not claim a model fits or performs acceptably without a measured run.

### 2.4 Research sequence

1. Inventory existing libre model runtimes, model families, datasets and evaluation tools.
2. Inspect source, licence, model card, data statement, release history and dependency tree.
3. Identify a small local workload with a clear success criterion.
4. Reproduce inference in a disposable, offline-capable environment.
5. Record quality, latency, memory, power, security and failure modes.
6. Evaluate training or fine-tuning only where a demonstrated gap justifies it.
7. Publish a system card and reproducibility record before recommending adoption.

## 3. Guix upstream research integration

The three Guix articles supplied for this research are routed through the existing Corpus dossier, which records their technical implications and evidence limits:

- Substitute and guix pull vulnerabilities: https://guix.gnu.org/en/blog/2026/guix-substitute-pull-vulnerabilities/
- Demystifying complex configurations: https://guix.gnu.org/en/blog/2026/demystifying-complex-configurations/
- Extending Guix: https://guix.gnu.org/en/blog/2026/extending-guix/
- WARENA/Corpus synthesis: https://github.com/donfelohke/feloh-corpus/blob/main/docs/research/WARENA-GUIX-FOUNDATION-SECURITY-CONFIGURATION-EXTENSIBILITY-RESEARCH-2026-12-12.md

Engineering rules: treat substitutes and channels as trust boundaries; verify supported security fixes and signing configuration; prefer native service types and typed configuration; use Guile extension mechanisms before inventing wrappers; retain exact channel, package and source provenance. This is not permission to change a host or deploy a custom substitute service.

## 4. Decentralised networking: compare by function and maturity

GNUnet is a protocol stack and research ecosystem, not a generic replacement for every network service. Its official documentation describes GNS as its most mature component; the November 2026 status page classifies GNUnet overall as early alpha, with other applications at differing development stages and known network-size and privacy limitations.

| System | Primary problem domain | Distinction to preserve |
|---|---|---|
| GNUnet / GNS | Decentralised network services and cryptographic naming | GNS is the mature entry point; other components remain in development |
| Tor | Onion routing and privacy-preserving network paths | Not a general decentralised application stack or naming replacement |
| I2P | Anonymous overlay networking and internal services | Different routing and application assumptions from GNUnet |
| libp2p | Modular peer-to-peer networking protocols | Developer framework; security and privacy depend on application and configuration |
| Matrix | Federated real-time communication | Federation and homeserver governance differ from fully peer-to-peer systems |
| XMPP | Federated messaging and presence | Encryption, federation and server operation depend on deployment |
| IPFS | Content-addressed data distribution | Content addressing is not anonymity, persistence or guaranteed availability |
| Syncthing | Peer-to-peer file synchronisation | Synchronisation is not a global naming, anonymity or payment system |

This is a category map, not a ranking. For each candidate record licence, protocol stability, active maintenance, security advisories, network size, discovery, NAT traversal, metadata leakage, offline behaviour, resource use, mobile support, interoperability and operational burden.

GNUnet should not be described as production-ready or strongly anonymous based on its design goals. Recheck the official status page and FAQ before any deployment decision.

## 5. Digital payments: compare the actual settlement model

GNU Taler is a privacy-preserving electronic payment system with a merchant/wallet architecture. It is not interchangeable with mobile money, bank transfers, card acquiring, Bitcoin, stablecoins or a decentralised network overlay.

| Family | Typical role | Questions before comparison |
|---|---|---|
| GNU Taler | Privacy-preserving electronic payments using merchant and wallet components | Exchange availability, currency support, merchant integration, wallet UX, cash-out, regulatory role and maturity |
| Mobile-money rails (e.g. M-Pesa) | Mobile-money account and merchant payment ecosystem | Provider terms, fees, API access, settlement, reversals, agent network and regulation |
| Bank transfer / open-banking interfaces | Account-to-account payment and settlement | Bank coverage, API standard, settlement timing, fees, consent and reconciliation |
| Card acquiring | Card-network acceptance through acquirers/processors | Fees, chargebacks, scheme rules, fraud and merchant eligibility |
| Cashu / ecash and Fedimint | Ecash or federated custody models | Custodian/trust model, mint or federation governance, redemption, liquidity and legal treatment |
| Bitcoin / Lightning | Public blockchain and payment-channel settlement | Volatility, liquidity, fees, custody, privacy, usability and local legal/tax treatment |
| Offline or voucher systems | Limited-value or deferred-connectivity payment | Double-spend controls, redemption, fraud, cash handling and issuer liability |

A candidate is not a Kenyan payment alternative merely because it can transfer value technically. Any real use requires current regulatory mapping, currency and redemption analysis, provider approval, security review, accounting, consumer protection and an explicit owner-approved business case.

### 5.1 Existing USSD/Taler work remains authoritative

The existing WARENA USSD/Taler/GNUnet feasibility document remains the source of record for that specific proposal. Preserve its distinction between order creation/status assistance and a genuine non-custodial wallet payment. Do not introduce a custodial wallet or claim GNUnet replaces M-Pesa. Any bridge remains a lab proposal until API, handoff, security, privacy and regulatory gates pass.

## 6. Shared qualification rubric

For every AI, networking or payment candidate record:
1. Exact upstream project, owner and source repository.
2. Current release, commit, maintenance activity and security advisories.
3. Licence and component-level rights.
4. Architecture and threat model.
5. Required hardware, network and external services.
6. Offline and local-first operation.
7. Interoperability and standards.
8. Privacy, metadata and data-retention behaviour.
9. Deployment, backup, update and recovery model.
10. Evidence of working use under intended conditions.
11. Total operating cost and skills burden.
12. Exit path, data portability and upstream contribution route.

Status labels: RESEARCH · PROPOSED · PROTOTYPE · VALIDATED · DEPLOYED · SUPERSEDED. A source review is not a benchmark; a passing test is not a production deployment.

## 7. Primary references

- Open Source Initiative, Open Source AI Definition 1.0: https://opensource.org/ai/open-source-ai-definition
- Open Source Initiative, OSAID FAQ: https://opensource.org/ai/faq
- GNU Free Software Definition: https://www.gnu.org/philosophy/free-sw.html
- GNU General Public License v3: https://www.gnu.org/licenses/gpl-3.0.html
- GNU Affero General Public License v3: https://www.gnu.org/licenses/agpl-3.0.html
- GNUnet documentation: https://docs.gnunet.org/latest/
- GNUnet status: https://docs.gnunet.org/latest/status.html
- GNUnet applications: https://www.gnunet.org/en/applications.html
- GNU Taler: https://taler.net/
- GNU Taler documentation: https://docs.taler.net/
- Existing WARENA USSD/Taler/GNUnet feasibility record: docs/FEASIBILITY-USSD-TALER-GNUNET-MOBILE-MONEY-2026-10-30.md
- Existing WARENA freedom-in-ML research: docs/research/WARENA-FREEDOM-IN-MACHINE-LEARNING-RESEARCH-2026-11-27.md

These references establish project descriptions and definitions, not WARENA adoption or a legal conclusion. Check current versions, security advisories and licences at implementation time.

**Next action:** select one narrow offline AI workload and one networking/payment use case for evidence-led lab qualification; do not combine them into a single platform by assumption.
