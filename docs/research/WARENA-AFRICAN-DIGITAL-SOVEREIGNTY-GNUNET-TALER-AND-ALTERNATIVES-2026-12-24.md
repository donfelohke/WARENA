# WARENA — African Digital Sovereignty: GNUnet, GNU Taler and Alternatives

**Document ID:** R-WAR-AFRICA-DIGITAL-SOVEREIGNTY-2026-12-24  
**Date:** 24 December 2026  
**Status:** RESEARCH / COMPARATIVE FEASIBILITY / NOT ADOPTED  
**Authority:** WARENA systems research. Shared terminology and cross-project governance remain with FELOH Corpus.  
**Governing principles:** HUMAN AUTHORITY · LIBRE-FIRST · LOCAL-FIRST · INTEROPERABLE · REPAIRABLE · EVIDENCE-FIRST  
**Related baseline:** [Open AI, Decentralised Networking and Digital Payment Systems Research (12 December 2026)](WARENA-OPEN-AI-NETWORK-AND-PAYMENT-SYSTEMS-RESEARCH-2026-12-12.md)

## 1. Executive determination

This dossier extends, rather than replaces, the 12 December WARENA research baseline. Its focus is African operational evidence, Kenya-specific infrastructure and regulatory boundaries, and a functional comparison of GNUnet/GNS, GNU Taler and plausible alternatives.

The central finding is that these systems solve different problems and must not be collapsed into a single “decentralised finance” category:

- **GNUnet** is a modular decentralised network stack and research ecosystem. Its GNU Name System (GNS), transport, peer discovery, encrypted channels and distributed services are network-layer concerns.
- **GNU Taler** is a privacy-preserving electronic payment system operating with ordinary currency and regulated financial institutions. It is not a cryptocurrency, a general-purpose blockchain, a mobile-money operator or a network overlay.
- **African community currencies** such as Sarafu address local exchange, reciprocal commitments and community economic coordination. Their governance and redemption models differ from Taler.
- **Instant payment systems** such as PesaLink, PAPSS and Mojaloop-based national switches address interoperability and settlement between financial institutions. They are not anonymous digital cash.
- **Community networks** such as iNethi deployments address local connectivity, access and community-owned digital services. They are operationally relevant to GNUnet research but are not GNUnet deployments.

**Strategic recommendation:** WARENA should investigate an interoperable, layered reference architecture rather than selecting one universal replacement. Use existing Kenyan rails where appropriate; test local-first networking and community service infrastructure separately; treat any digital-value issuance, custody, redemption or payment processing as a regulated institutional question.

No financial service, currency, cooperative, network operator or production deployment is established by this document.

## 2. Research questions and scope

### 2.1 Questions

1. Which decentralised networking capabilities are required for African community infrastructure, and which projects currently implement them?
2. What is GNUnet's actual upstream maturity, especially GNS, TRANSPORT, CORE, CADET and DHT?
3. Which alternatives can be used for encrypted overlay routing, P2P application transport, offline communication, federation, content distribution or synchronisation?
4. How does GNU Taler's exchange, wallet and merchant model differ from M-PESA, bank transfers, PesaLink, PAPSS, Mojaloop, Sarafu, Cashu and Fedimint?
5. What do Kenya's real community-network and community-currency case studies teach about affordability, governance, feature-phone access, local capacity and operational continuity?
6. What Kenyan regulatory gates apply to telecommunications services, payment services, e-money, data processing, consumer protection and cooperative governance?
7. What is a realistic WARENA research prototype that avoids custody, live value issuance and unapproved telecom operations?

### 2.2 Out of scope

- Issuing a Kenyan shilling-denominated token or community currency.
- Holding, safeguarding, transmitting or redeeming customer funds.
- Operating a payment service provider, exchange, e-money issuer, bank or SACCO.
- Providing public telecommunications or Internet access without the appropriate authorisation.
- Claiming anonymity, censorship resistance, security or availability from architecture diagrams alone.
- Recommending cryptocurrency speculation or substituting volatile assets for Kenyan shillings.
- Treating self-reported community outcomes as independently established causal impact.
- Procurement, installation, live network changes or production deployment.

## 3. GNUnet: architecture and maturity

### 3.1 Functional model

GNUnet's architecture combines a distributed hash table, public-key-based identities, GNU Name System, pluggable transports and encrypted peer-to-peer communication. CADET provides application-facing end-to-end encrypted channels over GNUnet connections. These are distinct components with separate maturity and operational constraints.

Official architecture: https://www.gnunet.org/en/architecture.html  
Current documentation: https://docs.gnunet.org/latest/  
CADET API: https://docs.gnunet.org/latest/developers/apis/cadet.html

