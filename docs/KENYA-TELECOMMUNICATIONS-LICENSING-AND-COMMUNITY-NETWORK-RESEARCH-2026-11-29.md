# Kenya Telecommunications Licensing — WARENA Regulatory Research

**Research date:** 2026-11-29  
**Status:** REGULATORY RESEARCH · NOT LEGAL ADVICE · NO LICENCE DETERMINATION  
**Programme:** [FELOH ecosystem revamp · Corpus issue #78](https://github.com/donfelohke/feloh-corpus/issues/78)  
**Authority:** Communications Authority of Kenya (CA) and applicable Kenyan law  
**Related:** [WARENA sovereign computing and community infrastructure feasibility study](WARENA-SOVEREIGN-COMPUTING-AND-COMMUNITY-INFRASTRUCTURE-FEASIBILITY-AND-INSTITUTIONAL-DESIGN-STUDY-2026-11-29.md)

## 1. Executive determination

WARENA must distinguish software engineering from operating regulated communications infrastructure or providing regulated communications services.

The governing statutory starting point is section 24 of the Kenya Information and Communications Act, Cap. 411A: the accessible Revised Edition 2015 text states that a person must not operate a telecommunication system or provide telecommunication services except under a valid licence granted under the Act. The exact application to a proposed activity depends on the statutory definitions, current amendments, licence terms, exemptions, technical facts and the CA's current framework.

The CA's current market-structure page states that the technology- and service-neutral Unified Licensing Framework (ULF) was restructured in April 2026 into five broad groups and 19 distinct licence categories. This is the current planning reference for WARENA, not the older 2023/2024 ULF register.

**No WARENA activity is declared exempt or licensable by this research note.** A licence decision requires a precise description of who owns, operates and controls the equipment and network; who provides service; to whom; where; using which spectrum, numbering and interconnection resources; and whether payment or resale is involved.

## 2. Current legal and regulatory source hierarchy

1. Kenya Information and Communications Act, Cap. 411A, including amendments in force on the date of the proposed activity.
2. Current gazetted regulations and legal notices made under the Act.
3. Current CA market structure, licence terms, fee schedules, spectrum rules, numbering plans and type-approval requirements.
4. The specific licence, authorization, exemption and conditions applicable to the operator and activity.
5. Written CA clarification and qualified Kenyan legal advice for borderline or novel models.

The accessible Act PDF is labelled Revised Edition 2015. It is useful for locating section 24 and the statutory structure, but it is not a consolidated 2026 amendment history. Before relying on it for a legal opinion, obtain the current consolidated Act and check every subsequent amendment.

The Ministry-hosted PDF titled *Kenya Information and Communications (General Licensing) Regulations, 2026* has a blank “LEGAL NOTICE NO.” field in the copy reviewed. It must therefore be treated as a draft/proposed text unless a corresponding numbered Gazette legal notice and commencement evidence are located. Do not cite that PDF as an enacted regulation or use its draft numbering as operative law.

## 3. Current CA Unified Licensing Framework — April 2026

The CA's current public market-structure page identifies five groups:

| Group | Categories shown by CA | WARENA relevance to assess |
|---|---|---|
| National Infrastructure | Network Facilities Provider (NFP) Tier 1, Tier 2 and Tier 3 | Ownership, construction or operation of communications facilities; spectrum and geographic reach |
| National Infrastructure & Services | Micro Network and Service Provider (MNSP); Community Network and Services Provider (CNSP); Private VSAT (foreign hub) | County-scale and community networks, own-use VSAT |
| International Infrastructure & Services | Landing Rights Authorization; International Gateway Systems and Services | International gateway, satellite and submarine cable infrastructure |
| Services | Applications Service Provider (ASP); Content Service Provider (CSP); E-CSP; Dot KE registrar; equipment distributor/contractor/vendor; Public Communications Access Centre; BPO | Service-layer activity, content delivery, equipment business and public access |
| Technical Personnel | Telecommunications Engineering Personnel; Telecommunications Systems Professionals | Individual professional licensing requirements where relevant |

The CA page says the framework has 19 distinct licence categories. The current category names and exact scope should be checked against the latest CA market-structure and terms-and-conditions documents before any application or operational launch.

### 3.1 Infrastructure categories with direct community-network relevance

The CA's May 2026 *Telecommunications Market Structure* PDF describes:

- **NFP Tier 1:** countrywide communications infrastructure; the only category identified in the table for national access-spectrum reservation. It also permits commercial data centres.
- **NFP Tier 2:** countrywide infrastructure, with spectrum assignment on a successive county-by-county basis. The CA table says data centres will be licensed under this category and that holders may establish commercial data centres without an additional licence.
- **NFP Tier 3:** infrastructure within up to three counties, with county-by-county spectrum assignment and upgrade requirements for wider operation.
- **MNSP:** infrastructure and services within one specified county; the table identifies voice, data and Internet among its services, excludes data centres and describes an upgrade path for operations beyond one county.
- **CNSP:** construction, installation and operation of electronic communications systems and services for a geographically bounded community or group with an ascertainable common interest. The table restricts the coverage to an administrative sub-location, provides an upgrade path and excludes commercial data centres.
- **Private VSAT (foreign hub):** own-use VSAT operation through a hub located outside Kenya, subject to the category's stated terms.

These descriptions are summaries, not substitutes for the full licence terms. In particular, do not assume that a cooperative, non-profit, open-source or community-owned structure automatically qualifies for CNSP treatment.

### 3.2 Other regulatory interfaces

Separate checks may be required for:

- Radio-frequency spectrum assignments and radio-station authorizations.
- Type approval or acceptance of communications equipment.
- Numbering resources and the April 2026 Telecommunications Numbering Plan.
- Telecommunications engineering and systems-professional licensing.
- International landing rights and gateway authorization.
- Application-service or content-service activity.
- Interconnection, access, quality-of-service, consumer-protection and other applicable conditions.

A licence for one category does not automatically authorize every adjacent activity.

## 4. WARENA activity classification — preliminary decision matrix

| Proposed activity | Initial regulatory question | Current status |
|---|---|---|
| Write and distribute free software, system configurations or documentation | Is the activity only software development/distribution, or does it also provide a regulated communications service/system? | No telecom licence conclusion; classify actual operations separately |
| Operate an internal private compute lab or office LAN | Is the network solely internal, or is it operated as a communications service/system for others? What radio equipment or spectrum is used? | Fact-specific; no blanket exemption asserted |
| Provide managed server administration over a third-party licensed ISP | Is WARENA providing only IT/hosting/management, or an independently regulated communications service? Does the data-centre category apply? | Obtain written classification before commercial data-centre operation |
| Host customer workloads in a commercial data centre | CA market structure expressly places data centres under NFP Tier 2; determine whether and how this applies to the actual facility/operator and transitional rules | High-priority CA clarification |
| Build or lease towers, fibre, fixed wireless or other network facilities | Which NFP tier, geographic scope, spectrum and interconnection conditions apply? | Licence assessment required before deployment |
| Operate one-county network and sell voice/data/Internet | Does MNSP apply, or is a different service/facility licence required? | MNSP is a candidate category, not a determination |
| Operate a geographically bounded cooperative/community network | Does the project satisfy CNSP community, geographic, governance and service conditions? Is its scope within the current sub-location boundary? | CNSP is a candidate category; written CA confirmation required |
| Resell or bundle connectivity from another operator | Is WARENA acting as an agent/reseller, ASP, service provider or network operator under the applicable definitions and agreements? | Contract and regulatory review required |
| Operate radio links, wireless access points or VSAT | What frequency bands, equipment type approvals and radio authorizations are required? | Spectrum and equipment checks required |
| Provide international transit, gateway or landing facilities | Which international infrastructure authorization applies? | Separate authorization assessment required |

This matrix deliberately avoids a false binary between “software” and “telecommunications”. The same organization may conduct activities in several categories; licensing follows the actual activity, not the brand name or software licence.

## 5. Recommended WARENA operating boundaries

### Phase A — Software and systems engineering

Keep initial work centred on free software, integration, configuration, reproducible builds, private labs and systems engineering. Use connectivity supplied by an appropriately licensed provider. Do not market WARENA as a public ISP, network operator or commercial data-centre operator unless the relevant regulatory classification and permissions are established.

### Phase B — Controlled infrastructure pilot

Before installing or operating network facilities for third parties:

1. Draw the physical and logical network topology.
2. Identify each owner, operator, maintainer and service provider.
3. Identify the customer/community, geographic boundary and service list.
4. Identify radio technologies, bands, power levels, antenna locations and spectrum needs.
5. Identify upstream carriers, interconnection and wholesale arrangements.
6. Identify whether data-centre facilities are commercial and who operates them.
7. Map each activity to the current CA licence categories and terms.
8. Request written CA guidance and obtain qualified Kenyan legal review.
9. Obtain approvals, licences, type approvals and agreements before regulated operation.
10. Keep a licence register with owner, scope, territory, term, fees, conditions and renewal dates.

### Phase C — Cooperative/community infrastructure

Treat cooperative ownership as a governance and economic model, not a regulatory exemption. For a CNSP candidate, document the community definition, ascertainable common interest, geographic sub-location, membership and control, service scope, infrastructure ownership, funding, access policy, privacy, accountability and dispute resolution. Confirm whether the current CNSP licence terms accommodate the proposed model.

### Phase D — Expansion

Reassess the licence category before expanding beyond the approved geography, adding new services, introducing commercial data-centre operations, acquiring spectrum, reselling capacity or changing control/ownership. Do not assume an existing licence scales automatically.

## 6. CA application and verification process

The CA's published licensing procedure describes the following general process:

1. Submit the completed application and supporting material for the relevant category.
2. Pay the prescribed non-refundable application fee after acceptance.
3. Application consideration by the Communications Licensing Committee.
4. Where endorsed, Gazette publication for at least 30 days for representations.
5. Board consideration after the Gazette period.
6. Licence offer and fees if approved.
7. Licence issuance after offer conditions are met.

The exact steps, forms, timelines and fees vary by category and must be checked against the current application package and terms.

Do not copy fee values from an older ULF register. The CA's current May 2026 market-structure PDF provides category-specific fee and spectrum information; the CA's application forms and fee page should be checked again at the date of application.

## 7. Questions to put to the CA

Submit a written, fact-specific request to the CA Licensing Directorate before committing to a public network or commercial data-centre model:

1. Does the described private internal network constitute operation of a telecommunication system for section 24 purposes, or is a defined exemption available?
2. Which category applies if WARENA operates network facilities and provides services within Eldoret/Uasin Gishu only?
3. Does the proposed member-owned network qualify for CNSP, and what is the exact current geographic boundary and membership/common-interest test?
4. Can a CNSP provide the intended services to members and what restrictions apply to commercial services, wholesale access and data centres?
5. How does the CA distinguish managed hosting, commercial data-centre operation, ASP services and NFP facilities in the proposed arrangement?
6. What licences or authorizations apply to fixed wireless, fibre, point-to-point links, Wi-Fi backhaul, VSAT or other radio equipment?
7. What type-approval, spectrum, numbering, technical-personnel, interconnection and consumer-protection obligations apply?
8. Which transitional provisions or legacy licence conditions are relevant to the proposed operator?

Request written answers and retain them in the compliance register. An informal conversation is not a licence or binding exemption.

## 8. Open legal and factual questions

- Obtain a current consolidated Cap. 411A and amendments in force as of the proposed launch date.
- Verify whether the May 2026 General Licensing Regulations PDF was gazetted, assigned a Legal Notice number and commenced; the reviewed copy has a blank Legal Notice number.
- Obtain the final April/May 2026 ULF terms and conditions for NFP T1/T2/T3, MNSP and CNSP.
- Confirm the final current fee schedule and transition rules.
- Determine the actual proposed WARENA pilot's ownership, topology, service scope, geography and customer relationship.
- Obtain CA written classification and Kenyan legal advice before any public network or commercial data-centre operation.

## 9. Sources

1. [Communications Authority of Kenya — Market Structure](https://ca.go.ke/market-structure) — CA states the current ULF was established in April 2026 and lists five broad groups / 19 categories.
2. [CA — Telecommunications Market Structure (May 2026 PDF)](https://ca.go.ke/sites/default/files/2026-05/Telecommunications%20Market%20Structure.pdf) — infrastructure, MNSP, CNSP, international and service licence descriptions, terms and fee schedule.
3. [CA — Licensing Procedures](https://www.ca.go.ke/licensing-procedures) — application and decision process.
4. [CA — Licensee Register](https://ca.go.ke/licensee-register) — current telecommunications licensee registers and equipment information.
5. [Kenya Information and Communications Act, Cap. 411A (Revised Edition 2015 PDF)](https://kfcb.go.ke/sites/default/files/2021-03/Kenya_Information_and_Communications_Act.pdf) — section 24 and statutory framework; check subsequent amendments.
6. [Ministry-hosted Kenya Information and Communications (General Licensing) Regulations, 2026 PDF](https://ict.go.ke/sites/default/files/2026-05/06-02-2026%20General%20Licensing%20Regulations%202026.pdf) — reviewed as a draft/proposed text because its Legal Notice number field is blank; not treated here as enacted law.
7. [CA — Sector Regulations](https://www.ca.go.ke/sector-regulations) — current subsidiary legislation index.

## 10. Decision

WARENA shall remain **licence-aware by design**. Software freedom and community ownership do not displace statutory obligations. No network-service, public-connectivity, spectrum, gateway or commercial data-centre launch is approved by this research note.

**Next gate:** produce a precise pilot topology and service description, then obtain written CA classification and Kenyan legal review before regulated deployment.

**WARENA · CAPABILITY · GRIT — Freedom Is a System.**
