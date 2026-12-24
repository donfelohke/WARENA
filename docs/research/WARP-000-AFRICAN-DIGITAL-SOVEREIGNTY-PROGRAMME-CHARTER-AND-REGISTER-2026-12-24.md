# WARP-000 — African Digital Sovereignty Programme Charter and Execution Register

**Date:** 24 December 2026  
**Status:** RESEARCH PROGRAMME / GOVERNED WORK PLAN  
**Authority:** WARENA systems engineering; shared FELOH concepts remain in FELOH Corpus  
**Commercial boundary:** ONLY NAKEBUSEN TRANSACTS  
**Principles:** HUMAN AUTHORITY · LIBRE-FIRST · LOCAL-FIRST · INTEROPERABLE · REPAIRABLE · EVIDENCE-FIRST

## 1. Purpose

This programme investigates African-owned and locally operable digital infrastructure across community connectivity, decentralised networking, digital cash, payment interoperability, local-first services, community economic coordination and institutional governance.

The programme is not a proposal to replace national payment systems, create a new currency, issue tokens, become a payment service provider or operate public telecommunications. Its first outputs are research, architecture, evidence registers and isolated synthetic-data qualification plans.

## 2. Strategic context — 24 December 2026

New public developments require inclusion in the baseline:

1. Kenya's Ministry of Information, Communications and the Digital Economy announced on 17 November 2026 that Kenya joined the Digital Public Goods Alliance and the 50-in-5 campaign. The announcement also describes the National Open Source Programme Office and development of a national DPI Roadmap. This is policy context, not endorsement of WARENA.
   Source: https://ict.go.ke/kenyas-accession-digital-public-goods-alliance-and-50-5-campaign
2. The Communications Authority's current telecommunications market structure was established in April 2026 under a Unified Licensing Framework and includes Community Network and Services Provider and Micro Network and Service Provider licence categories.
   Source: https://www.ca.go.ke/market-structure
3. An IGF 2026 session transcript reported roughly 30 operational Kenyan community networks, 19 fully funded/licensed and six in process at the time of the presentation. The speaker also identified backhaul costs, capital expenditure, bookkeeping, security capacity and sustainability beyond 24 months as unresolved barriers. This is practitioner-reported, not an official census.
   Source: https://intgovforum.org/en/content/igf-2026-day-3-cr-8-lt-178-scaling-community-networks-in-africas-model
4. CBK published a draft National Payment System Policy and National Payment System Bill 2026 on 21 September 2026. The proposed Bill would repeal the existing National Payment System Act; it remains a draft unless enacted.
   Source: https://centralbank.go.ke/draft-national-payment-system-policy-and-national-payment-system-bill-2026/
5. The EAC inaugurated technical working groups on 24 August 2026 to implement its Cross-Border Payment System Masterplan, including governance, oversight and proposed PSP mutual-recognition work.
   Source: https://www.eac.int/press-releases/145-financial-sector/3582-eac-inaugurates-three-technical-working-groups-to-drive-implementation-of-regional-cross-border-payment-system-masterplan
6. PesaLink announced a PAPSS partnership on 27 February 2026, describing local-currency cross-border payment connectivity. Scheme availability and corridor status must be verified at institution level.
   Source: https://pesalink.co.ke/resource-center/media-center/pesalink-and-papss-unlock-termination-of-cross-border-payments-in-local-currencies-in-kenya
7. GNUnet 0.29 upstream status (November 2026) calls the project early alpha; GNS is most mature, while other components remain in development, with known privacy and network-scale limitations.
   Source: https://docs.gnunet.org/v0.29.x/status.html
8. GNU Taler v1.5 was announced in March 2026. The upstream exchange operator manual states that operating an exchange means operating a PSP and likely requires a bank licence and/or applicable financial regulation.
   Sources: https://www.taler.net/en/news/2026-03.html and https://docs.taler.net/taler-exchange-manual.html

## 3. Programme architecture

The research separates five domains:

| Domain | Function | Examples |
|---|---|---|
| Community access infrastructure | Physical access, power, backhaul, local operation | Community networks, Wi-Fi, fibre, licensed radio, solar/edge |
| Decentralised networking | Routing, peering, discovery, naming, secure channels | GNUnet/GNS, Yggdrasil, libp2p, WireGuard |
| Local-first services | Content, messaging, synchronisation, local records | Static/local web, Matrix/XMPP, Syncthing, local APIs |
| Community economic coordination | Offers, commitments, fulfilment, accounting, governance | Sarafu/CAV and synthetic commitment models |
| Regulated payment infrastructure | Fiat value, custody, settlement, interoperability | M-PESA, PesaLink, PAPSS, Mojaloop, GNU Taler via authorised operator |

No layer inherits another layer's legal authority or trust model. Networking is not money; accounting is not settlement; a voucher is not automatically legal tender; a payment API is not a currency.

## 4. Work package register

| ID | Work package | Current output | Status |
|---|---|---|---|
| WARP-001 | African digital sovereignty landscape | Parent comparative dossier and case/source register | DESK RESEARCH |
| WARP-002 | Decentralised networking qualification | Lab plan and candidate rubric | TEST PLAN — NOT EXECUTED |
| WARP-003 | Digital money and community economy | Taler/Sarafu/Cashu/Fedimint/rails comparison | DESK RESEARCH |
| WARP-004 | Payment interoperability | Parent dossier and EAC/PesaLink research | DESK RESEARCH; corridor verification pending |
| WARP-005 | Community infrastructure field studies | Kenya, Kilifi, national network and Turkana fieldwork design | DESK RESEARCH; no fieldwork |
| WARP-006 | Reference architecture and lab | Standalone local-first architecture and synthetic lab specification | PROPOSED; not built |
| WARP-007 | Regulatory and institutional review | Kenya CA/CBK/ODPC/EAC issue map | DESK RESEARCH; not legal opinion |
| WARP-008 | Market and economics | TAM/SAM/SOM methodology and unit-economics model | METHODOLOGY; no validated market forecast |

## 5. Work package dependencies

- WARP-001 supplies the source and actor landscape for all other work.
- WARP-007 is a gate for any public network service, payment activity, stored value or voucher redemption.
- WARP-002 qualifies network substrate candidates but cannot select a production design alone.
- WARP-003 defines monetary, voucher, custody and settlement semantics; it must remain separate from WARP-002.
- WARP-004 maps existing regulated rails and regional schemes; it should prefer integration over recreating settlement.
- WARP-005 validates local needs, operator capacity, governance and economics; desk research cannot substitute for consent-based fieldwork.
- WARP-006 combines only validated requirements into a synthetic-data lab architecture.
- WARP-008 uses verified site counts, costs, customer interviews and regulatory assumptions; no numeric market size is published until inputs exist.

## 6. Initial architecture hypothesis

- Physical networks and local services should retain utility when external Internet is unavailable.
- WireGuard is the conventional encrypted site-to-site baseline.
- Yggdrasil is an experimental overlay-routing candidate.
- libp2p is an application-level P2P framework, not a mesh IP router.
- GNUnet/GNS remains a strategic research candidate; GNS is the most mature GNUnet component, not proof that the complete stack is production-ready.
- Community exchange should be modelled as economic coordination and fulfilment, not automatically as fiat payment.
- GNU Taler should be studied with an authorised exchange/banking operator, not assumed to be a WARENA-operated wallet or PSP.
- Existing payment rails should be preferred for regulated fiat settlement.
- Human governance, auditability, recovery and explicit trust boundaries are architectural requirements.

## 7. Prototype boundaries

First technical prototype, if later authorised:
- disposable virtual network only;
- synthetic participants and non-redeemable test commitments;
- no KES token, real voucher, real wallet balance or real payment;
- no customer data, production credentials or live M-PESA/PSP APIs;
- no public routing, spectrum operation or service to third parties;
- reproducible source revisions, configuration and teardown;
- explicit threat model and human review.