### 3.2 Maturity correction

The GNUnet status page reviewed for GNUnet 0.29 (November 2026) explicitly describes the project as early alpha. GNS is the most mature component and is specified in RFC 9498. TRANSPORT/communicators and CORE remain in development; CADET has known moderate implementation limitations affecting performance; the DHT is still being specified; random peer sampling is experimental. The network is small, and the project warns that it cannot currently provide strong anonymity. Major-version peers may be incompatible.

Source: https://docs.gnunet.org/latest/status.html

**Disposition:** GNUnet remains a strategic research subject, not a default production substrate. GNS merits isolated evaluation as a naming system; other GNUnet components require workload-specific test plans and upstream maturity rechecks. Do not repeat design aspirations as verified properties.

### 3.3 Alternatives by function

| Function | Candidate projects | What they do not automatically replace |
|---|---|---|
| Encrypted IPv6 overlay / mesh routing | Yggdrasil, cjdns | GNUnet's integrated naming, DHT and application services |
| Modular P2P transports and discovery | libp2p | A complete privacy-preserving network or payment protocol |
| Anonymous overlay access | Tor, I2P | Community ownership, general routing, payment settlement |
| Federated real-time communication | Matrix, XMPP | Fully peer-to-peer routing or decentralised naming |
| Offline-capable messaging | Briar, Secure Scuttlebutt | General IP routing and payment rails |
| Content-addressed distribution | IPFS | Guaranteed persistence, anonymity or service availability |
| File synchronisation | Syncthing | Global naming, routing or distributed identity |
| Low-bandwidth radio messaging | Meshtastic | General Internet access or broadband networking |

Candidate references:
- Yggdrasil: https://yggdrasil-network.github.io/
- cjdns: https://github.com/cjdelisle/cjdns
- libp2p: https://libp2p.io/
- Briar: https://briarproject.org/
- Matrix: https://matrix.org/
- XMPP: https://xmpp.org/
- Tor: https://www.torproject.org/
- I2P: https://geti2p.net/
- IPFS: https://docs.ipfs.tech/
- Syncthing: https://syncthing.net/
- Meshtastic: https://meshtastic.org/

Yggdrasil's own project documentation describes it as an experimental software router and routing protocol, with end-to-end encrypted IPv6 routing and peerings over existing IP networks. It also labels the implementation alpha. It is a useful candidate for a controlled mesh lab, not a drop-in replacement for GNUnet. Source: https://yggdrasil-network.github.io/

### 3.4 Recommended network qualification matrix

Test each candidate against the same workload and record exact release/commit, OS, hardware, topology and configuration.

| Dimension | Required evidence |
|---|---|
| Topology | Nodes, links, routing model, peering and discovery assumptions |
| Connectivity | LAN, WAN, NAT traversal, IPv4/IPv6, intermittent links |
| Naming | Identity model, name ownership, resolution and revocation |
| Security | Threat model, cryptographic protocol, key handling, update process |
| Privacy | Metadata leakage, traffic analysis exposure, logging and observability |
| Offline behaviour | Local service continuity, queueing, reconciliation and conflict handling |
| Resilience | Node/link failure, rejoin, partition and recovery |
| Performance | Throughput, latency, CPU, RAM, storage and energy |
| Operations | Configuration, monitoring, upgrades, backup, support and skills |
| Interoperability | Gateways, standards, application APIs and migration |
| Governance | Who runs nodes, controls names, moderates services and resolves disputes |

Do not publish a single “mesh benchmark” without topology and workload context. A radio mesh, encrypted overlay, P2P transport library and federated chat system are different categories.

## 4. GNU Taler: payment model and alternatives

### 4.1 Taler's actual design

GNU Taler is an open protocol and free-software implementation for electronic payments. Customers withdraw digital cash from an exchange; merchants receive payments and redeem coins through the exchange into ordinary bank accounts. The exchange maintains backing funds through a bank account, and its operation requires auditing and appropriate institutional arrangements. Taler's privacy model protects payer purchase details from the merchant's bank-facing settlement view, while merchants remain accountable.

It is not a cryptocurrency. It is designed for traditional currencies and banking relationships. Ordinary Taler payments are online to prevent double spending; do not describe it as fully offline cash. Taler documentation discusses offline point-of-sale scenarios with specific constraints, but these must not be confused with unconditional offline settlement.

Primary sources:
- Exchange Operator Manual: https://docs.taler.net/taler-exchange-manual.html
- Merchant Backend Manual: https://docs.taler.net/taler-merchant-manual.html
- Protocol/API documentation: https://docs.taler.net/
- Current project news/releases: https://www.taler.net/en/news/

