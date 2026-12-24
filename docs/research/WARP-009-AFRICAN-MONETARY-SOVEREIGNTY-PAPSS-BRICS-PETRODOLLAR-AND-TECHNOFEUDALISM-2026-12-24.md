# WARP-009 — African Monetary Sovereignty, PAPSS, BRICS, Petrodollar Power and Digital Infrastructure

**Research cut-off:** 24 December 2026  
**Programme:** WARENA African Digital Sovereignty Programme  
**Status:** RESEARCH SYNTHESIS / EVIDENCE REVIEW / NOT A POLICY, LEGAL OR INVESTMENT OPINION  
**Execution:** No fieldwork, transaction testing, institutional interviews, legal opinion, benchmark, procurement, integration or deployment is claimed.

## 1. Purpose and central question

This work package extends WARP-000–008 from payment and community infrastructure into the international monetary, geopolitical and digital political economy.

The governing question is:

> Who controls the infrastructure through which African economies trade, pay, finance development, store value, communicate, compute and participate in the global economy?

The programme treats monetary sovereignty, payment sovereignty, productive capacity, technology sovereignty and political agency as related but distinct capabilities. A payment rail is not a reserve currency; local-currency invoicing is not necessarily local-currency final settlement; a new development bank is not automatically an equitable institution; multipolarity is not equivalent to multilateralism; open-source software is not sufficient for technological sovereignty.

## 2. PAPSS and African payment infrastructure

### 2.1 PAPSS

The Pan-African Payment and Settlement System (PAPSS) is an Afreximbank-led financial market infrastructure developed with African Union and AfCFTA institutional support. It aims to connect participating central banks, commercial banks, switches and payment service providers for cross-border African payments, including transactions denominated in African currencies.

PAPSS product descriptions include:
- PAPSS Instant Payment System;
- PAPSS African Currency Marketplace (PACM);
- PAPSSCARD.

PAPSS was launched in 2022. Its strategic purpose is to reduce payment fragmentation and support AfCFTA trade by improving the ability to transact across African currency areas.

### 2.2 Kenya connection

PesaLink and PAPSS announced a technical connectivity partnership in February 2026. PAPSS described PesaLink as a technical connectivity provider and reported that the PesaLink network included more than 80 Kenyan bank, fintech, SACCO and telecom participants, with a prospective connection to more than 160 banks and fintechs on PAPSS.

These are announced network-reach figures. They must not be represented as proof that every institution, corridor, currency pair, product or retail customer is already operational. WARP-009 requires corridor-level validation.

### 2.3 Existing African and regional systems

| System | Geographic / institutional scope | Function and research question |
|---|---|---|
| PAPSS | Pan-African | Multi-country payment and settlement connectivity; verify liquidity, FX and settlement mechanics per corridor |
| PesaLink | Kenya | Domestic instant payment switch and access/distribution layer |
| KEPSS | Kenya | Central-bank large-value and interbank settlement infrastructure |
| EAPS | East African Community | Regional payments using participating EAC currencies |
| REPSS | COMESA | Regional payment and settlement arrangement; CBK describes USD/EUR settlement through local RTGS |
| SADC-RTGS | SADC | Regional RTGS arrangement with South African rand settlement |
| Mojaloop | Open-source payment interoperability framework | Technical architecture for interoperable payment ecosystems; not a currency or settlement institution |
| MFS Africa / Onafriq | Multi-market private payment hub | Commercial aggregation and interoperability; governance and market concentration require assessment |
| BUNA | Arab regional payment system | Multi-currency cross-border payment and settlement reference |
| ASEAN Regional Payment Connectivity | ASEAN | Bilateral and multilateral fast-payment links; comparative model for interoperability |

### 2.4 Settlement mechanics: distinguish the payment leg from final settlement

Do not assume that the currency shown to a customer, the currency of the underlying trade invoice, the currency used for FX conversion, the unit used for multilateral netting, and the currency in which central banks settle are identical.

