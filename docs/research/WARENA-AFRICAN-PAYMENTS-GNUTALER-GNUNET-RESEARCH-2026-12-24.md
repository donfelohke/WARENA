# WARENA — African Payment Infrastructure, GNU Taler and GNUnet: Kenya Research Update

**Date:** 2026-12-24  
**Status:** RESEARCH UPDATE / ARCHITECTURE COMPARISON  
**Implementation:** No payment integration, exchange operation, procurement or deployment is claimed or authorised.  
**Authority:** WARENA owns technical architecture analysis; FELOH Corpus owns cross-portfolio synthesis. NAKEBUSEN remains the only commercial transaction point.

## 1. Executive assessment

A concrete PAPSS–Pesalink connection is publicly announced. On 26 February 2026 PAPSS described Pesalink as a technical connectivity provider linking 80+ Pesalink participants to 160+ PAPSS participants, with instant 24/7 cross-border payments into Kenyan banks and mobile-money operators in local currencies. This is important Kenyan evidence, but participant connectivity is not the same as active usage, broad consumer reach, guaranteed instant end-to-end settlement or independently measured cost savings.

GNU Taler is a different layer: a privacy-preserving merchant payment system using conventional bank money and an exchange. It is not a cryptocurrency, a national payment switch, a central-bank settlement system or an alternative currency issuer. An exchange operator is a regulated financial-service actor; licensing and banking access are gating issues.

GNUnet is separate from Taler. It is a decentralised networking/protocol ecosystem. Do not conflate network privacy and peer discovery with payment settlement or the merchant's regulated obligations.

**Current recommendation:** research coexistence and interoperability, not replacement. First map existing Kenyan payment rails and regulatory obligations. Do not create a parallel checkout or exchange for NAKEBUSEN.

## 2. Payment architecture decomposition

| Layer | Function | Example / candidate | Key question |
|---|---|---|---|
| User interface | Initiate payment | Wallet, bank app, mobile-money UI | Accessibility, device and consent |
| Merchant acceptance | Order/invoice and payment request | Taler merchant backend, PSP checkout | Who is merchant of record? |
| Payment protocol | Authenticated payment messages | GNU Taler APIs | Replay, idempotency, refunds |
| Network transport | Discovery, communication, privacy | GNUnet or conventional Internet | Metadata leakage, resilience |
| Payment service provider | Operates payment service | Licensed bank/PSP/exchange | Licence, capital, safeguarding |
| Clearing/switching | Routes and calculates obligations | Pesalink, PAPSS IPS, national switch | Scheme rules, reach, availability |
| FX/liquidity | Converts currencies and funds positions | Banks, FX providers, PACM | Spread, depth, liquidity |
| Settlement | Discharges obligations in settlement asset | Central-bank/commercial-bank accounts | Finality, timing, counterparty |
| Reconciliation | Matches orders, fees and statements | Merchant ledger/accounting | Audit trail, exception handling |
| Oversight | AML/CFT, consumer protection, prudential rules | Relevant regulators and auditors | Accountability and redress |

A privacy-preserving payment protocol does not remove the need for a regulated entity, bank accounts, settlement liquidity, consumer protection, tax records or lawful audit.

## 3. PAPSS and Pesalink: Kenya evidence

### 3.1 Announced connection

PAPSS' 26 February 2026 announcement states:
- Pesalink became a PAPSS technical connectivity provider.
- 80+ Pesalink network participants would be connected to 160+ PAPSS commercial-bank and fintech participants.
- The described service supports 24/7 cross-border payments into Kenyan banks and mobile-money operators, settled in local currencies.
- PAPSS characterises the connection as reducing dependence on correspondent banking and foreign reserve currencies.

These are claims in the system operator's announcement. Before technical or commercial reliance, obtain the participant list, service launch status, scheme rules, operating hours, corridors, limits, FX path, tariffs and settlement documentation.

### 3.2 PAPSS system boundary

PAPSS describes itself as a centralised financial-market infrastructure working with central banks. Its announced product families include:
- PAPSS Instant Payment System (IPS);
- PAPSS African Currency Marketplace (PACM);
- PAPSSCARD.