The official project announced GNU Taler 1.5 on 21 March 2026. The release announcement describes a focus on merchant-requested features and user experience. Release numbers alone do not prove Kenyan banking integration, local regulatory acceptance, mobile-wallet usability or merchant demand. Source: https://www.taler.net/en/news/2026-03.html

### 4.2 Payment and value-system comparison

| System | Model / settlement | Privacy and trust boundary | Kenya relevance |
|---|---|---|---|
| M-PESA | Provider-operated mobile money and merchant ecosystem | Provider has customer/account and transaction records; subject to regulation | Existing mass-market rail; integrate only through authorised channels |
| PesaLink | Bank/SACCO-linked instant account-to-account payments | Participating institutions process identifiable account transfers | Important domestic interoperability route |
| PAPSS | Pan-African cross-border payment and settlement infrastructure | Participating financial institutions and scheme rules | Regional local-currency settlement potential |
| Mojaloop | Open-source instant payment switch / interoperability infrastructure | Scheme governance, participant access and central switch design | Reference architecture for national and provider interoperability |
| GNU Taler | Fiat-denominated electronic cash through an exchange | Payer privacy from merchants; exchange and merchant compliance obligations | Research candidate; requires an authorised exchange/banking partner |
| Sarafu / Community Asset Vouchers | Community-issued vouchers and commitments | Issuer/community governance, redemption and promise fulfilment | Direct Kenyan community-economic case study |
| Cashu | Chaumian ecash mints, commonly Bitcoin/Lightning-denominated | Users trust mint operators not to collude or lose backing; redemption and liquidity matter | Comparative protocol research, not a KES payment substitute |
| Fedimint | Federated custody and ecash around Bitcoin | Federation guardians and threshold custody assumptions | Comparative research; legal and custody model differs from Taler |
| Open Payments | API protocol for interoperable payment accounts | Depends on participating account providers and authorisation model | Integration concept, not a monetary system |

Primary references:
- PesaLink: https://pesalink.co.ke/
- PAPSS: https://papss.com/
- Mojaloop: https://mojaloop.io/
- Cashu: https://cashu.space/
- Fedimint: https://fedimint.org/
- Open Payments: https://openpayments.dev/

**Key distinction:** Interoperability, privacy, custody, monetary backing, redemption and offline operation are separate evaluation axes. A system may be interoperable but not private; private but custodial; community-governed but not legally redeemable; or technically decentralised while relying on centralised liquidity or gateways.

### 4.3 GNU Taler Kenya feasibility questions

Before any live pilot, WARENA would need evidence for:
- A legally authorised exchange/payment-service operator and an accountable banking partner.
- Whether the proposed operating model constitutes payment services, e-money issuance or another regulated activity.
- KES denomination, cash-in/cash-out, settlement, refunds, fees and reconciliation.
- Exchange backing, liquidity, auditability, insolvency and customer claims.
- KYC/AML/CFT, sanctions screening and reporting obligations as applicable.
- Merchant onboarding, taxation, receipts, dispute handling and consumer redress.
- Wallet accessibility on low-end Android and feature phones; language, data cost and assisted service.
- Security review of exchange keys, merchant backends, wallets, signing services and operational separation.
- Data minimisation without confusing payer privacy with exemption from legal obligations.

No assumption is made that a Taler exchange can be operated by WARENA or a community group without authorisation.

## 5. African and Kenyan case studies

### 5.1 Sarafu / Grassroots Economics — Kenya

Sarafu is a substantial Kenyan case study of community exchange. Its evolution includes paper vouchers, a feature-phone digital interface and blockchain-based Community Asset Vouchers. A 2026 peer-reviewed study describes the progression from vouchers introduced in 2010, a feature-phone interface in 2016 and blockchain integration from 2018, with the current iteration described in the paper as Celo-based since 2023. It identifies increased functionality for market exchange and reciprocal labour, while also finding a trade-off between blockchain functionality and interface complexity.

Study: Patricia Marcella Evite (2026), “Affordances of Digital and Blockchain-Based Community Currencies: The Case of Sarafu Network in Kenya,” International Journal of Community Currency Research, 30(1), 173–194. https://www.ijccr.net/article/view/9556/  
DOI: https://doi.org/10.26034/zh.ijccr.2026.9556

Grassroots Economics' 2025 survey of 855 active users reported positive income and savings experiences. These are self-reported respondent outcomes and should not be represented as causal impact estimates. Its public research page reports historical transaction and programme metrics; each figure needs its own date, denominator and methodology before reuse. Sources:
- https://grassrootseconomics.org/research/
- https://grassecon.substack.com/p/sixteen-years-of-learning
- https://publicsector.ethereum.foundation/case-studies/sarafu-network/

