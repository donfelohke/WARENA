# Kenya Electric Mobility & Sovereign Computing — Research Dossier

**Research baseline:** 2 December 2026  
**Domain:** Electric mobility · SDV / SDx · Embedded and edge computing · Energy systems · Digital sovereignty  
**Status:** Research synthesis only. No vehicle, charging station, battery system, fleet platform or embedded deployment is claimed.

> **Core thesis:** Kenya's electric-mobility transition is not only a vehicle-adoption story. It is the emergence of a connected industrial and infrastructure system spanning vehicles, batteries, charging and swapping networks, electricity markets, software platforms, finance, standards, skills and public institutions.

WARENA should study this ecosystem as a practical systems-engineering domain. The near-term opportunity is not to build a new vehicle operating system or compete with vehicle manufacturers. It is to understand the digital and infrastructure layers, identify open standards and mature upstream projects, and develop sovereign, reproducible and human-governed capabilities where a demonstrable gap exists.

## 1. Executive assessment

Kenya has moved beyond a small EV pilot market, with electric motorcycles and other two- and three-wheelers accounting for most registrations. Government policy has moved from adoption incentives toward institutional coordination, county implementation, standards, legal frameworks and industrial development. Commercial activity includes electric buses, local assembly, battery swapping and public charging.

The market remains uneven. Nairobi is disproportionately served by charging infrastructure; financing, interoperability, battery lifecycle management, skills and regulatory execution remain constraints. Headline registration counts are date- and definition-sensitive and must be quoted with reporting date and vehicle-category scope.

For WARENA, the highest-value research questions concern:
1. open and interoperable charging and battery-swap infrastructure;
2. embedded Linux, RTOS and vehicle-edge software;
3. secure fleet, charging and energy-management systems;
4. local data governance, privacy and software ownership;
5. reproducible software supply chains and long-term maintenance;
6. institutional and cooperative models for shared infrastructure.

## 2. Market snapshot — preserve dated observations

### 2.1 EV registrations

The following observations are not directly interchangeable:

| Observation | Reported figure | Interpretation |
|---|---:|---|
| NTSA data reported by Business Daily | 35,661 EVs as of January 2026 | Breakdown included 33,374 motorcycles, 1,065 three-wheelers, 591 station wagons and smaller counts of buses, minibuses, saloons, vans, lorries and prime movers. |
| Kenya Power / EMAK statements | More than 35,000 by end-2025 | Broad sector headline, predominantly two-wheelers. |
| Ministry of Roads and Transport county implementation workshop | More than 50,000 as of June 2026 | Government-reported figure; motorcycles remained the majority. |
| Business Daily report on SUN Mobility | About 39,324 | Later industry report differing from the Ministry's June figure; underlying extraction date and category coverage need reconciliation. |

**Conclusion:** the supplied 35,000–40,000 band is a useful earlier snapshot, but is not the strongest description of the market by mid-2026. The Ministry reported more than 50,000 by June 2026. WARENA should preserve each dated observation and seek the underlying NTSA registration dataset before publishing a definitive December total.

