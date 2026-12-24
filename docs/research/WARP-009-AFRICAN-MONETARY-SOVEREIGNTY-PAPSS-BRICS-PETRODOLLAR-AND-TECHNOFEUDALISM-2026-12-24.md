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


---

## 13. Comparative institutional map: alternatives, complements and limits

This section prevents unlike systems from being grouped under the vague label “de-dollarisation”. Each system occupies a different layer.

| System / arrangement | Layer | What it can change | What it cannot establish by itself |
|---|---|---|---|
| PAPSS | African cross-border payment and settlement | Routing, clearing and settlement arrangements for participating African institutions | A common African currency, deep FX markets or productive integration |
| PesaLink / national instant-payment systems | Domestic payment interoperability | Domestic reach, speed and provider connectivity | Cross-border liquidity or monetary union |
| Mojaloop | Open-source payment-system interoperability | Technical switching and interoperability patterns | Currency issuance, central-bank money or regulatory authorisation |
| SWIFT | Financial messaging | Standardised secure financial messages | Currency conversion, settlement asset or finality |
| CIPS | RMB cross-border clearing and settlement infrastructure | Renminbi payment connectivity and clearing | A neutral global currency or universal replacement for dollar markets |
| mBridge | Multi-CBDC cross-border settlement experiment/platform | Testing direct central-bank digital currency settlement arrangements | General retail access, universal legal interoperability or a complete monetary union |
| UPI / Pix | Domestic instant payment infrastructure | Low-friction domestic payment access and potential cross-border links | Independent reserve assets or FX liquidity |
| TARGET services | Eurosystem payment and settlement infrastructure | Euro-area central-bank money settlement | A model directly transferable without equivalent institutions and monetary integration |
| IMF SDR | International reserve asset | Supplementary reserve liquidity and official-sector accounting | A retail currency or general-purpose payment network |
| NDB | Multilateral development finance | Infrastructure and development lending, including local-currency financing | Elimination of currency risk or external funding dependence |
| BRICS payment cooperation | Intergovernmental coordination | Exploration of payment interoperability and local-currency use | A single BRICS currency or unified monetary authority |
| Correspondent banking | International bank-to-bank access | Global currency reach and liquidity | Equal access, low cost or immunity from jurisdictional restrictions |

A useful comparison must identify the exact layer: messaging, routing, clearing, settlement, liquidity, custody, credit, reserve asset, fiscal transfer or governance. “Alternative to SWIFT” is not synonymous with “alternative to the dollar”; “local-currency settlement” is not synonymous with “monetary independence”.

## 14. Concepts and analytical discipline: multilateralism, multipolarity, hegemony and imperialism

Use the following as distinct analytical categories:

- **Multilateralism:** cooperation among three or more states through shared rules, institutions or negotiated processes. Assess representation, voting power, transparency, accountability, dispute resolution and enforceability.
- **Multipolarity:** distribution of material and institutional power across several major centres. It describes a configuration of power, not the fairness of that configuration.
- **Hegemony:** a condition in which one state or coalition has disproportionate capacity to shape rules, institutions, standards and expectations. Assess both material capability and institutional consent/legitimacy.
- **Imperialism:** a family of historical and theoretical explanations for external domination, control or extraction. Define the particular theory being used and identify observable mechanisms rather than using the term as an unsupported label.
- **Dependency:** a structural relationship in which external finance, technology, markets or ownership constrain domestic policy and productive choices.
- **Strategic autonomy:** practical capacity to choose among partners, preserve policy space, negotiate terms and exit arrangements without unacceptable disruption.

For every claim that an institution or state acts imperially, identify: (a) the actor and jurisdiction; (b) the instrument used; (c) the legal or institutional mechanism; (d) the affected population or institution; (e) the documented outcome; (f) plausible alternative explanations; and (g) the evidence that could falsify the claim.

Apply the same standard to US, European, Chinese, Russian, Gulf, Indian, African and other actors. Avoid treating geopolitical blocs as homogeneous. A multilateral institution may reproduce unequal power; a bilateral arrangement may be mutually beneficial; a multipolar order may create several competing dependencies.

## 15. Petrodollar: claims to test, not repeat

The research must distinguish:

1. Dollar denomination of oil contracts.
2. Dollar invoicing and pricing conventions.
3. Dollar payment and clearing.
4. Oil exporters' receipt of dollar proceeds.
5. Investment of exporter surpluses in dollar assets.
6. Dollar use in global bank funding, collateral and credit.
7. The wider reserve-asset and safe-asset role of US Treasury markets.

The term “petrodollar recycling” principally concerns the fifth and sixth mechanisms. It should not be used as a catch-all explanation for every aspect of dollar dominance.

The claim that one 1970s US–Saudi agreement imposed a universal, exclusive dollar-only oil-sale obligation requires primary documentary evidence and careful legal-historical qualification. Do not present it as established fact merely because it is repeated in commentary. The end of Bretton Woods gold convertibility, the oil shocks, financial-market depth, trade invoicing, US Treasury liquidity, network effects and dollar-denominated credit all belong in the explanation.