**Research lessons:** feature-phone access matters; the interface can be more decisive than the ledger; community rules and trust are core infrastructure; vouchers encode promises rather than creating the goods or labour promised; liquidity, redemption and issuer accountability must be explicit. WARENA should study Sarafu as a community economic coordination system, not simplistically label it a Taler alternative.

### 5.2 iNethi — Kilifi, Kenya and other African deployments

iNethi describes community-oriented deployments combining Wi-Fi mesh and point-to-point links, localised resources, local hosting and voucher/payment integration. Its current site lists a Kilifi, Kenya partnership with Grassroots Economics comprising seven hotspots integrated with community vouchers. Other deployments include Ocean View in South Africa and Karonga in Malawi.

Sources:
- https://www.inethi.org.za/
- https://www.inethi.org.za/blog/kenya-hackathon

The 2021 Kenya field account records practical site-selection criteria: line of sight, vegetation, electricity availability, foot traffic, existing community relationships and access to high sites through a local ISP. It also documents that local business preferences affected hotspot placement. These are valuable operational lessons, not just RF planning details.

**Research lessons:** network design is socio-technical; power, site permissions, local trust and operator relationships affect uptime; local content can preserve utility during upstream outages; payment integration is a separate module; community ownership requires maintenance, skills and sustainable revenue.

### 5.3 Kenyan community networks and licensing context

The Communications Authority of Kenya's revised telecommunications market structure describes a Unified Licensing Framework established in April 2026. It includes a Community Network and Services Provider category for services to a geographically bounded community or a group with a specific, ascertainable common interest, with geographic boundaries and other authorisation conditions defined by the Authority.

Primary source: https://www.ca.go.ke/market-structure  
Revised framework: https://www.ca.go.ke/sites/default/files/2026-02/Revised%20Telecommunications%20Market%20Structure%20February%202026.pdf

This creates a more explicit regulatory pathway to investigate for community connectivity. It does not mean any community mesh can automatically be operated without a licence or authorisation. Spectrum, infrastructure, service scope, backhaul, geographic coverage and licence category require confirmation with CA.

### 5.4 Regional payment interoperability

PesaLink announced a partnership with PAPSS in February 2026, with its public announcement describing cross-border payments into banks and mobile money operators within the PesaLink network and settlement in local currencies. This is an important regional interoperability development, but scheme coverage, participant availability, fees and settlement behaviour must be verified for each corridor and institution.

Source: https://pesalink.co.ke/resource-center/media-center/pesalink-and-papss-unlock-termination-of-cross-border-payments-in-local-currencies-in-kenya

Rwanda's eKash launch on 5 December 2025 is a national interoperability case study. The Rwanda Information Society Authority describes it as a national digital payment system intended to connect banks and mobile money platforms, with participation from public and private institutions and technical support from the Mojaloop community.

Source: https://www.risa.gov.rw/news-detail/rwanda-launches-ekash-advancing-rwandas-cashless-economy-vision

**Research lessons:** open-source payment-switch software can support nationally governed interoperability, but a national payment switch is not a community currency, a private wallet or a payer-anonymity protocol. Governance, participant onboarding, settlement and regulatory oversight remain decisive.

### 5.5 Other case studies requiring deeper verification

Tanzania's TIPS and Liberia's Pay Na-Na are candidates for further Mojaloop deployment research. Before treating them as comparative evidence, retrieve primary operator/regulator documentation, operational status, transaction coverage, governance, technical architecture and independently reported outcomes. Do not rely on second-hand vendor summaries alone.

## 6. Kenya regulatory and institutional gates

This section is an engineering research map, not legal advice or a legal opinion. The exact activity and institutional role determine the applicable obligations.

### 6.1 Payments

The Central Bank of Kenya identifies the National Payment System Act 2011 and National Payment System Regulations 2014 as the core framework for payment systems and payment service providers. CBK describes PSP activities broadly, including sending, receiving, storing or processing payments through electronic systems. The Act provides that a person may not conduct the business of a PSP in Kenya unless authorised.

Primary sources:
- CBK National Payments System: https://www.centralbank.go.ke/national-payments-system/
- National Payment System Act 2011: https://www.centralbank.go.ke/wp-content/uploads/2016/08/NATIONAL-PAYMENT-SYSTEM-ACT-No-39-of-2011-21.pdf
- National Payment System Regulations 2014: https://www.centralbank.go.ke/images/docs/legislation/NPSRegulations2014.pdf
- CBK PSP authorisation procedures: https://centralbank.go.ke/wp-content/uploads/media/Procedures-for-Authorization-of-Payment-Service-Providers.pdf

