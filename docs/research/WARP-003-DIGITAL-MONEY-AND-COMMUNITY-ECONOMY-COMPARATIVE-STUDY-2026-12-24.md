# WARP-003 — Digital Money and Community Economy Comparative Study

**Date:** 24 December 2026  
**Status:** RESEARCH / ECONOMIC AND PROTOCOL COMPARISON — NOT ADOPTED

## 1. Executive distinction
These systems differ in monetary backing, issuer, custody, settlement, privacy, governance and legal perimeter.
- GNU Taler: fiat-denominated electronic cash issued by a regulated PSP/exchange with bank backing.
- Sarafu: community asset vouchers and commitment pooling, representing local goods/services commitments and community economic coordination.
- Cashu: Chaumian ecash commonly denominated in Bitcoin/satoshis and dependent on a mint.
- Fedimint: federated custody and ecash with threshold governance/guardian assumptions.
- M-PESA: provider-operated mobile money and merchant payment ecosystem.
- PesaLink/PAPSS: payment interoperability and settlement rails.
- Mojaloop: open-source switch software for interoperable payment systems.

A privacy property, ledger technology or token format does not itself establish legal status or economic usefulness.

## 2. Comparative matrix

| Dimension | GNU Taler | Sarafu / CAV | Cashu | Fedimint | M-PESA / PesaLink / PAPSS |
|---|---|---|---|---|---|
| Unit of account | Fiat currency | Community voucher/commitment | Usually sats | Usually sats | National/participating currencies |
| Issuer/operator | Regulated exchange/PSP | Community/issuer governance | Mint operator | Federation/guardians | Licensed providers/scheme operators |
| Backing | Equivalent bank funds for coins in circulation | Goods/services commitments and community rules; redemption promise must be examined | Mint liabilities and Bitcoin reserves | Federation-controlled Bitcoin reserves | Bank/mobile money accounts and scheme settlement |
| Custody | Wallet-held tokens; exchange manages issuance/redemption | Depends on implementation and user custody | Mint-dependent | Federated custody | Account/provider custody |
| Privacy | Payer privacy from merchant; compliance/accountability retained | Depends on design and public ledger/identifiers | Blind-signature properties; mint trust remains | Federation has custody/operational information | Identifiable regulated account transactions |
| Settlement | Online to prevent double spending; offline POS has constrained mode | Voucher transfer/commitment accounting; goods still require fulfilment | Lightning/on-chain paths depending on mint | Bitcoin/Lightning paths | Existing financial settlement arrangements |
| Reversal/disputes | Protocol and merchant/exchange processes | Community dispute/issuer rules | Mint and Bitcoin rails; generally no card-style chargeback | Federation policies and Bitcoin constraints | Scheme/provider rules and applicable law |
| Main risk | Exchange, bank, regulation, key and liquidity risk | Governance, fulfilment, redemption, liquidity and exclusion | Mint solvency/censorship/availability, BTC volatility | Guardian threshold/collusion/key loss and BTC volatility | Provider, scheme, account and operational risk |

Sources:
- Taler exchange operator manual: https://docs.taler.net/taler-exchange-manual.html
- Taler merchant manual: https://docs.taler.net/taler-merchant-manual.html
- Sarafu model: https://grassrootseconomics.org/sarafu-model
- Sarafu peer-reviewed study: https://www.ijccr.net/article/view/9556/
- Cashu: https://cashu.space/
- Fedimint: https://fedimint.org/
- Mojaloop: https://docs.mojaloop.io/getting-started/general-faqs.html

## 3. GNU Taler operational model
Taler's exchange operator manual states that operating an exchange means operating a payment service provider and will most likely require a bank licence and/or compliance with applicable financial regulation. The exchange maintains bank funds corresponding to digital cash in circulation; auditors verify exchange operation and accounts. Taler is not a cryptocurrency.

Taler's March 2026 v1.5 release notes describe merchant and user-experience improvements, Cyclos wallet support, merchant order reports and settlement transfer subjects. This is upstream software evidence, not proof of Kenyan integration or regulatory approval.

Core payment flow:
1. Customer obtains fiat funds through a supported banking/payment path.
2. Customer withdraws digital cash from an exchange.
3. Wallet pays merchant.
4. Merchant deposits/redeems coins.
5. Exchange settles merchant funds through banking infrastructure.
6. Reconciliation, audit, refunds and disputes follow defined roles.

Kenyan institutional partner questions: KES account support; bank API compatibility; exchange authorisation; liquidity and safeguarding; audit model; merchant onboarding; fee schedule; customer redress; tax/accounting; AML/CFT responsibilities; data protection; mobile wallet accessibility; uptime and disaster recovery.

