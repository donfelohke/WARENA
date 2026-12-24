# WARP-007/008 — Kenya Regulatory, Market and Economic Feasibility

**Date:** 24 December 2026  
**Status:** DESK RESEARCH / ISSUE MAP — NOT LEGAL ADVICE, NOT A MARKET FORECAST

## 1. Executive position
WARENA should not become a payment institution or telecommunications operator by implication. It can research, design, test synthetic-data systems and provide technical work within a properly scoped role. Activities crossing into regulated payments, e-money, telecom service provision, spectrum use or personal-data processing require separate classification and authorisation assessment.

The 2026 environment is changing: CA has a revised ULF; CBK and National Treasury published a draft National Payment System Policy and Bill 2026; EAC moved its cross-border payment masterplan into technical workstreams; Kenya announced DPGA and 50-in-5 membership.

## 2. Telecommunications: Communications Authority
The CA's current market structure was established in April 2026 under a technology- and service-neutral Unified Licensing Framework. It includes Community Network and Services Provider and Micro Network and Service Provider categories. The Community Network category is described for a geographically bounded community or group with a specific, ascertainable common interest.

Source: https://www.ca.go.ke/market-structure

The revised February 2026 schedule lists the Community Network and Services Provider licence term as 10 years, application fee KES 1,000 and initial licence fee KES 5,000. Check current conditions and transitional rules. Do not infer all recurring, spectrum, equipment or compliance obligations are waived. The CA separately states radio equipment must be operated under applicable authorisation and communications equipment may require type approval.

Questions for CA:
1. Does the activity provide an electronic communications service to third parties or only private internal connectivity?
2. Is a Community Network and Services Provider licence the correct category?
3. What geographic boundary and community-interest evidence are required?
4. Which spectrum is licence-exempt, lightly licensed or separately authorised?
5. What equipment type approval and technical-personnel requirements apply?
6. Can a licensed ISP provide upstream/backhaul while the community operator remains responsible for local service obligations?
7. What QoS, reporting, consumer protection, security and lawful access obligations apply?
8. What is the exact current fee schedule and renewal status?

Do not publish “community networks are unlicensed.” This is a licensing pathway, not a blanket exemption.

## 3. Payments: CBK and National Treasury
CBK's National Payments System page identifies the current legal framework. On 21 September 2026, CBK published a draft National Payment System Policy and National Payment System Bill 2026. The CBK notice says the Bill proposes to repeal the National Payment System Act, Cap. 491A, and aims to update the framework for innovation, competition, financial inclusion, risk management, consumer protection and data protection.

Sources:
- Current NPS framework: https://www.centralbank.go.ke/national-payments-system/
- Draft policy and Bill: https://centralbank.go.ke/draft-national-payment-system-policy-and-national-payment-system-bill-2026/

The draft is not an enacted replacement merely because it is published. For each WARENA activity, determine whether it involves:
- sending, receiving, processing or storing payments;
- issuing or redeeming electronic money;
- operating a payment system, gateway, switch or wallet;
- safeguarding, holding or controlling customer funds;
- acting as agent or technical service provider for an authorised PSP;
- creating a voucher or claim that may be treated as stored value or payment instrument.

Classification depends on facts, contracts, control of funds, redemption rights and customer-facing representations. Seek Kenyan counsel and CBK clarification before live value or payment activity.

## 4. Data protection and consumer safeguards
Potential data domains include account identifiers, transaction metadata, device identifiers, network logs, membership records, location, support requests and identity attributes. Apply data minimisation, purpose limitation, access control, retention limits, security, incident response and documented controller/processor roles.

Regulator: https://www.odpc.go.ke/

Assess Data Protection Act 2019, applicable regulations, ODPC registration requirements, lawful bases, cross-border processing and whether a DPIA is required. A privacy-preserving protocol does not automatically exempt an operator from data protection or AML obligations.

## 5. Regional payments and DPI
EAC's 24 August 2026 notice describes three technical working groups for the Cross-Border Payment System Masterplan. Work includes monitoring/reporting, a proposed cooperative oversight framework and a proposed mutual-recognition framework for PSPs. These are workstreams and proposed frameworks, not evidence that passporting or all cross-border services are already live.

Source: https://www.eac.int/press-releases/145-financial-sector/3582-eac-inaugurates-three-technical-working-groups-to-drive-implementation-of-regional-cross-border-payment-system-masterplan

PesaLink announced a PAPSS partnership on 27 February 2026. Its announcement describes cross-border payments into banks and mobile money operators on the PesaLink network in local currencies, and identifies PesaLink as a technical connectivity provider. Verify exact corridor, participant, settlement model, pricing and customer availability before designing an integration.

Source: https://pesalink.co.ke/resource-center/media-center/pesalink-and-papss-unlock-termination-of-cross-border-payments-in-local-currencies-in-kenya