Do not assume a closed-loop voucher, community credit, stored-value wallet, exchange, payment gateway or API integration is outside regulation. Obtain a fact-specific Kenyan legal assessment and early CBK engagement before handling real customer funds or offering payment services.

### 6.2 Telecommunications and spectrum

Community-network services require a separate CA licensing and spectrum assessment. Review the current Unified Licensing Framework and the specific Community Network and Services Provider licence conditions. A community network may also rely on a licensed upstream ISP or infrastructure provider; that relationship does not automatically transfer all regulatory responsibilities.

### 6.3 Data protection and cybersecurity

Any identity, wallet, merchant, messaging or network service may process personal data or sensitive operational metadata. Map the Data Protection Act 2019, controller/processor roles, lawful basis, transparency, retention, data-subject rights, security safeguards, breach response and cross-border transfers. Determine whether ODPC registration and a data protection impact assessment are required for the specific activity.

Primary starting point: https://www.odpc.go.ke/

### 6.4 Cooperative and community governance

A community network or community exchange is not automatically a registered cooperative. Separate technical participation from legal membership, ownership, financial rights, governance and liability. Any cooperative formation or regulated financial activity requires independent legal review and proper institutional approval.

### 6.5 Minimum pre-live decision gate

No live value or public connectivity operation should proceed until there is:
1. A documented service boundary and accountable legal entity/operator.
2. Written regulatory classification and required authorisations.
3. Banking, settlement, custody and redemption agreements where applicable.
4. Privacy and data-protection assessment.
5. Security architecture, threat model and incident response.
6. Consumer terms, complaints, reversals and dispute procedures.
7. Financial controls, independent audit and continuity arrangements.
8. Named operational owners and tested recovery.
9. A human-approved budget and explicit deployment authorisation.

## 7. WARENA reference architecture proposal

The following is a research architecture, not an adopted production design.

### 7.1 Layers

| Layer | Responsibilities | Candidate technologies / interfaces |
|---|---|---|
| Physical and access | Power, LAN, Wi-Fi, fibre/backhaul, radio, edge nodes | OpenWrt-capable equipment, Linux networking, Ethernet, Wi-Fi, appropriately licensed radio |
| Network overlay | Routing, peering, secure links, service reachability | WireGuard, Yggdrasil, GNUnet, cjdns; select per workload |
| Naming and identity | Human-readable names, keys, service discovery, access policy | DNS, GNS, PKI, local naming; avoid one global identity dependency |
| Local services | Content, messaging, storage, collaboration, local APIs | Static/local web, Matrix/XMPP, Syncthing/IPFS where justified |
| Economic records | Orders, invoices, community commitments, accounting, reconciliation | Existing accounting tools, append-only event records, explicit voucher model |
| Payment integration | Regulated transfers and settlement | Authorised PSP/bank APIs, PesaLink/PAPSS participants, Taler exchange only with authorised operator |
| Governance and assurance | Membership, policy, audit, privacy, incident response, continuity | Human decision records, documented roles, independent audit |

### 7.2 Architectural constraints

- The physical network must continue to provide local utility when an overlay or cloud service is unavailable.
- Network identity must not be conflated with a person's civil identity.
- Names, keys, wallet balances, merchant records and community commitments are distinct data domains.
- A replicated ledger is not automatically a source of truth for the underlying goods, labour or services promised.
- Synchronisation is not settlement; settlement is not accounting; accounting is not legal redemption.
- Privacy minimisation must coexist with merchant accountability and lawful reporting.
- Gateways must be explicit trust boundaries with observable failure modes and documented exit paths.
- No agent, wallet or autonomous process may make an irreversible financial or governance decision without explicit human authority.

### 7.3 Proposed Kenya research topology

A controlled lab can model:
- One community hub / local edge node.
- Two or more peer nodes on separate LAN segments.
- Intermittent WAN/backhaul.
- Local content and a local service registry.
- A P2P or overlay candidate (one at a time).
- A simulated merchant/order service.
- A non-monetary commitment/voucher ledger using synthetic test data.
- A mocked payment-provider interface; no real funds or customer accounts.

This permits network partition, service discovery, identity, local availability, reconciliation and audit testing without operating a payment service or issuing value.

## 8. Kenya case-study matrix and fieldwork plan