De-dollarisation claims also require decomposition. A decline in the dollar share of allocated reserves is not the same as a decline in dollar trade invoicing, bank liabilities, foreign-exchange turnover, commodity pricing or international debt issuance. Use IMF COFER, BIS banking and FX statistics, national balance-of-payments data and transaction-level evidence as separate measures.

## 16. Technofeudalism and platform political economy: competing hypotheses

Treat “technofeudalism” as a contested thesis, not a settled description of the entire digital economy.

Compare at least three hypotheses:

- **Platform capitalism:** platform firms accumulate capital, control distribution and compete for markets while remaining within capitalist production and investment relations.
- **Rentier/platform capitalism:** firms extract rents from bottleneck control, intellectual property, network effects, data and infrastructure while still relying on wage labour, capital investment and commodity production.
- **Technofeudalism:** privately controlled digital spaces become sufficiently gatekeeping and rent-based that the analogy to feudal control captures a structural transformation.

Operationalise the debate using:
- market concentration and switching costs;
- share of revenue from access fees, commissions, advertising and rent-like charges;
- ownership and control of compute, data centres, networks and identity infrastructure;
- data portability and interoperability;
- contractual restrictions and unilateral account termination;
- labour conditions and value distribution;
- dependence of public institutions and SMEs on proprietary platforms;
- effective ability to exit without losing customers, records or service continuity.

A platform's size alone does not establish technofeudalism. The analysis must examine ownership, production, competition, labour, rent extraction and governance.

## 17. Impact-evaluation protocol and indicator dictionary

### 17.1 Evaluation unit and comparison

The preferred unit is a **payment corridor × provider type × customer segment × observation period**. National aggregates alone conceal differences between banks, mobile-money providers, SMEs, large firms, remittances and informal traders.

For each sampled transaction, capture only data that can be lawfully and ethically obtained:
- corridor and provider category;
- amount and currencies at each stage;
- quoted and executed FX rate;
- explicit fee, intermediary charge and any deducted amount;
- timestamps for initiation, debit, clearing, settlement and beneficiary availability;
- transaction outcome, rejection, reversal or dispute;
- customer segment and firm size using non-identifying categories;
- source, collection method, missingness and confidence.

Do not collect personal identifiers or transaction-level financial data without an approved purpose, lawful basis, security controls and informed consent where required.

### 17.2 Core metrics

| Metric | Operational definition | Interpretation caveat |
|---|---|---|
| All-in transaction cost | (Explicit fees + FX spread cost + intermediary deductions) / amount sent | FX benchmark and quote timestamp must be documented |
| FX spread cost | Difference between executed rate and a declared reference rate, converted to a common value | Reference rate is not necessarily available to the customer |
| End-to-end time | Beneficiary-available timestamp minus payer initiation timestamp | Separate business hours, calendar time and scheme cut-offs |
| Settlement finality time | Time until the relevant settlement obligation is irrevocable under applicable rules | Do not substitute customer notification time |
| Completion rate | Successfully completed transactions / valid initiated transactions | Define treatment of retries and duplicates |
| Rejection rate | Rejected transactions / valid initiated transactions | Classify liquidity, compliance, data and technical failures |
| Liquidity cost | Cost of prefunding, collateral and liquidity provision per value settled | May be borne by provider and passed through indirectly |
| Currency-conversion dependence | Share of transactions requiring one or more conversions through a third currency | Identify invoice, customer, clearing and settlement currencies separately |
| SME access | Eligible and active SME participants, segmented by size and geography | Registrations are not active usage |
| Trade additionality | Incremental trade relative to a credible comparison group or counterfactual | Transaction growth alone is not causal evidence |
| Resilience | Availability, recovery time, failed transaction exposure and successful fallback | Include provider, network, power and liquidity failures |
| Local value capture | Local employment, fees retained, skills, procurement and institutional capacity | Avoid counting gross payment volume as local value |
| Exit capability | Demonstrated migration of data/workloads/providers without unacceptable loss | Policy statements are not a tested exit |

### 17.3 Evaluation design

Use a staged design:
1. **Baseline:** record pre-adoption costs, routes, volumes, settlement times, failures and user segments.
2. **Process evaluation:** establish which institutions and corridors are actually operational and how transactions flow.
3. **Outcome evaluation:** measure changes for users who can access the new route.
4. **Counterfactual:** where feasible, compare with similar corridors, providers or eligible users not yet using the system; account for selection bias and concurrent changes.
5. **Distributional analysis:** identify who receives savings and who bears new onboarding, compliance, liquidity or technology costs.
6. **Resilience evaluation:** test documented outage and fallback performance using controlled, authorised methods.
7. **Publication:** disclose sample, denominator, period, missingness, method, confidence intervals where appropriate and limitations.

A difference-in-differences design may be considered only if parallel-trend assumptions and comparable treatment/control groups are credible. Otherwise, use descriptive results and clearly label attribution as unresolved.