Kenya's 17 November 2026 announcement of DPGA and 50-in-5 membership, plus National OSPO/DPI Roadmap context, creates a relevant open digital public infrastructure policy environment. It does not automatically endorse any specific WARENA product or architecture.

Source: https://ict.go.ke/kenyas-accession-digital-public-goods-alliance-and-50-5-campaign

## 6. TAM / SAM / SOM methodology
Do not create one continent-wide “sovereign technology TAM.” Calculate independent markets with non-overlapping buyers and units.

| Segment | TAM unit | SAM filter | SOM basis |
|---|---|---|---|
| Community networks | Eligible sites/communities | CA licensing, backhaul, power, delivery geography | Sites deliverable with actual capital and staff |
| Managed local-first infrastructure | Organisations/nodes/contracts | Supported workloads and support radius | Qualified pipeline and operational capacity |
| Network engineering | Projects/service contracts | Legal scope, skills and procurement eligibility | Realistic delivery hours and partner pipeline |
| Payment integration engineering | Authorised institutions/integrations | Partner access and regulatory role | Signed partner scope and implementation capacity |
| Community exchange tooling | Programmes/sites/institutions | Legal issuer model, governance and funding | Validated programme demand and operating budget |

For each segment collect official site count; organisation count; willingness-to-pay interviews; existing spend; price alternatives; recurring service cost; gross margin; churn/retention; capital requirement; support burden; regulatory costs; procurement cycle.

Use conservative/base/upside scenarios with explicit assumptions. Do not multiply mobile-money account counts by arbitrary fees or count transaction value as software revenue.

## 7. Community network unit economics
Monthly operating cost per site = backhaul + energy + site access + equipment reserve + maintenance + labour + support + compliance + governance.

Monthly operating contribution = recurring contracted/member revenue + verified programme funding - monthly operating cost.

Track capex separately. Calculate replacement reserve and working capital. Sensitise backhaul price, power downtime, equipment failure, active users, affordability and support distance. Distinguish a grant-funded demonstration from a self-sustaining service.

## 8. Taler exchange feasibility economics
A Taler exchange is not a simple WARENA-hosted app. Its operator is a PSP and typically needs a bank relationship and applicable financial authorisation. Costs include bank integration, safeguarding/liquidity, compliance, audit, cryptographic key security, monitoring, incident response, customer support, merchant acquisition and settlement.

No KES exchange economics or break-even figure can responsibly be asserted without authorised operator identity; banking partner and account terms; fee schedule and settlement costs; projected active merchants/customers; average transaction value/frequency; compliance and audit cost; capital/liquidity requirement; refunds, disputes, fraud and loss assumptions.

## 9. Institutional map

| Institution / actor | Role to investigate |
|---|---|
| CBK | Payment-system oversight, PSP authorisation, policy and interpretation |
| National Treasury | Payment policy and Bill development |
| Communications Authority | Telecom licensing, spectrum, numbering and equipment type approval |
| ODPC | Data protection regulator |
| EAC Secretariat / central banks | Regional cross-border payment masterplan |
| PesaLink / IPSL | Domestic payment network and PAPSS connectivity |
| PAPSS / Afreximbank | Pan-African payment and settlement infrastructure |
| Licensed banks / PSPs / SACCOs | Potential regulated integration and settlement partners |
| Community network operators / associations | Local connectivity, governance and operations |
| Grassroots Economics | Community economic coordination research |
| iNethi | Community networking/local service case study |
| Kenya OSPO / DPGA / 50-in-5 stakeholders | Digital public goods and DPI policy context |

This is a research map, not evidence of engagement or endorsement.

## 10. Go/no-go gates
**Connectivity:** CA classification, licence, spectrum/equipment checks, site permissions, upstream agreement, security and support plan.

**Payments:** Kenyan legal opinion, CBK authorisation/classification, regulated partner, banking/safeguarding, AML/CFT, audit, consumer terms, data protection and explicit deployment authority.

**Community exchange:** issuer and backing/commitment model, governance, fulfilment, dispute, redemption, insolvency and regulatory classification.

**Commercial viability:** validated customer need, willingness to pay, recurring cost, service capacity, procurement pathway and working capital.

## 11. Open questions / evidence gaps
- Current legal status and legislative progress of the 2026 NPS Bill.
- Exact final ULF Community Network licence terms, fees and transitional provisions.
- National community network inventory and independent status verification.
- PesaLink–PAPSS live corridors and institution-level coverage.
- EAC Masterplan milestones and mutual-recognition legal status.
- Taler banking integration options and exchange authorisation route in Kenya.
- Sarafu issuer, redemption, dispute and current programme governance details.
- iNethi/Kilifi current uptime, ownership, funding and support model.
- Turkana site-level demand, backhaul, power and local operator capacity.
- Bottom-up market data and willingness-to-pay evidence.

**Disposition:** issue map and methodology only. No legal opinion, licence application, partnership, customer validation, market forecast or financial service has been completed.