| Case / location | Research focus | Evidence currently available | Next evidence required |
|---|---|---|---|
| Sarafu / Grassroots Economics, multiple Kenyan communities | Community exchange, commitment pools, feature-phone UX, governance | Peer-reviewed 2026 study; programme research and survey disclosures | Current system architecture, issuer obligations, field interviews, redemption and dispute rules |
| iNethi / Kilifi | Community Wi-Fi, local content, voucher integration | iNethi deployment description and 2021 field account | Current topology, ownership, uptime, costs, maintenance and licensing |
| Lanet Umoja / Nakuru | Community network governance and local operation | Historical community-network references in WARENA research | Current operating status, owner/operator, CA licence and network metrics |
| Kibera / Nairobi community connectivity | Shared access, affordability, microenterprise | Historical community network programme references | Current operators, active sites, commercial model and community consent |
| Mutua / Sipili / Athi community networks | Rural connectivity and institutional anchors | Historical field reports referenced in prior WARENA study | Verify site identities, operator, current status, licence and service quality |
| Turkana County | Remote access, solar/backup power, local services, offline-first workflows | WARENA geographic research context; no field validation in this dossier | Stakeholder interviews, demand survey, power/backhaul survey, site and spectrum assessment |
| PesaLink / PAPSS | Domestic and cross-border interoperability | Public partnership announcement | Corridor-level availability, participating providers, fees, settlement and dispute rules |
| Rwanda eKash | National interoperability | RISA launch account | Scheme rules, participation, adoption, performance and independent evaluation |

Fieldwork must be consent-based, privacy-aware and non-extractive. Record date, location granularity, interview method, consent, source role, verification status and restrictions. Do not collect wallet identifiers, account numbers, private keys or unnecessary personal data.

## 9. Prototype programme and qualification gates

### Phase 0 — Desk research and requirements

Deliverables:
- Verified source register and technology inventory.
- Kenya regulatory activity map.
- Stakeholder and case-study map.
- Functional requirements and threat model.
- No code or infrastructure changes.

Exit: source coverage and unknowns reviewed.

### Phase 1 — Network laboratory

Candidates: GNUnet/GNS, Yggdrasil, libp2p and WireGuard as a conventional baseline. Add cjdns only where a defined test case justifies it.

Tests:
- Two-node and multi-node connectivity.
- Discovery, naming and key rotation.
- NAT and intermittent connectivity.
- Network partition and rejoin.
- Latency, throughput, CPU, RAM and power.
- Metadata and logging inspection.
- Reproducible configuration and teardown.

Exit: comparative evidence under a disclosed topology; no anonymity claims without a dedicated threat model and independent review.

### Phase 2 — Local-first community service lab

Deliverables:
- Local content and service discovery.
- Local messaging or file distribution comparison.
- Offline utility and synchronisation behaviour.
- Backup, restore and operator handover.
- Community governance and support runbook.

Exit: local utility demonstrated with upstream connectivity intentionally removed.

### Phase 3 — Non-monetary economic coordination simulation

Use synthetic participants and test data to model:
- A service request or order.
- A community commitment (goods, time or labour).
- Issuance and transfer of non-redeemable test records.
- Fulfilment confirmation and dispute.
- Accounting export and audit trail.
- Failure, duplicate submission and reconciliation.

No KES token, redeemable voucher, stored value, customer wallet or real payment is introduced.

### Phase 4 — Payment protocol and rail integration study

Compare Taler merchant/exchange APIs with mock adapters for PesaLink/PSP/bank interfaces. No production credentials, real funds, live customer data or direct provider integration until authorised. The study should include exchange operator economics, banking partner requirements, settlement and redemption, merchant accounting and legal classification.

Exit: independent legal, banking, security and commercial review; separate written approval required for any live pilot.

## 10. TAM / SAM / SOM: market sizing discipline

Do not invent a single “African digital sovereignty TAM” by multiplying all mobile money users by an assumed fee. This would combine unrelated markets and double-count infrastructure, payments and software.

Build separate bottom-up markets:

| Market | Potential buyer / payer | Unit of demand | Required evidence |
|---|---|---|---|
| Community connectivity | Community institutions, schools, clinics, local operators, public programmes | Site, active subscriber, hotspot or managed network | Sites, population served, willingness to pay, backhaul and power cost |
| Local-first infrastructure | SMEs, cooperatives, NGOs, institutions | Managed node, service instance, support contract | Existing IT spend, service need, procurement and retention |
| Network engineering | ISPs, community operators, institutions | Design, integration, audit or maintenance engagement | Qualified pipeline, delivery hours and price validation |
| Payment integration | Licensed PSPs, banks, merchants and schemes | Integration, support or transaction processing contract | Partner access, authorisation, transaction volume and scheme fees |
| Community exchange tooling | NGOs, community programmes, cooperatives, research institutions | Programme/site subscription or implementation contract | Legal model, issuer governance, redemption and programme budget |