### 17.4 Theory of change and additionality

The causal chain to test is:

**Infrastructure and institutional inputs → operational connectivity → actual use → lower friction / better liquidity / greater reliability → changed firm and household behaviour → additional trade and productive investment → longer-run resilience and welfare.**

Every arrow is a hypothesis. For example, lower payment friction may not produce more trade if the binding constraint is transport, customs, working capital, electricity, market access, production capacity or political instability.

### 17.5 Risks and unintended consequences

Include, at minimum:
- local-currency liquidity shortages and asymmetric FX exposure;
- hidden conversion costs and opaque rate-setting;
- concentration in a small number of hubs or settlement banks;
- operational and cyber single points of failure;
- compliance exclusion of informal and small traders;
- surveillance, data misuse and weak redress;
- new dependence on a regional dominant currency or provider;
- currency substitution and destabilising capital flows;
- external debt and import dependence remaining unchanged;
- benefits accruing mainly to large banks or high-volume firms;
- regulatory arbitrage and unclear accountability across borders.

## 18. Kenya case-study protocol

The Kenya work should connect national and regional payment infrastructure to actual trade and business constraints without assuming that announced partnerships imply universal live availability.

Priority institutional map:
- Central Bank of Kenya: payment-system oversight, KEPSS, monetary and FX policy.
- PesaLink and participating regulated institutions: domestic payment access and any live PAPSS corridors.
- PAPSS/Afreximbank: scheme rules, settlement model, liquidity and corridor participation.
- EAC/EAPS and COMESA/REPSS: regional alternatives and complements.
- Mobile-money operators and licensed PSPs: reach, agent distribution, fees and customer access.
- SMEs, exporters, importers and cross-border traders: realised costs, reliability and economic additionality.
- CA and ODPC: connectivity authorisation, data protection and relevant infrastructure governance.

A pilot study design should first use public documentation and synthetic examples. Any interviews, participant observation, access to provider data or live transaction study requires a separately approved protocol, informed consent where applicable, data minimisation, secure handling and regulatory review. No fieldwork is represented as completed.

## 19. Research decision rules and unresolved evidence

Do not move from research to an implementation recommendation until the following are evidenced:
- current PAPSS rulebook and settlement-model definitions;
- actual Kenya corridor participants, supported currency pairs and live service scope;
- end-to-end cost and settlement evidence, including FX and liquidity;
- applicable legal and regulatory obligations for each participating entity;
- data governance, dispute resolution and liability allocation;
- credible evidence of user benefit beyond network reach or transaction count;
- interoperability and exit options;
- operational resilience and security assurance.

Where primary sources conflict, preserve both claims, record publication dates and request clarification from the responsible institution. Do not average incompatible settlement descriptions or choose the more favourable interpretation.

## 20. Additional primary and comparative source leads

These sources are research entry points; each claim must be checked against the specific document, date, definition and methodology before use.

- PAPSS — official system description, operating model and participant information: https://papss.com/
- Central Bank of Kenya — National Payments System and payment infrastructure: https://centralbank.go.ke/national-payments-system/
- IMF Data — Currency Composition of Official Foreign Exchange Reserves (COFER): https://data.imf.org/COFER
- BIS — Committee on Payments and Market Infrastructures: https://www.bis.org/cpmi/
- Federal Reserve — The International Role of the U.S. Dollar: https://www.federalreserve.gov/econres/ifdp/the-international-role-of-the-us-dollar.htm
- New Development Bank — institutional strategy, annual reports and local-currency finance: https://www.ndb.int/
- BRICS — declarations and official summit documents through the relevant national presidency: use primary government publication, not secondary summaries alone.
- CIPS — official system information: https://www.cips.com.cn/en/
- BIS Innovation Hub — mBridge project material: https://www.bis.org/about/bisih/topics/cbdc/mcbdc_bridge.htm
- TARGET services — Eurosystem payment and settlement documentation: https://www.ecb.europa.eu/paym/target/html/index.en.html
- Mojaloop — technical architecture and documentation: https://docs.mojaloop.io/
- UNCTAD — Trade and Development reports and debt/trade analysis: https://unctad.org/publications
- World Bank — Global Findex and payment-system evidence: https://www.worldbank.org/en/publication/globalfindex
- GSMA — State of the Industry Report on Mobile Money: https://www.gsma.com/sotir/
- Open-source platform governance and digital sovereignty scholarship should be sourced from peer-reviewed publications and primary platform contracts/terms, not only advocacy commentary.

## 21. Revision record

**2026-12-24 — impact and political-economy expansion:** Added a layered comparison of payment, messaging, settlement, reserve and development-finance systems; definitions and evidence discipline for multilateralism, multipolarity, hegemony, imperialism, dependency and strategic autonomy; a petrodollar claim-testing framework; competing technofeudalism hypotheses; transaction-level impact indicators; counterfactual evaluation protocol; unintended-consequence register; and Kenya case-study safeguards. This is a documentation and research-design update, not completed empirical evaluation.