PAPSS publishes two distinct settlement models on its [Get connected](https://papss.com/get-connected/) page:
- **Central Bank Settlement Model (SSA-1):** central-bank settlement funds and central-bank-set FX rates.
- **Commercial Bank Settlement Model (SSA-3):** commercial-bank liquidity, settlement accounts and bank-set FX rates.

The same page states T+1 settlement for both models. PAPSS's [How it works](https://papss.com/how-it-works/) page separately describes a central-bank net-settlement cycle, with local-currency net positions and an equivalent hard-currency instruction to Afreximbank. It describes the net-settlement processing time as 11:00 UTC daily. These public descriptions do not fully reconcile the T+1 and 11:00 UTC timetable statements; they may refer to different operational layers, participant models or publication states. Do not collapse them into one universal timetable.

**Implication:** local-currency customer debit/credit and local-currency settlement legs can coexist with a hard-currency liquidity or settlement leg elsewhere in the system. The precise route depends on the corridor and operating model. A public payment-network announcement is not sufficient to establish the settlement asset, finality, liquidity provider or hard-currency dependency for an individual Kenya corridor.

For Kenya, the 26 February 2026 PAPSS–Pesalink announcement establishes the announced technical connectivity proposition and issuer-reported participant reach; it does not identify which SSA model applies to each transaction or provide corridor-level FX, prefunding and finality details. Obtain the current rulebook, participant operating procedures and Kenya corridor documentation before making an impact or sovereignty claim.

A July 2026 PAPSS announcement following BEAC's joining reported 28 countries, 190+ commercial banks/fintechs and 16 switches. A September 2026 syndicated press release reported 30+ countries, 24 central banks, 200+ banks/PSPs and percentage growth in transaction volumes/values. The figures are issuer-reported snapshots and may reflect different dates or definitions. No absolute baseline or audited corridor dataset was present in the cited releases.

### 3.3 Evidence gaps for Kenya

Before making claims about impact, establish:
- exact live PAPSS–Pesalink corridors and activation dates;
- whether each participant is enabled for IPS, PACM, PAPSSCARD or only network connectivity;
- bank-to-bank versus wallet/mobile-money coverage;
- supported currency pairs and FX conversion provider;
- liquidity and prefunding/net settlement model;
- transaction limits, fees, FX spread and failure/reversal rates;
- measured settlement time distributions, not headline "instant" claims;
- volume/value by corridor and user class;
- dispute, fraud, sanctions-screening and consumer-redress arrangements.

## 4. GNU Taler architecture and operational burden

GNU Taler documentation describes an anonymous-to-merchant/customer payment design with accountable merchants. The simplified flow is:

1. Customer transfers conventional money to an exchange.
2. Exchange issues cryptographic digital cash to the customer's wallet.
3. Customer pays a merchant using digital cash.
4. Merchant redeems the digital cash with the exchange.
5. Exchange settles merchant proceeds through a conventional bank account.
6. An auditor verifies signatures, totals, liabilities, bank balance and risk exposure.

The system is not a cryptocurrency. It operates with ordinary currencies and a banking context. The exchange needs bank integration and a DBMS; the current reference implementation documentation describes PostgreSQL for exchange/auditor databases. The exchange operator manual warns that operating an exchange is a payment service and may require a bank/payment-service licence.

Technical implications:
- exchange solvency and reserve reconciliation are central;
- signing-key custody and rotation are critical;
- the auditor is not an optional afterthought;
- bank-wire adapters are jurisdiction- and institution-specific;
- refunds, fees, chargebacks and consumer redress need explicit policy;
- anonymity properties must be evaluated against metadata, wallet compromise, network observation and lawful obligations.

## 5. GNUnet boundary

GNUnet research should separately assess:
- transport and peer-to-peer networking;
- peer discovery and routing;
- identity and naming services;
- messaging and application protocols;
- privacy and metadata protection;
- NAT traversal and network resilience;
- governance, abuse handling and operational monitoring.

GNUnet does not by itself provide fiat currency, exchange reserves, payment finality, FX liquidity or regulatory permission. Taler can be studied as a payment application in a broader open-protocol environment, but the projects' architectures and security assumptions remain distinct.

## 6. Coexistence hypotheses for Kenya

| Hypothesis | Potential value | Principal blockers | Research status |
|---|---|---|---|
| Existing bank/mobile-money rails remain the settlement layer; Taler supplies optional privacy-preserving merchant cash | Better payer privacy and open merchant APIs | Exchange licence, bank integration, liquidity, merchant adoption | RESEARCH ONLY |
| Taler exchange uses licensed PSP/bank partner | May avoid creating an unlicensed operator | Partner appetite, contract, audit, technical integration | UNVALIDATED |
| PAPSS/Pesalink used for cross-border funding/settlement around a Taler service | Potential regional reach | No evidenced direct connector; FX, settlement, legal model and scheme access unresolved | HYPOTHESIS |
| GNUnet used as transport for payment operations | Potential network privacy/resilience | Latency, reachability, security, support and integration evidence | EXPERIMENTAL RESEARCH |
| Replace M-PESA/banks/PAPSS with a new decentralised network | No demonstrated advantage; high systemic burden | Regulation, liquidity, trust, access, redress, interoperability | NOT RECOMMENDED |

The first three options require a regulated partner and clear consumer/merchant responsibilities. A technically possible connector is not a viable payment product until it satisfies legal, liquidity, operational and support requirements.

## 7. Regulatory and institutional due diligence

Obtain current primary documents and qualified Kenyan legal review covering:
- National Payment System Act and regulations;
- CBK authorisation and oversight of payment service providers;
- applicable AML/CFT, KYC, sanctions and suspicious-transaction duties;
- data protection and cross-border transfer obligations;
- consumer protection, complaints, refunds and liability;
- electronic money and safeguarding rules where relevant;
- foreign exchange and cross-border transfer rules;
- payment-system scheme membership and participation agreements;
- tax treatment and merchant accounting;
- cybersecurity, incident reporting, outsourcing and operational resilience.

This report is not a legal opinion. No assumption should be made that GNU Taler's European design or terminology automatically maps to Kenyan authorisation categories.

## 8. WARENA technical evaluation plan

### Phase A — documentary audit
- Pin GNU Taler and GNUnet source revisions.
- Record exact licences, dependencies, supported databases, crypto libraries and bank adapters.
- Build a threat model covering wallet, merchant, exchange, auditor, bank adapter and network.
- Map all persistent data, secrets, identifiers, logs and metadata.
- Review upstream deployment and operational guidance.

### Phase B — isolated laboratory
Only after source review and separate approval:
- use synthetic currency and test-bank endpoints;
- run a disposable exchange, merchant and wallet;
- test withdrawal, payment, deposit, refund and reconciliation;
- verify auditor detection of deliberately injected accounting inconsistencies;
- measure latency, throughput, resource use, recovery and key rotation;
- do not connect to live funds, real customers or NAKEBUSEN.

### Phase C — institutional feasibility
- Obtain written feedback from licensed Kenyan banks/PSPs and relevant regulators.
- Determine whether a licensed partner can legally operate the exchange and hold funds.
- Model liquidity, reserve, fraud, operational and support costs.
- Compare total merchant cost with existing M-PESA, Pesalink, bank and card options.
- Proceed only if a specific user need and sustainable institutional model are demonstrated.

## 9. Decision and non-decisions

**Decision:** retain GNUnet and GNU Taler as research candidates within WARENA's libre, local-first and human-governed systems portfolio. Treat PAPSS/Pesalink as an important existing African infrastructure connection to study. Prefer interoperability and coexistence analysis.

**Not decided:** no payment-system adoption, no exchange operation, no PAPSS connector, no production wallet, no merchant pilot, no NAKEBUSEN checkout change, no financial institution partnership, no regulatory application and no deployment.

## 10. Primary sources

- PAPSS/Pesalink announcement, 26 February 2026: https://papss.com/media/pesalink-and-papss-unlock-cross-border-payments-in-local-currencies-in-kenya/
- PAPSS/BEAC announcement, 8 July 2026: https://papss.com/media/beac-joins-papss-connecting-payments-between-cemac-and-the-rest-of-africa/
- PAPSS system description: https://papss.com/about-us/
- PAPSS September 2026 growth announcement (syndicated): https://www.zawya.com/en/press-release/africa-press-releases/pan-african-payment-and-settlement-system-papss-targets-accelerated-adoption-and-transaction-growth-as-network-expands-across-africa-560220
- GNU Taler documentation: https://docs.taler.net/
- GNU Taler Exchange Operator Manual: https://docs.taler.net/taler-exchange-manual.html
- GNUnet: https://gnunet.org/
- Central Bank of Kenya: https://www.centralbank.go.ke/
- Kenya National Payment System: https://www.centralbank.go.ke/national-payments-system/
- Kenya Data Protection Commissioner: https://www.odpc.go.ke/

**Conclusion:** payment sovereignty is an institutional and operational capability, not merely an open protocol. WARENA should evaluate how free software can interoperate with existing regulated rails without assuming away settlement, liquidity, licensing or consumer protection.


## Evidence refresh — 24 December 2026: PAPSS participant and settlement detail

This section adds a later evidence layer to the February 2026 partnership announcement. It does not replace the source-specific status labels above.

### A. Kenya participants: use the November 2026 coverage sheet, not headline network totals

PAPSS's November 2026 network-coverage PDF has a Kenya page explicitly labelled **PARTICIPANT — SEND & RECEIVE**. It lists ten banks and the access channels shown as available:

| Participant | Channels shown available in the PAPSS sheet |
|---|---|
| Access Bank | Branch |
| African Banking Corporation | Branch |
| Co-operative Bank | Branch |
| Credit Bank | Branch |
| Equity Bank | Mobile, web |
| I&M Bank Kenya | Branch |
| KCB | Branch, mobile |
| Paramount Bank | Branch |
| Stanbic Bank | Branch |
| UBA | Branch, web |

This is a dated operator-published participant/channel snapshot. It is stronger than inferring individual bank availability from the February 80+ PesaLink-network and 160+ PAPSS-network headline. The sheet's participant label applies to the banks listed; it does not convert every PesaLink-connected institution into a direct PAPSS participant.

The February 2026 announcement describes PesaLink as a **Technical Connectivity Provider**. A separate PAPSS April 2026 coverage sheet labels PesaLink **payout only via local partners**. A November 2026 PesaLink CEO interview reported that customers could send money into Kenya from other PAPSS-enabled countries through PesaLink. These records indicate a developing inbound termination capability, but do not prove PesaLink is itself a direct PAPSS participant, nor do they establish every downstream partner's product/channel availability.

### B. Central Bank of Kenya's June 2026 snapshot

The CBK *Financial Sector Stability Report 2025* states that, as at June 2026, PAPSS had more than 190 participating financial institutions across 15 African countries, with an extended network reaching more than 250 additional institutions across 31 countries. Its Kenya passage identifies five banks plus 48 banks/SACCOs and one mobile wallet reachable through the extended network.

Keep the report's categories distinct:
- PAPSS participating financial institutions;
- additional institutions reachable through extended network arrangements;
- Kenya-based institutions and wallets;
- access-channel availability in the November PAPSS sheet;
- transaction activity, values and customer outcomes.

The first four do not prove the fifth. The report is titled for 2025, but the PAPSS passage uses a June 2026 observation date; cite both the report title and the explicit observation date rather than silently changing one into the other.

### C. Settlement model versus customer experience

PAPSS's current participant-connection documentation describes two settlement models:
- **SSA-1 Central Bank Settlement Model:** central bank provides settlement funds and sets FX rates; commercial banks fund local-currency accounts; settlement is described as T+1.
- **SSA-3 Commercial Bank Settlement Model:** participating commercial banks provide settlement funds and set FX rates; liquidity is managed through commercial-bank settlement accounts; settlement is described as T+1.

PAPSS's separate public *How it works* page describes daily net settlement across participating central banks at 11:00 UTC, local-currency net positions, central-bank RTGS instructions and an equivalent hard-currency settlement instruction to Afreximbank.

These descriptions operate at different layers and should not be flattened into a contradiction or a single universal timetable. The T+1 statements describe the participant settlement models; the 11:00 UTC description concerns the net settlement cycle. Before asserting the exact Kenya corridor settlement path, obtain the selected model, participant rules, prefunding arrangements, FX source, liquidity provider, cut-off/holiday rules and finality documentation.

**Key distinction:** a customer-facing payment may be described as instant while inter-participant and net settlement processes operate on separate schedules. Do not treat the customer experience claim as proof of finality at every layer.

### D. Kenya's draft National Payment System Bill, 2026

The CBK's 21 September 2026 notice confirms that the National Treasury and CBK published a **draft** National Payment System Policy and Bill, 2026, proposing to repeal the National Payment System Act, Cap. 491A. Public participation is not enactment. A November 2026 legal update reports that public comments closed on 9 October and that the authorities were considering submissions before the Bill's parliamentary process.

For WARENA's regulatory map, keep the current enacted legal framework separate from the draft proposal. Recheck the Gazette, parliamentary bill status and commencement provisions before any future legal conclusion. GNU Taler exchange operation, PSP services, stored value, settlement and merchant acceptance require separate legal classification; no WARENA or NAKEBUSEN payment service is proposed here.

### E. Evidence and source register

- PAPSS, [November 2026 Payments Network Coverage PDF](https://papss.com/wp-content/uploads/2026/11/PAPSS-PAYMENTS-NETWORK-COVERAGE_NOVEMBER2026.pdf) — Kenya participant list and access-channel indicators.
- PAPSS, [April 2026 live commercial banks list](https://papss.com/wp-content/uploads/2026/03/PAPSS-LIST-OF-LIVE-COMMERCIAL-BANKS_APRIL2026.pdf) — labels PesaLink as payout only via local partners in that dated snapshot.
- PAPSS, [Get connected — participant types and settlement models](https://papss.com/get-connected/) — SSA-1/SSA-3 and T+1 descriptions.
- PAPSS, [How it works — settlement sequence](https://papss.com/how-it-works/) — daily 11:00 UTC net-settlement explanation and Afreximbank hard-currency leg.
- CBK, [Financial Sector Stability Report 2025](https://www.centralbank.go.ke/wp-content/uploads/post/819597526_Kenya-FInancial-Sector-Stability-Report-2025.pdf#page=74) — PAPSS coverage snapshot and Kenya extended-network description, page 74.
- CBK, [Draft National Payment System Policy and Bill, 2026](https://centralbank.go.ke/draft-national-payment-system-policy-and-national-payment-system-bill-2026/) — official draft status and public-participation notice, 21 September 2026.
- PAPSS, [PesaLink partnership announcement](https://papss.com/media/pesalink-and-papss-unlock-cross-border-payments-in-local-currencies-in-kenya/) — 26 February 2026 technical-connectivity announcement.
- PesaLink CEO interview, [reported 19 November 2026](https://globalnigerianews.com/index.php/2026/11/19/pesalink-wants-cheaper-payments-but-cannot-tell-banks-what-to-charge/) — reported statement that inbound PAPSS remittances were being powered through PesaLink; secondary reporting, not a scheme rulebook.
- ENSafrica, [Kenya's draft National Payment System Bill, 2026](https://www.ensafrica.com/news/detail/12760/a-new-era-for-payments-kenyas-draft-national-) — 9 November 2026 legal update on the post-consultation draft stage.

### F. Qualification gates remain unchanged

Before any implementation proposal, obtain the current scheme rulebook and Kenya-specific operating procedures; verify participants and access channels; map message, FX, liquidity, prefunding, settlement and finality legs; identify regulated actors and contractual roles; assess AML/CFT, sanctions, data protection, consumer redress and operational resilience; and measure fees, spreads, latency, failure/reversal rates and actual volumes from transaction-level evidence.

No new checkout, exchange, wallet, settlement service or payment integration is authorised or claimed. NAKEBUSEN's existing payment and customer workflow remains unchanged.