For each geography, define:
- **TAM:** all organisations/sites that meet the functional and regulatory definition.
- **SAM:** subset reachable with current technology, licences, partnerships and support capacity.
- **SOM:** subset plausibly served in a defined period with actual personnel, capital and partner access.

No numerical TAM/SAM/SOM is asserted in this research cut. Required inputs include CA licence-holder and service data, KNBS population/business datasets, CBK PSP and payment-system information, community-network site inventories, institutional procurement and independently validated willingness-to-pay interviews.

## 11. Economics and operational sustainability

Evaluate total cost of ownership, not just equipment cost.

Cost categories:
- Backhaul and upstream connectivity.
- Power, battery, solar and replacement.
- Routers, switches, radios, servers and spares.
- Site rent, permissions and physical security.
- Installation, transport and field maintenance.
- Skilled operations, training and succession.
- Software support, monitoring and incident response.
- Licensing, legal review, audit and insurance.
- Payment provider fees, settlement and reconciliation where relevant.
- Customer support, dispute resolution and replacement reserves.

Potential operating models include community ownership, cooperative operation, institution-hosted infrastructure, a licensed ISP partnership or managed services. Each has different ownership, liability and regulatory implications. Do not assume grant funding is recurring revenue or that a volunteer-maintained network is sustainable.

## 12. Risk register

| Risk | Severity | Control / evidence required |
|---|---|---|
| GNUnet maturity overstatement | High | Pin upstream status and release; limit to isolated research |
| Mesh/overlay metadata leakage | High | Threat model, packet capture, independent security review |
| False anonymity claim | Critical | No anonymity claim without defined adversary model and evidence |
| Network partitions and data conflicts | High | Explicit consistency and reconciliation semantics |
| Key loss or compromise | Critical | Key lifecycle, offline backup, rotation and recovery tests |
| Community network licensing gap | High | CA classification and authorisation before public service |
| Unlicensed payment activity | Critical | CBK legal classification and authorised operator |
| Voucher non-redemption / issuer failure | High | Clear issuer, backing, terms, dispute and insolvency treatment |
| Custody/federation failure | Critical | Custodian/guardian model, audit and exit plan |
| UX exclusion | High | Feature-phone, language, disability and low-data testing |
| Power/backhaul fragility | High | Site survey, backup power and service degradation design |
| Community governance capture | High | Transparent rules, member voice, conflict resolution and audit |
| Vendor/cloud dependency | Medium–High | Local operation, portability and tested exit |
| Personal-data exposure | Critical | Data minimisation, lawful basis, retention and access controls |
| Founder/operator dependency | High | Secondary administrators, succession and documented runbooks |

## 13. Preliminary dispositions

| Candidate | WARENA disposition | Reason / next gate |
|---|---|---|
| GNUnet GNS | Research priority | Mature GNUnet component; isolated naming evaluation |
| GNUnet full stack | Strategic research only | Overall alpha maturity and network limitations |
| Yggdrasil | Network lab candidate | Useful encrypted IPv6 mesh comparison; project itself labels alpha |
| libp2p | Application P2P candidate | Modular framework; select only for a defined application workload |
| WireGuard | Conventional baseline | Mature secure point-to-point overlay; not a decentralised network stack |
| Matrix / XMPP | Federation candidates | Evaluate governance and offline requirements |
| Briar / SSB | Offline messaging research | Narrower application domain |
| GNU Taler | Payment research priority | Distinct payer privacy model; needs authorised exchange and banking partner |
| Sarafu | African field-study priority | Strong Kenyan evidence for community commitments and local exchange |
| PesaLink / PAPSS | Interoperability reference | Existing financial rails and regional settlement |
| Mojaloop | Institutional architecture reference | Open-source payment switch, not electronic cash |
| Cashu / Fedimint | Comparative research only | Bitcoin denomination/custody assumptions differ from Taler |
| iNethi | Community-network case study | Direct Kilifi deployment and local voucher integration evidence |

These dispositions are research priorities, not formal technology adoption decisions.

## 14. Decisions and follow-up work packages

| ID | Work package | Immediate deliverable |
|---|---|---|
| WARP-001 | African digital sovereignty landscape | Country/project/source register |
| WARP-002 | Decentralised networking | GNUnet/Yggdrasil/libp2p/cjdns/WireGuard qualification plan |
| WARP-003 | African digital money | Taler/Sarafu/Cashu/Fedimint/PesaLink comparison and threat/trust model |
| WARP-004 | Payment interoperability | Kenya/EAC provider, scheme and settlement map |
| WARP-005 | Community infrastructure field studies | Kilifi, Nairobi, Nakuru, rural sites and Turkana evidence plan |
| WARP-006 | Reference architecture and lab | Synthetic-data network and accounting simulation |
| WARP-007 | Regulatory and institutional review | Kenyan telecom/payment/data/cooperative issue register |
| WARP-008 | Market and economics | Evidence-based TAM/SAM/SOM and unit economics |