PAPSS's current public explainer describes a **central-bank settlement model** in which the system calculates each participating central bank's net local-currency position, sends debit/credit instructions to the relevant central-bank RTGS systems, and mirrors those instructions to conclude the local-currency settlement leg. The same explainer then describes an equivalent hard-currency settlement instruction to Afreximbank, which credits or debits the central banks' hard-currency settlement accounts held there. It states that central-bank net settlement is processed together at 11:00 UTC each day and that ISO 20022 messages communicate the stages.

PAPSS's [Get connected](https://papss.com/get-connected/) page separately defines the **Central Bank Settlement Model (SSA-1)** and **Commercial Bank Settlement Model (SSA-3)**. It says SSA-1 uses central-bank settlement funds and central-bank-set FX rates, while SSA-3 uses commercial-bank liquidity, settlement accounts and bank-set FX rates; it states T+1 settlement for both. This timetable does not match the 11:00 UTC daily net-settlement description on the [How it works](https://papss.com/how-it-works/) page. The public pages may describe different operational layers, publication states or country-specific arrangements; they do not provide enough detail to reconcile the difference. Do not silently combine the two descriptions or assume one timetable applies to every participant.

For the Kenya corridor, PesaLink and PAPSS announced connectivity on 26 February 2026. PAPSS stated that more than 80 PesaLink participants were connected to more than 160 PAPSS banks/fintech participants, and described 24/7 cross-border payments into Kenyan banks and mobile-money operators in local currencies. That announcement establishes a network partnership and stated customer-facing service proposition; it does **not**, by itself, identify which PAPSS settlement model applies to every transaction, the exact liquidity/FX path, or the final settlement asset for each corridor.

This adds precision to, rather than removes, the evidence issue raised in the IMF's 2025 analysis, which describes PAPSS settlement currency as USD. The available evidence is consistent with local-currency payment/clearing legs coexisting with hard-currency settlement or liquidity arrangements at another layer. A claim that PAPSS eliminates all hard-currency settlement must therefore be rejected unless supported by current rulebook and corridor-specific participant documentation.

**Required corridor-level verification:** obtain the current PAPSS rulebook, participant agreement/operating procedures and PesaLink corridor documentation. For each corridor and model, document:
1. payer debit currency and beneficiary credit currency;
2. FX quote, conversion point, rate source and liquidity provider;
3. clearing/netting unit and net-position calculation;
4. local-currency settlement account, RTGS or commercial-bank obligation;
5. any hard-currency leg, settlement asset and Afreximbank account role;
6. pre-funding, collateral, intraday liquidity and loss allocation;
7. settlement timetable, cut-offs, finality and reconciliation;
8. reversals, refunds, disputes, sanctions screening and failure handling.

Until that evidence is obtained, describe PAPSS as a pan-African payment and settlement system with local-currency payment objectives and documented multi-layer settlement arrangements. Do not describe every PAPSS transaction as fully settled in local currencies without a hard-currency bridge, and do not reduce the entire system to a USD-only customer payment rail.

Sources:
- PAPSS, How it works (central-bank net settlement and Afreximbank hard-currency leg): https://papss.com/how-it-works/
- PAPSS, Get connected (central-bank and commercial-bank settlement models): https://papss.com/get-connected/
- PAPSS, PesaLink partnership announcement, 26 February 2026: https://papss.com/media/pesalink-and-papss-unlock-cross-border-payments-in-local-currencies-in-kenya/
- PesaLink, partnership announcement, 3 March 2026: https://pesalink.co.ke/resource-center/media-center/pesalink-and-papss-unlock-termination-of-cross-border-payments-in-local-currencies-in-kenya
- IMF, 2025 analysis of digital payment innovations in Sub-Saharan Africa: retain the existing bibliography entry and verify its exact wording against the cited paper before publication.

### 2.5 What payment connectivity can and cannot do