Any move from isolated test to field pilot requires a new decision record, legal and institutional review, operator consent, budget and explicit approval.

## 8. Evidence classes

- **UPSTREAM:** official project specification, release or issue tracker.
- **REGULATORY:** regulator, statute, gazette or formal consultation.
- **PEER-REVIEWED:** published scholarly research.
- **OPERATOR-REPORTED:** project or service operator metrics; disclose time window and methodology.
- **PRACTITIONER-REPORTED:** field presentation or interview; not an official census.
- **INDEPENDENTLY VERIFIED:** reproduced or independently audited result with method.
- **WARENA PROPOSAL:** architecture or hypothesis not yet implemented.
- **UNKNOWN:** evidence not available or not yet checked.

Every numerical claim must include source, date/window, denominator, definition and evidence class.

## 9. Non-negotiable safeguards

1. Do not imply WARENA is a PSP, exchange operator, bank, SACCO or licensed telecom operator.
2. Do not issue, custody, redeem or transfer real monetary value.
3. Do not represent a draft Bill or policy as enacted law.
4. Do not state community networks are unlicensed; confirm the CA category and conditions.
5. Do not claim anonymity from encryption or decentralisation alone.
6. Do not publish personal data, private keys, customer records or sensitive network topology.
7. Do not treat operator-reported metrics as independently audited impact.
8. Do not claim partnerships, field visits, interviews, installation, benchmarks or deployment that did not occur.
9. Preserve NAKEBUSEN as the only commercial transaction interface in the FELOH ecosystem.
10. Preserve human decision authority; no autonomous financial or governance authorisation.

## 10. Research and validation roadmap

### Desk research
- Verify upstream releases, component maturity, protocol specifications and licensing.
- Retrieve CA licence terms, fee schedule and transition notices.
- Track the NPS Bill's legislative status and final CBK policy.
- Verify EAC Masterplan work products and PAPSS corridor-level availability.
- Build a dated Kenya community-network and community-currency source register.

### Laboratory
- Implement WARP-002 only after test environment and rollback approval.
- Use identical topology and workload definitions across candidates.
- Store raw results, scripts and hardware/software provenance.
- Do not score untested candidates.

### Community research
- Obtain consent and appropriate ethics review.
- Conduct no fieldwork or interviews without local permission.
- Prioritise local operator capacity, backhaul, power, maintenance and governance.

### Economic validation
- Build bottom-up models by distinct market segment.
- Separate capex, recurring opex, grants, earned revenue and replacement reserve.
- Conduct willingness-to-pay research before publishing TAM/SAM/SOM figures.

## 11. Repository and change control

This programme is documented on a focused research branch and pull request. The parent dossier remains preserved. Work-package documents are separate so that technical qualification, money architecture, fieldwork and regulatory analysis can evolve without conflation.

Validation for this documentation change consists of repository file retrieval, index/path checks and GitHub compare review. It does not constitute software testing, legal review, protocol benchmark, fieldwork or deployment.

## 12. Current decisions

- **Adopt as research principle:** separate network infrastructure, community economic coordination and regulated payment settlement.
- **Prioritise:** Kenyan community network operating economics, Sarafu case evidence, GNUnet/GNS maturity, Taler exchange prerequisites and EAC payment interoperability.
- **Do not adopt yet:** GNUnet full stack, Yggdrasil, libp2p, Taler exchange, community currency, blockchain or payment-switch platform as WARENA production infrastructure.
- **Do not execute yet:** live payment integration, public network, field deployment, procurement or financial product.

**Final programme determination:** build knowledge and reproducible evidence before infrastructure commitments. Reuse African institutions and operating rails where fit; preserve local control and open interfaces; keep regulated activities with appropriately authorised entities; make every deployment decision explicit and human-governed.

**WARENA · GRIT · CAPABILITY**  
**Freedom Is a System.**