### Proposed immediate sequence

1. Complete the primary-source register and verify upstream release/status snapshots.
2. Deepen the existing Kenya telecommunications licensing research with the 2026 ULF community-network category.
3. Obtain a fact-specific Kenyan payments legal review before any Taler or voucher live pilot.
4. Build a non-monetary network and commitment simulation specification.
5. Conduct structured, consent-based field research with community operators and relevant institutions.
6. Only after evidence review, decide whether to prototype one networking candidate and one payment integration in separate sandboxes.

## 15. Source register

### Primary technical sources
- GNUnet architecture: https://www.gnunet.org/en/architecture.html
- GNUnet status: https://docs.gnunet.org/latest/status.html
- GNUnet GNS documentation: https://docs.gnunet.org/latest/
- GNUnet CADET API: https://docs.gnunet.org/latest/developers/apis/cadet.html
- GNU Taler exchange manual: https://docs.taler.net/taler-exchange-manual.html
- GNU Taler merchant manual: https://docs.taler.net/taler-merchant-manual.html
- GNU Taler news/release record: https://www.taler.net/en/news/

### Kenyan and African case studies
- Grassroots Economics research: https://grassrootseconomics.org/research/
- Sarafu 2026 peer-reviewed study: https://www.ijccr.net/article/view/9556/
- Sarafu case study: https://publicsector.ethereum.foundation/case-studies/sarafu-network/
- iNethi deployments: https://www.inethi.org.za/
- iNethi Kenya field account: https://www.inethi.org.za/blog/kenya-hackathon
- Communications Authority market structure: https://www.ca.go.ke/market-structure
- PesaLink–PAPSS announcement: https://pesalink.co.ke/resource-center/media-center/pesalink-and-papss-unlock-termination-of-cross-border-payments-in-local-currencies-in-kenya
- Rwanda eKash launch: https://www.risa.gov.rw/news-detail/rwanda-launches-ekash-advancing-rwandas-cashless-economy-vision

### Regulatory sources
- CBK National Payments System: https://www.centralbank.go.ke/national-payments-system/
- National Payment System Act 2011: https://www.centralbank.go.ke/wp-content/uploads/2016/08/NATIONAL-PAYMENT-SYSTEM-ACT-No-39-of-2011-21.pdf
- National Payment System Regulations 2014: https://www.centralbank.go.ke/images/docs/legislation/NPSRegulations2014.pdf
- CBK PSP authorisation procedures: https://centralbank.go.ke/wp-content/uploads/media/Procedures-for-Authorization-of-Payment-Service-Providers.pdf
- Communications Authority of Kenya: https://www.ca.go.ke/
- Office of the Data Protection Commissioner: https://www.odpc.go.ke/

### Alternatives
- Yggdrasil: https://yggdrasil-network.github.io/
- cjdns: https://github.com/cjdelisle/cjdns
- libp2p: https://libp2p.io/
- Matrix: https://matrix.org/
- Briar: https://briarproject.org/
- XMPP: https://xmpp.org/
- Mojaloop: https://mojaloop.io/
- PAPSS: https://papss.com/
- Cashu: https://cashu.space/
- Fedimint: https://fedimint.org/
- Open Payments: https://openpayments.dev/

## 16. Evidence and maturity statement

This document is a desk-research synthesis based on the cited public sources and existing WARENA research records. It does not establish that a system has been installed, built, benchmarked, independently audited, legally approved or deployed by WARENA.

Evidence classes:
- **Primary upstream documentation:** GNUnet, GNU Taler, Yggdrasil and protocol project documentation.
- **Regulatory primary sources:** CBK, Communications Authority and ODPC.
- **Peer-reviewed research:** 2026 Sarafu study.
- **Operator / project reports:** Grassroots Economics, iNethi, PesaLink and RISA; useful but claims require source-specific scrutiny.
- **Research hypotheses:** WARENA architecture, fieldwork, TAM/SAM/SOM and prototype proposals; not yet validated.

**Final determination:** Research an African, locally operable infrastructure federation with explicit institutional boundaries. Keep networking, community economic coordination and regulated payment settlement separate but interoperable. Prefer reuse of existing African rails and community practice over unnecessary reinvention. No financial custody, live currency issuance, unlicensed connectivity operation or autonomous authority is authorised by this dossier.

**WARENA · GRIT · CAPABILITY**  
**Freedom Is a System.**