## 4. Sarafu and commitment pooling
Grassroots Economics describes Community Asset Vouchers as representing commitments for goods and services and Commitment Pooling as a means for communities to manage and connect local economic systems. Its public page reports historical Celo network activity for 5 July 2023–20 July 2025: 26,367 users, 285,197 peer-to-peer exchanges, 188 active commitment pools and 745 active vouchers. These are operator-reported historical figures; they are not current live counts, audited beneficiaries or causal poverty impact.

The 2026 peer-reviewed paper provides a scholarly basis for analysing Sarafu's development and interface/ledger trade-offs. The core economic questions:
- What productive capacity is represented?
- Who makes the commitment?
- Can promised goods/services be fulfilled?
- What are the rules for issuance, transfer, expiry and redemption?
- How are disputes and defaults resolved?
- What prevents over-issuance relative to credible community capacity?
- Can users participate without smartphones, constant data or crypto knowledge?
- Who can change rules and who audits the issuer?

A community voucher is not automatically KES, a deposit, a claim against a bank or legal tender.

## 5. Kenya/EAC integration pathways
Prioritise existing rails before designing a new monetary instrument:
- M-PESA: provider API/integration through authorised terms and commercial relationship.
- PesaLink: bank/SACCO/mobile-money reach through participating institutions.
- PAPSS: regional local-currency cross-border settlement via participants.
- EAC Cross-Border Payment System Masterplan: regional governance, infrastructure, inclusion and capacity workstreams.
- Mojaloop: study open-loop switch architecture and directory/settlement/fraud layers.

PesaLink announced a PAPSS partnership on 27 February 2026, describing PesaLink as a technical connectivity provider and reporting 80+ Kenyan institutions and 160+ PAPSS banks/fintechs. Treat counts and availability as issuer statements; verify each corridor/participant.

EAC's 24 August 2026 notice describes three technical working groups and proposed monitoring, cooperative oversight and mutual-recognition frameworks for PSPs. These are implementation workstreams and proposals, not proof regional passporting is already operational.

## 6. Economic feasibility and unit economics

### Taler exchange model
Revenue candidates: exchange fees, merchant service fees, integration/support contracts. Costs: bank fees, liquidity, compliance, audits, security, infrastructure, customer support, fraud/loss, legal and capital. Model break-even only with verified volumes, average transaction size, fee cap, fixed operating cost and bank settlement cost.

### Community network model
Revenue/funding: member contributions, institutional anchor contracts, service fees, grants, public access programmes, managed services. Costs: backhaul, power, site access, equipment, spares, technicians, support, bookkeeping, security and replacement reserve. Grant funding is not recurring revenue unless renewed.

### Community voucher programme
Costs: facilitation, onboarding, programme management, accounting, support, dispute resolution, training, software, audit and governance. Benefits must be measured through fulfilment, additional trade, resilience and inclusion—not token issuance or transaction count alone.

### Payment interoperability
Units: integration, participant connection, per-transaction fees, scheme fees, settlement liquidity, compliance, dispute and operations. WARENA should not assume access to scheme revenues or production APIs.

## 7. Synthetic simulation specification
Model only non-redeemable synthetic records:
- participants with random test IDs;
- providers/offers with test descriptions;
- commitments with explicit units and expiry;
- fulfilment and dispute events;
- double-entry accounting projection;
- immutable event identifiers and provenance;
- reconciliation after offline partition;
- explicit issuer/administrator roles;
- test-only status in every record.

Do not use real names, phone numbers, M-PESA credentials, customer balances or KES-denominated redeemable value. The simulation tests accounting semantics and governance, not legal classification of a live product.

## 8. Preliminary dispositions
- Taler: continue protocol and exchange-operator feasibility research; no WARENA-operated exchange.
- Sarafu: primary Kenyan community-economy case study; learn from commitments, governance and feature-phone access.
- Cashu/Fedimint: comparative research only; do not mistake Bitcoin denomination for stable local currency.
- M-PESA/PesaLink/PAPSS: integration and interoperability research through authorised participants.
- Mojaloop: institutional switch architecture reference, not a wallet or digital cash scheme.

## 9. Decision gates
No live value issuance, custody, redemption, money transmission, public wallet or merchant payment processing until independent Kenyan legal classification, regulated institutional partner, CBK authorisation where required, safeguarding, audit, security, consumer protection and explicit written deployment approval exist.

**Disposition:** research only; no money, tokens, wallets, accounts or live integrations created.