Potential benefits:
- reduce intermediary hops and avoid unnecessary conversion;
- improve speed, transparency and predictability;
- lower total payment cost where FX liquidity and competition are adequate;
- make smaller cross-border transactions more viable;
- improve regional trade and remittance connectivity;
- provide a foundation for better SME trade-finance records, subject to privacy safeguards.

It cannot alone:
- eliminate trade deficits or import dependence;
- create foreign-exchange liquidity;
- stabilise currencies;
- remove sovereign debt obligations;
- create productive capacity;
- resolve political and regulatory fragmentation;
- guarantee inclusion or lower end-user prices.

## 3. Petrodollar and dollar-system analysis

### 3.1 Historical account

The international role of the dollar predates the petrodollar. Bretton Woods established the dollar's central role in the post-war monetary order. The US ended dollar-gold convertibility in 1971; the fixed exchange-rate system broke down in the early 1970s. The oil shocks then generated large dollar surpluses among oil exporters. Some surpluses were deposited in international banks and invested in Treasury securities and other assets. Banks recycled part of these funds into international lending, including to developing economies.

The petrodollar is therefore best treated as a historically important reinforcing mechanism, not a single treaty that compelled all oil trade to be exclusively dollar-denominated forever.

### 3.2 Contemporary dollar power

The dollar's global role rests on mutually reinforcing structures:
- official foreign-exchange reserves and Treasury markets;
- trade invoicing and commodity finance;
- deep FX and capital markets;
- correspondent banking and dollar clearing;
- dollar-denominated debt and collateral;
- financial institutions and legal jurisdiction;
- network effects, liquidity and safe-asset demand.

IMF COFER data released 21 December 2026 report the dollar at 56.33% of allocated global foreign-exchange reserves in 2026Q3, compared with 56.82% in 2026Q2. This is evidence of gradual diversification, not collapse.

A 14 April 2026 Council on Foreign Relations analysis argues that contemporary global dollar liquidity is driven more by broader capital flows, including Asian manufacturing surpluses, than by Gulf oil exporters simply accumulating dollar reserves. This challenges simplistic claims that the petrodollar alone sustains dollar dominance.

### 3.3 African exposure

African exposure to dollar liquidity is broader than oil invoicing:
- fuel, food, medicine, machinery and technology imports;
- external sovereign and corporate debt service;
- central-bank reserves and FX intervention;
- trade finance and correspondent banking;
- foreign investment and capital repatriation;
- imported cloud, telecom and software services.

The policy objective should not be autarky or abrupt dollar exit. It should be greater choice, lower currency mismatch, resilient liquidity, diversified access and stronger productive capacity.

## 4. BRICS and the emerging monetary architecture

BRICS is relevant as a platform for coordination among major emerging economies and for reform of global governance, development finance and international payments. It is not a unified monetary bloc and does not have an operational common currency.

### 4.1 Practical instruments

- local-currency trade invoicing and settlement;
- interlinking domestic payment systems;
- improved correspondent-bank relationships;
- alternative financial messaging and settlement infrastructure;
- New Development Bank (NDB) local-currency lending;
- Contingent Reserve Arrangement (CRA);
- development finance and technology cooperation.

The 2026 BRICS New Delhi Declaration encourages NDB capacity expansion, funding diversification and local-currency financing.

NDB's own local-currency financing note reports local-currency financing at 45.9% of total approvals in 2025. It also shows that hard-currency instruments remain significant in the funding mix. This is evidence of practical progress alongside continuing structural constraints.

A BRICS common currency is not a near-term operational proposition. A shared currency would require far deeper monetary and political integration, including coordinated monetary institutions, capital-market arrangements, convertibility and surrender of significant national policy autonomy. A cross-border payments mechanism is more plausible.

### 4.2 African agency

African states should not become passive markets, resource suppliers or diplomatic voting blocs within a new great-power competition. Evaluate BRICS, G7, EU, China, US, Gulf and other partnerships against transparent African development objectives.