Sources:
- [Business Daily: NTSA registration breakdown as of January 2026](https://www.businessdailyafrica.com/bd/corporate/industry/regulator-caps-electric-vehicles-charging-costs-5603798).
- [Ministry of Roads and Transport: county-level implementation](https://www.transport.go.ke/index.php/node/792).
- [Kenya Power: e-mobility revenue and adoption indicators](https://newsroom.kplc.co.ke/articles/kenya-power-earns-kshs382-million-e-mobility-revenue-in-34-months-sets-stage-for-the-4th-annual-ev-conference-and-expo-in-nairobi).
- [Business Daily: SUN Mobility and sector estimates](https://www.businessdailyafrica.com/bd/corporate/companies/entry-of-battery-swap-company-brings-more-ev-makers-to-kenya--5587062).

### 2.2 Charging and electricity demand

Kenya Power reported:
- KSh 382 million cumulative EV-charging electricity revenue from July 2023 to April 2026;
- monthly revenue rising from KSh 873,907 in July 2023 to KSh 35.25 million in February 2026;
- electricity sales rising from 13,500 kWh in July 2023 to more than 1.5 million kWh in April 2026 — described as 113-fold growth;
- projected e-mobility electricity sales revenue of KSh 5.9 billion by 2030.

The 113-fold figure refers to electricity units sold over the stated period, not revenue growth of 113 percent. KSh 5.9 billion is a projection, not realised revenue.

The approximately 235 charging-station figure and Africa ranking supplied in the research brief remain a research lead, not a verified current national inventory. A Ministry report in May 2026 stated that approximately 90% of charging infrastructure was concentrated in Nairobi. These measures may count different types of public, private, semi-public or depot chargers. A national geospatial inventory recording location, connector, rated power, uptime and public-access status is needed.

Sources: [Kenya Power, 21 May 2026](https://newsroom.kplc.co.ke/articles/kenya-power-earns-kshs382-million-e-mobility-revenue-in-34-months-sets-stage-for-the-4th-annual-ev-conference-and-expo-in-nairobi); [Ministry of Roads and Transport](https://www.transport.go.ke/index.php/node/792); [Business Daily charging and NTSA figures](https://www.businessdailyafrica.com/bd/corporate/industry/regulator-caps-electric-vehicles-charging-costs-5603798).

### 2.3 Electricity mix — generation is not installed capacity

The shorthand that Kenya's electricity is “about 90% renewable” needs a date and denominator. EPRA's biannual FY 2025/26 report states that for July–December 2025:
- 78.79% of energy supplied to the national grid came from renewable sources;
- 12.10% was imported;
- 9.11% came from thermal plants;
- renewable installed capacity at December 2025 was 80.60% of total installed capacity.

Installed capacity share is not actual generation or energy supplied. Imports are a separate category and should not be silently counted as domestic renewable generation. The renewable share varies by reporting period, hydrology, geothermal/wind availability, imports and dispatch.

**WARENA rule:** quote EPRA's period-specific generation/supply mix and installed-capacity mix separately. Do not repeat an unqualified 90% figure as a current constant.

Primary source: [EPRA Biannual Energy & Petroleum Statistics Report 2025/2026](https://epra.go.ke/sites/default/files/2026-03/Biannual%20Statistics%20Report%202025-2026.pdf).

## 3. Policy, institutions and regulation

### 3.1 National Electric Mobility Policy

The Ministry of Roads and Transport officially launched the National Electric Mobility Policy on 3 February 2026. The Ministry's later account says Cabinet adopted it in July 2025 and it was designated Sessional Paper No. 3 of 2026.

The policy addresses adoption, institutional coordination, local manufacturing and upstream components, charging infrastructure, skills, standards and fiscal/non-fiscal measures. Its implementation plan sets actions and target dates; a policy target or scheduled committee is not proof that an action has been completed.

Sources: [Ministry launch, 3 February 2026](https://www.transport.go.ke/node/730); [Final National Electric Mobility Policy](https://www.transport.go.ke/sites/default/files/Emobility%20Policy%20Final.pdf); [Policy implementation plan](https://www.industrialization.go.ke/sites/default/files/2026-02/Emobility_Policy.pdf).

### 3.2 Institutional and county implementation

The Ministry's 11 May 2026 report describes a three-tier structure:
- Steering Committee;
- Implementation Team;
- five Technical Working Groups.

It describes work with the Council of Governors on county implementation and a proposed model County Electric Mobility Bill. The same report states approximately 90% of charging infrastructure was concentrated in Nairobi at that time.

Partner-supported work reported by the Ministry includes:
- GIZ: one-stop e-mobility data platform;
- University of California, Davis and ICCT: light-duty vehicle efficiency standards;
- WRI: Road Maintenance Levy Fund implications and medium/heavy-duty vehicle decarbonisation;
- IFC: draft National Electric Mobility Bill and National E-Mobility Strategy;
- UNEP: two- and three-wheeler fuel-economy standards.

These are reported programmes and support arrangements; track actual deliverables, publication dates and legal status separately.

Source: [Ministry of Roads and Transport: county-level implementation](https://www.transport.go.ke/index.php/node/792).

### 3.3 Legal pipeline and fiscal measures

The Ministry and IFC announced a cooperation agreement on 24 August 2026 to support an E-Mobility Bill, attendant regulations, institutional frameworks, targets, incentive review and investment conditions. This indicates that the policy is still being translated into a fuller statutory and regulatory framework.

Do not describe a draft Bill, proposed county law or policy commitment as enacted law. Commercial deployment must check the latest Kenya Gazette, EPRA instruments, KEBS standards, NTSA requirements, county permits, electrical installation rules, environmental obligations and applicable data-protection law.

Source: [Ministry / IFC cooperation agreement, 24 August 2026](https://www.transport.go.ke/new-partnership-accelerate-kenyas-e-mobility-transition).

Kenya Power's June 2026 notice summarises tax measures then being applied to EVs and batteries. Exact eligibility depends on tariff heading, vehicle category, assembly status, origin, effective dates and current Finance Act / EACCMA / VAT schedules. Do not generalise one category's treatment to every EV, component or importer.

EPRA's September 2026 tariff amendment removed the former absolute 15,000 kWh monthly ceiling for the e-mobility tariff and introduced an energy-consumption-threshold approach. The revised treatment applies the relevant time-of-use framework above the applicable threshold. It is more accurate to say the hard ceiling was replaced with a threshold mechanism, not that all consumption is unconditionally billed at one preferential rate.

Sources: [Kenya Power e-mobility tariff onboarding, 4 June 2026](https://newsroom.kplc.co.ke/articles/kenya-power-kicks-off-customer-transition-to-e-mobility-tariff); [The Star: EPRA tariff amendment, 21 September 2026](https://www.the-star.co.ke/business/kenya/2026-09-21-epra-clears-hurdle-for-kenyas-ev-expansion).

## 4. Infrastructure and business models

### 4.1 Public and corridor charging

A functioning charging network requires more than installing a charger:
- site acquisition, grid connection and electrical design;
- charger selection, installation, inspection and maintenance;
- connector and communication compatibility;
- metering, tariffs, payment and receipts;
- uptime monitoring, remote diagnostics and incident response;
- clear access, pricing and customer-support information;
- load management and, where justified, solar/storage integration.

The next evidence requirement is a station-level inventory recording location, operator, connector, rated power, tariff, access conditions, uptime and last verification date.

### 4.2 Battery swapping

Swapping is relevant to high-utilisation motorcycles and three-wheelers because it can reduce downtime and separate vehicle purchase from battery acquisition. It also creates a shared infrastructure and platform-governance problem.

SUN Mobility launched a Kenyan network in 2026. Industry reporting described an initial 35 stations in Nairobi and Mombasa, with vehicles from multiple manufacturers and partnerships involving Vivo Energy. Its platform includes battery and station management software. These are company-reported capabilities and industry reporting; actual interoperability, commercial terms, uptime, battery health, warranty and geographic coverage require independent verification.

A Kisumu-based E-Safiri network is also reported as supporting multiple OEMs. Do not infer nationwide interoperability from the existence of more than one multi-brand operator.

Critical questions:
- Who owns each battery and bears residual-value risk?
- Is battery compatibility genuinely multi-OEM or limited to a certified partner list?
- Are mechanical, electrical, BMS, communications and safety interfaces documented?
- Can riders switch providers without losing vehicle functionality or accumulated value?
- Who controls battery telemetry, rider identity, location and payment records?
- What happens when an operator exits, changes prices or loses connectivity?
- How are damaged, degraded and end-of-life batteries tested, transported, reused and recycled?

Sources: [Business Daily: SUN Mobility Kenya entry, 7 September 2026](https://www.businessdailyafrica.com/bd/corporate/companies/entry-of-battery-swap-company-brings-more-EV-makers-to-kenya--5587062); [electrive: SUN Mobility network, 31 August 2026](https://www.electrive.com/2026/08/31/sun-mobility-launches-battery-swapping-network-in-kenya/).

### 4.3 Local assembly and manufacturing

Examples include:
- KVM / CFAO Mobility Kenya and BasiGo: Kenyan assembly of King Long electric buses in Thika;
- passenger-EV assembly initiatives in Mombasa;
- the proposed Endelevu Enterprise Corporation investment announced in October 2026.

The Ministry of Investments, Trade and Industry describes the Endelevu MoU as a proposed KSh 389.4 billion investment, targeting annual production of 50,000 four-wheel vehicles, 100,000 two-wheelers and light-mobility vehicles, and 1,000 solar-powered charging hubs.

**Status discipline:** this is a proposed investment under an MoU, not proof that factories, capacity, jobs, financing or charging hubs have been delivered. Track financial close, land, construction, equipment commissioning, local-content commitments, production start and verified output separately.

Sources: [MITI: proposed KSh 389.4bn investment, 17 October 2026](https://www.miti.go.ke/sites/default/files/2026-10/MITI%20OPEN-01.._0.pdf); [Business Daily: EV assembly developments, 5 February 2026](https://www.businessdailyafrica.com/bd/corporate/industry/manufacturing/the-quiet-rise-of-chinese-electric-car-assembly-in-kenya-5349492); [CFAO / KVM and BasiGo assembly announcement](https://www.linkedin.com/posts/cfao-mobility-kenya_cfaomobilitydriveskenya-activity-7372227914919985152-D4MX).

## 5. Technical architecture: the electric-mobility system

An EV ecosystem can be modelled as interacting planes. They should be independently secure, observable and replaceable.

| Plane | Components | WARENA research concerns |
|---|---|---|
| Vehicle control | VCU, BMS, inverter, sensors, actuators, telematics | Embedded OS, RTOS, diagnostics, secure boot, update boundaries |
| Energy interface | EVSE, smart meter, charger controller, grid connection | Electrical safety, metering, load management, interoperability |
| Swap infrastructure | Battery packs, BMS, swap cabinet, station controller | Battery identity, compatibility, safety, lifecycle and offline operation |
| Fleet operations | Vehicle assignment, maintenance, dispatch, charging schedules | Local-first services, open APIs, data portability and resilience |
| Network operations | Station discovery, reservations, pricing, payments, remote monitoring | Protocols, identity, access control, uptime and incident handling |
| Energy coordination | Utility tariffs, time-of-use, solar, storage, demand response | Grid-aware scheduling, privacy and measurement |
| Software supply chain | Source, build systems, signing, SBOM, OTA, vulnerability response | Reproducibility, provenance, key custody and rollback |
| Institutional governance | Regulators, counties, utilities, OEMs, operators, riders | Accountability, competition, data rights and continuity |

### 5.1 Vehicle and edge computing

Study automotive-grade Linux, embedded Linux, RTOS, hypervisors and microcontroller firmware as distinct choices. A fleet-management computer, infotainment system, BMS and safety-critical motor/brake controller do not share one generic compute profile.

Upstream ecosystems to investigate:
- [Automotive Grade Linux](https://www.automotivelinux.org/) — open automotive Linux and SoDeV reference platform.
- [Eclipse SDV](https://sdv.eclipse.org/) — open automotive software ecosystem.
- [Eclipse S-CORE](https://projects.eclipse.org/projects/automotive.score) — shared software core for high-performance automotive ECUs.
- [Yocto Project](https://www.yoctoproject.org/) — embedded Linux build framework.
- [Zephyr](https://www.zephyrproject.org/) — embedded RTOS.
- [AUTOSAR](https://www.autosar.org/) — automotive software architecture standards.

These are research candidates, not a WARENA-approved vehicle stack. Safety certification, hardware support, licensing, governance and supplier lifecycle must be assessed per use case.

### 5.2 Charging protocols and interoperability

Investigate standards and protocols before designing integrations:
- IEC 61851 and IEC 62196 for conductive charging systems and connectors;
- ISO 15118 for vehicle-to-grid communication and related charging functions;
- OCPP for communication between charging stations and central management systems;
- OCPI for roaming and exchange between e-mobility service providers;
- CAN / CAN-FD and Automotive Ethernet for vehicle networks;
- applicable KEBS adoptions, EPRA requirements and Kenya Gazette instruments.

These standards serve different interfaces and are not interchangeable. Their inclusion does not assert every Kenyan operator implements them or every local installation complies. Confirm current editions, Kenyan adoptions, certification requirements and implementation profiles.

### 5.3 Battery systems and circularity

Battery management is a safety, data and lifecycle problem. Research must cover cell chemistry, pack design, thermal management, BMS firmware, state-of-health estimation, abuse testing, traceability, warranty, second-life use, transport and recycling. A displayed state-of-charge is not an independent safety assessment.

Evaluate battery passport and traceability approaches for useful data, ownership, access, portability and privacy rather than adopting a label alone.

### 5.4 OTA and cybersecurity

A responsible update architecture requires:
- signed metadata and firmware images;
- secure boot and chain-of-trust design;
- key provisioning, rotation, revocation and recovery;
- version policy and anti-rollback controls;
- staged deployment, health checks and safe fallback;
- power-loss and interrupted-update tests;
- vulnerability disclosure and support periods;
- audit trails and accountable human release approval.

A remote fleet platform must not become an unrestricted remote-control channel. Safety-critical vehicle functions require domain-specific assurance and strict separation from ordinary fleet administration.

## 6. Digital sovereignty and Kenyan context

Digital sovereignty is not simply hosting a cloud server in Kenya. It includes who can inspect, operate, repair, update, migrate, audit and continue the system when a vendor, network, cloud account or commercial relationship disappears.

WARENA's research should test:
1. **Local operability:** essential vehicle and station functions continue safely during internet loss.
2. **Data control:** purpose, minimisation, retention, access, export and deletion policies for rider, vehicle and location data.
3. **Interoperability:** documented interfaces and credible switching between providers.
4. **Software freedom:** source availability, licence compatibility, buildability and rights to modify or maintain.
5. **Security continuity:** key custody, incident response, vulnerability fixes and end-of-support arrangements.
6. **Economic transparency:** battery lease terms, charging tariffs, financing, maintenance, downtime and total cost of ownership.
7. **Public interest:** fair access for independent riders, cooperatives, counties and smaller operators.

Kenya's Data Protection Act and ODPC guidance should be included in any data architecture review. Vehicle location, rider identity, trip histories and payment information can be personal data. Lawful basis, transparency, security safeguards, retention limits and data-subject rights need to be addressed. Consent alone does not resolve every processing obligation.

## 7. WARENA / IKAI / GENJE research alignment

### WARENA — GRIT / infrastructure
- embedded and edge Linux research;
- reproducible cross-compilation and build pipelines;
- open-source software and SBOM inventories;
- secure update and rollback design;
- charging/fleet observability and local-first operation;
- network and service reliability;
- human-governed privileged automation.

### IKAI — REFLECTION / human interaction
- opt-in driver and operator interfaces;
- privacy-preserving sensing;
- accessibility and contextual information;
- local display and interaction systems;
- explicit consent and transparent data handling.

### GENJE ZA WARENA — EXPRESSION / experience
- human-centred mobility interfaces;
- rider-facing information design;
- public education and creative communication;
- accessible dashboards and service experiences.

These are research relationships, not claims that the three practices are building an EV product. WARENA remains a technical capability practice; any commercial activity must respect the established NAKEBUSEN transaction boundary.

## 8. Research work packages

| ID | Work package | Core questions | Deliverable |
|---|---|---|---|
| KEM-01 | Market data reconciliation | Which NTSA datasets explain 35,661, 39,324 and 50,000+ observations? | Dated EV register with category definitions |
| KEM-02 | Policy and legal tracker | Which actions, bills, regulations and standards are adopted, draft or pending? | Evidence-backed implementation register |
| KEM-03 | Charging infrastructure map | Where are chargers, their power ratings, access rules, tariffs and uptime? | Geospatial station inventory |
| KEM-04 | Battery-swap interoperability | Which battery, BMS, connector and network interfaces are shared? | OEM/operator compatibility and lock-in matrix |
| KEM-05 | Embedded platform comparison | Which workloads fit Linux, RTOS, hypervisor or microcontroller firmware? | Workload-to-platform matrix |
| KEM-06 | Charging protocols | Which standards are adopted and implemented by Kenyan operators? | Protocol and compliance matrix |
| KEM-07 | OTA and cybersecurity | How are signing, key custody, anti-rollback and recovery implemented? | Threat model and lifecycle requirements |
| KEM-08 | Energy and grid integration | What tariffs, load profiles, solar/storage and demand-response opportunities exist? | Charging-load and tariff analysis |
| KEM-09 | Data governance | Who controls vehicle, rider, station and payment data? | Data-flow map and governance requirements |
| KEM-10 | Local manufacturing | Which projects are financed, under construction, commissioned and producing? | Milestone-based capacity register |
| KEM-11 | Finance and rider economics | What are TCO, financing terms, battery lease costs and downtime? | Use-case economics model |
| KEM-12 | Skills and repair ecosystem | What local skills, tools, parts and independent repair capacity exist? | Skills and maintenance map |

## 9. Priority use cases for comparative analysis

Do not select a commercial pilot yet. Compare representative operating patterns:
1. **Urban boda-boda:** high daily utilisation, short stops, battery swapping, mobile payments and high sensitivity to downtime.
2. **County and peri-urban delivery:** mixed route lengths, depot charging, local maintenance and intermittent connectivity.
3. **Electric bus operations:** depot charging, route scheduling, high-power loads, fleet uptime and battery warranties.
4. **Public charging site:** grid connection, time-of-use tariffs, charger uptime, payment interoperability and remote maintenance.
5. **Community / cooperative charging hub:** shared asset ownership, transparent accounting, equitable access and local governance.

Each model needs independently measured energy use, utilisation, tariff, financing, maintenance, battery degradation, insurance, residual value and downtime. Vendor savings claims must be labelled as vendor claims until independently tested.

## 10. Principal risks and controls

| Risk | Severity | Research/control response |
|---|---|---|
| Proprietary battery and swap lock-in | High | Compatibility disclosure, open interfaces, rider portability and competition review |
| Charging concentration in Nairobi | High | County-level coverage and service-equity analysis |
| Unclear standards or inconsistent implementation | High | KEBS/EPRA/NTSA/Gazette verification and conformance testing |
| Battery safety and end-of-life failures | Critical | BMS, transport, fire, storage, reuse and recycling requirements |
| Remote compromise of vehicles or chargers | Critical | Segmentation, identity, signed updates, key management and incident response |
| Platform/cloud dependency | High | Local safe operation, data export, documented interfaces and exit plans |
| Financing and battery residual-value risk | High | Transparent TCO and sensitivity analysis |
| Investment MoU not converted to production | Medium–High | Track financial close, construction, commissioning and verified output |
| Weak or inconsistent market statistics | Medium–High | Preserve dated observations and original datasets |
| Skills and repair bottlenecks | High | Training, diagnostic access, parts availability and independent repair capacity |

## 11. Evidence and status discipline

Use these labels consistently:
- **Verified primary-source statement:** published by the responsible ministry, regulator, utility or project owner.
- **Reported secondary-source figure:** credible media or industry-body report; trace to original data where possible.
- **Vendor claim:** performance, savings, coverage or capability claimed by a commercial operator.
- **Policy commitment:** stated objective or scheduled action, not proof of implementation.
- **Proposed investment:** MoU, announcement or proposal, not commissioned capacity.
- **WARENA assessment:** analytical conclusion, distinguished from source fact.
- **Unverified / unresolved:** evidence is insufficient or conflicting.

## 12. Immediate research priorities

1. Reconcile official EV registrations by vehicle class and date.
2. Obtain a national charging-site dataset and define what counts as a station or charger.
3. Read the exact EPRA tariff amendment and current KEBS/EPRA/NTSA instruments.
4. Map charging and battery-swap operator interfaces, ownership and data practices.
5. Compare AGL, Yocto, Zephyr and Eclipse SDV against concrete non-safety-critical edge workloads before any embedded build.
6. Establish a source-backed register of local assembly projects and actual delivery milestones.
7. Assess rider economics and battery lifecycle costs before making affordability or savings claims.

## 13. Source register

| Source | Date / period | Evidence used |
|---|---|---|
| Ministry of Roads and Transport — policy launch | 3 Feb 2026 | Official policy launch |
| National e-Mobility Policy and implementation plan | 2026 | Policy scope, actions and target dates |
| Ministry of Roads and Transport — county implementation | 11 May 2026 | 50,000+ June 2026 reported registrations, governance tiers, Nairobi concentration and partner programmes |
| Ministry / IFC cooperation agreement | 24 Aug 2026 | Draft Bill, regulations and implementation support |
| Kenya Power e-mobility revenue announcement | 21 May 2026 | KSh 382m revenue, 113-fold electricity sales growth |
| EPRA Biannual Statistics Report 2025/26 | Jul–Dec 2025 | Renewable energy supplied and installed capacity shares |
| EPRA tariff amendment reporting | 21 Sep 2026 | Change to 15,000 kWh e-mobility tariff ceiling |
| Business Daily / NTSA registration report | Jan 2026 data | 35,661 registrations and category breakdown |
| Business Daily — SUN Mobility | 7 Sep 2026 | Reported 35 stations, operator model and 39,324 market estimate |
| MITI | 17 Oct 2026 | Proposed KSh 389.4bn MoU and intended capacities |
| Business Daily — assembly | 5 Feb 2026 | Passenger EV assembly developments |
| electrive — SUN Mobility | 31 Aug 2026 | Battery-swap network reporting |

### Source links
- [National Electric Mobility Policy launch](https://www.transport.go.ke/node/730)
- [National Electric Mobility Policy PDF](https://www.transport.go.ke/sites/default/files/Emobility%20Policy%20Final.pdf)
- [Policy implementation plan](https://www.industrialization.go.ke/sites/default/files/2026-02/Emobility_Policy.pdf)
- [County-level implementation and market update](https://www.transport.go.ke/index.php/node/792)
- [Ministry / IFC implementation partnership](https://www.transport.go.ke/new-partnership-accelerate-kenyas-e-mobility-transition)
- [Kenya Power e-mobility revenue](https://newsroom.kplc.co.ke/articles/kenya-power-earns-kshs382-million-e-mobility-revenue-in-34-months-sets-stage-for-the-4th-annual-ev-conference-and-expo-in-nairobi)
- [EPRA Biannual Statistics Report 2025/26](https://epra.go.ke/sites/default/files/2026-03/Biannual%20Statistics%20Report%202025-2026.pdf)
- [EPRA tariff amendment reporting](https://www.the-star.co.ke/business/kenya/2026-09-21-epra-clears-hurdle-for-kenyas-ev-expansion)
- [NTSA registration figures reported by Business Daily](https://www.businessdailyafrica.com/bd/corporate/industry/regulator-caps-electric-vehicles-charging-costs-5603798)
- [SUN Mobility market entry](https://www.businessdailyafrica.com/bd/corporate/companies/entry-of-battery-swap-company-brings-more-ev-makers-to-kenya--5587062)
- [Endelevu proposed investment — MITI](https://www.miti.go.ke/sites/default/files/2026-10/MITI%20OPEN-01.._0.pdf)
- [Kenya EV assembly developments](https://www.businessdailyafrica.com/bd/corporate/industry/manufacturing/the-quiet-rise-of-chinese-electric-car-assembly-in-kenya-5349492)

---

**WARENA · GRIT · SOVEREIGN SYSTEMS**  
**Beautiful Roots. Sovereign Futures.**  
**Freedom Is a System.**
