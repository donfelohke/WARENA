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