Use principled, issue-based strategic autonomy:
- diversify financing and technology partners;
- preserve freedom to negotiate and exit;
- strengthen AU, AfCFTA, EAC and African financial institutions;
- build domestic and regional productive capacity;
- reject coercive or opaque conditionality from any partner;
- maintain interoperability rather than exclusive bloc dependence.

Multipolarity means multiple power centres. Multilateralism means shared institutions and rules. Neither automatically guarantees equality. A multipolar system can still be dominated by several competing hegemons.

## 5. Financial statecraft, sanctions and institutional power

Financial sanctions can operate through access to correspondent banks, clearing systems, asset custody and financial market infrastructure. A 2026 NBER working paper by Matvos and Neiman finds that dollar and euro networks offer broader global connectivity than competing currency networks, and that sanctions can sever or degrade correspondent relationships, leaving targeted institutions dependent on longer and more fragile intermediary chains.

This is evidence of financial chokepoint power. It does not imply that all sanctions are illegitimate or that every use of US power is imperialism. The research question is how structural leverage is created, exercised, governed and constrained.

Assessment should cover:
- monetary privilege and currency mismatch;
- IMF and World Bank governance and conditionality;
- trade rules and policy space;
- technology export controls and standards;
- intellectual property and licensing;
- security partnerships and resource access;
- sanctions, de-risking and spillovers to non-targeted institutions.

Distinguish empirical findings from normative judgements. Analyse specific policies and mechanisms rather than treating “the West”, “America”, “BRICS” or “the Global South” as internally uniform actors.

## 6. Technofeudalism, platform power and digital colonialism

“Technofeudalism” is a contested political-economic thesis. It describes the possibility that dominant digital platforms act as private gatekeepers over essential economic spaces, extracting rents through control of access, data, distribution, compute and infrastructure. Other scholars argue that platform concentration remains better understood as a transformation of capitalism rather than a new mode of production.

The research must preserve this debate rather than treating the term as settled fact.

### 6.1 Digital dependency stack

1. Physical foundations: energy, minerals, chips, data centres, fibre and subsea cables.
2. Compute: servers, accelerators, cloud platforms and AI inference.
3. Software and standards: operating systems, APIs, proprietary runtimes and identity protocols.
4. Data and identity: records, profiles, telemetry, biometrics and access credentials.
5. Distribution: app stores, marketplaces, social platforms and recommendation systems.
6. Economic gatekeeping: fees, ranking, account suspension, interoperability restrictions and data portability.

Potential dependency mechanisms include vendor lock-in, inaccessible data exports, proprietary APIs, foreign-hosted critical systems, concentrated cloud supply, opaque ranking and advertising, external control of AI models and hardware shortages.

### 6.2 Sovereignty test

For each critical system ask:
- Can local institutions inspect and understand it?
- Can they operate, repair, modify and reproduce it?
- Can they migrate providers without losing data or service continuity?
- Can they preserve records and institutional memory?
- Can they govern access and data use?
- Can they sustain the system economically?
- Are skills, hardware, energy and supply chains available locally or regionally?
- Are communities and public institutions accountable for decisions?

A locally hosted system is not necessarily sovereign. A locally registered firm may still be dependent. Open-source software is necessary for some forms of autonomy but insufficient without hardware access, energy, skills, finance, maintenance and governance.

## 7. Multidimensional impact assessment

Measure outcomes, not announcements.

| Dimension | Indicators | Main failure mode |
|---|---|---|
| Payment price | Total fees, FX spread, intermediary charges | Cost hidden in exchange rate |
| Speed | End-to-end settlement time and availability | Fast messaging but slow final settlement |
| Liquidity | Currency-pair depth, quote rejection, liquidity cost | Local-currency product backed by scarce hard currency |
| Trade | New SME corridors, transaction values, repeat trade | Connectivity without productive trade |
| Finance | Trade credit, working capital cost, rejection rates | More debt without productive capacity |
| Monetary resilience | Currency mismatch, reserve adequacy, external debt exposure | Replacement of one dependency with another |
| Inclusion | Rural access, women-owned SME reach, informal trader access | Onboarding and compliance exclusion |
| Governance | Ownership, auditability, appeals, representation | Centralised opaque control |
| Digital sovereignty | Portability, local operation, reproducible builds, exit tests | Foreign vendor lock-in |
| Resilience | Redundancy, recovery time, cyber incidents, continuity | New single points of failure |
| Distribution | Who saves, who pays, who gains bargaining power | Benefits captured by intermediaries |

Use a results chain:
- Inputs: capital, staff, policy, infrastructure.
- Outputs: connected institutions, corridors and transactions.
- Outcomes: lower costs, faster settlement, more trade and credit access.
- Impacts: productive capacity, incomes, resilience and reduced external vulnerability.

Use corridor-level baseline and follow-up measurement. Report nominal and inflation-adjusted values where relevant. Disaggregate by firm size, geography, gender where ethically and legally appropriate, sector and transaction value. Publish methodology, denominator, period and limitations. Do not infer causation from simple before/after comparisons without a credible counterfactual.

## 8. Kenya research programme

Kenya's relevant stack includes CBK, KEPSS, PesaLink, mobile money, licensed banks and PSPs, EAPS, REPSS, PAPSS, EAC and COMESA institutions.

Priority questions:
1. Which PesaLink–PAPSS corridors are live, and through which regulated institutions?
2. Which currency pairs are actually supported at each stage?
3. What is the full payer-to-beneficiary cost, including FX spreads?
4. What are the clearing unit, settlement asset, liquidity provider and finality rules?
5. How do PAPSS and EAPS compare on corridor coverage, settlement, cost and reliability?
6. Do SMEs receive better trade-finance terms or merely faster payment?
7. What are CBK, CA, ODPC and relevant regional regulatory requirements?
8. What happens during liquidity shortages, disputes, sanctions, outages and reversals?
9. Can rural enterprises and smaller traders access the service through existing institutions?
10. What local skills and technical capabilities are required to operate, audit and maintain the infrastructure?

A practical test case is a Kenyan SME paying a supplier in an EAC country. Record the quote, fees, FX spread, time to debit, time to final credit, amount received, reversal handling and reconciliation effort.

## 9. WARENA research disposition

WARENA's role is to research and develop open, auditable, locally operable technical capabilities and synthetic test infrastructure. It is not presumed to be a bank, payment service provider, currency issuer, exchange operator, SACCO or licensed telecom operator.

- Use existing regulated rails for real fiat settlement.
- Keep any WARENA payment simulation synthetic and non-redeemable.
- Do not issue a KES token or community currency as part of this research.
- Separate accounting, payment messaging, clearing, settlement and custody.
- Preserve human authority, privacy, data minimisation and local-first operation.
- NAKEBUSEN remains the sole commercial transaction point in the FELOH portfolio.
- No production deployment, customer-data processing, financial integration or legal activity is authorised by this research document.

## 10. Work packages and evidence gates

| ID | Work package | Next evidence gate |
|---|---|---|
| WARP-009A | PAPSS system and corridor mechanics | Current rulebook, participant docs, settlement flow |
| WARP-009B | Kenya payment corridor impact | Live provider confirmation and anonymised transaction-cost dataset |
| WARP-009C | Petrodollar and reserve-currency data | IMF COFER, BIS, central-bank and balance-of-payments series |
| WARP-009D | BRICS / NDB financing | Primary declarations, NDB portfolio and currency composition |
| WARP-009E | Sanctions and financial chokepoints | Correspondent banking evidence and jurisdiction-specific legal analysis |
| WARP-009F | Technofeudalism and platform power | Platform market structure, cloud concentration, contract and portability analysis |
| WARP-009G | Kenya/Africa strategic autonomy | AU, AfCFTA, EAC and national policy comparison |
| WARP-009H | Impact evaluation design | Baseline, indicator dictionary, counterfactual and data-governance protocol |

No fieldwork or impact evaluation is complete. No partner has been contacted. No transaction dataset has been obtained. No legal conclusions are offered.

## 11. Initial source register

1. PAPSS, “BEAC Joins PAPSS, Connecting Payments between CEMAC and the Rest of Africa” (2026): https://papss.com/media/beac-joins-papss-connecting-payments-between-cemac-and-the-rest-of-africa/
2. PAPSS, “PesaLink and PAPSS Unlock Cross-Border Payments in Local Currencies in Kenya” (2026): https://papss.com/media/pesalink-and-papss-unlock-cross-border-payments-in-local-currencies-in-kenya/
3. Central Bank of Kenya, National Payments System: https://centralbank.go.ke/national-payments-system/
4. IMF, “Digital Payment Innovations in Sub-Saharan Africa” (2025): https://www.elibrary.imf.org/abstract/journals/087/2025/004/article-A001-en.xml
5. UNCTAD, Trade and Development Report 2026, “The Geoeconomics of Development”: https://brasil.un.org/sites/default/files/2026-10/tdr2026_en_0.pdf
6. BIS CPMI, “Enhancing cross-border payments step by step: insights from the 2025 monitoring survey” (27 May 2026): https://www.bis.org/publications/cpmi-brief-13-enhancing-cross-border-payments-step-step-insights-2025-monitoring-survey
7. IMF COFER, Q3 2026 data brief (21 December 2026): https://data.imf.org/en/news/imf%20data%20brief%20december%2021
8. Council on Foreign Relations, Brad W. Setser, “Petrodollars: Myth and Reality” (14 April 2026): https://www.cfr.org/articles/petrodollars-myths-and-reality
9. Government of India, BRICS New Delhi Declaration (12 September 2026): https://www.pmindia.gov.in/en/news_updates/brics-new-delhi-declaration-building-for-resilience-innovation-cooperation-and-sustainability-september-12-2026/
10. New Development Bank Knowledge Portal, “New Development Bank’s Experience with Local Currency Financing”: https://bnkp.ndb.int/thematic-notes/new-development-banks-experience-local-currency-financing
11. Reuters, “BRICS+ payments system feasible, common currency faces hurdles” (30 October 2026): https://www.reuters.com/world/africa/brics-payments-system-feasible-common-currency-faces-report-says-2026-10-30/
12. Matvos and Neiman, NBER Working Paper 35453, “Financial Sanctions and the Global Payments Network” (2026): https://www.nber.org/papers/w35453
13. Bulelani Jili, Oxford School of Global and Area Studies, “Rethinking Digital Sovereignty: Dependency, Power, and Africa's Tech Future” (17 April 2026): https://www.area-studies.ox.ac.uk/article/rethinking-digital-sovereignty-dependency-power-and-africas-tech-future
14. Joel Z. Garrod, “Technofeudalism, or capitalism same as it ever was? Placing the blockchain in global capitalism,” Finance and Society (online 26 December 2025; journal issue 2026): https://www.cambridge.org/core/journals/finance-and-society/article/technofeudalism-or-capitalism-same-as-it-ever-was-placing-the-blockchain-in-global-capitalism/3B699270D241F031A2DCCB988DE83E95

## 12. Synthesis

The strategic objective is not to replace one hegemon with another, nor to build a symbolic alternative currency without the productive, financial and institutional foundations required to sustain it.

The objective is to expand African choice and bargaining power through:
- interoperable African payment infrastructure;
- deeper local-currency liquidity and capital markets;
- productive regional trade;
- accountable multilateral institutions;
- diversified international partnerships;
- locally operable and auditable digital infrastructure;
- community and public control over essential systems.

**Freedom Is a System.** African monetary and digital sovereignty must be demonstrated through institutions, capabilities, measured outcomes and the ability to choose, operate, repair, govern and exit.
