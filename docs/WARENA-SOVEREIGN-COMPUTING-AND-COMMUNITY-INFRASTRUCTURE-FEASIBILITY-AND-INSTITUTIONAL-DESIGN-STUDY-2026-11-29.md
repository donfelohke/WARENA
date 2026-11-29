# WARENA — Sovereign Computing & Community Infrastructure

## Deep research, technical feasibility and institutional design study

**Research baseline: 29 November 2026**

Six workstreams · Architecture proposal

### Executive determination

The proposed WARENA model is technically feasible, economically plausible under a phased service-based model, and institutionally achievable if technical authority is separated from ownership and public governance.

The most important finding is that these are not six independent projects. They form one interdependent system:

* System administration provides operational competence.
* Enterprise Linux provides lessons in sustainable maintenance.
* Software freedom protects users' rights and the ability to replace suppliers.
* Sovereign infrastructure provides operational independence.
* Constitutional design provides limits on institutional power.
* WARENA integrates these into a practical operating model.

I recommend a federated, libre-first infrastructure cooperative ecosystem, with an independently operated technical services organisation and a separately governed community infrastructure institution.

This is not a recommendation to build a new Linux distribution, replace mature infrastructure projects, or establish a centralised technology authority.

It is a recommendation to assemble, operate and govern existing technology as a durable commons.

### Initial feasibility assessment

### Preliminary feasibility matrix

| Domain | Feasibility |
|--------|-------------|
| GNU/Linux infrastructure | High — Mature technologies and extensive operational experience. |
| Reproducible system administration | High — Existing tools; requires engineering discipline. |
| Enterprise support business | High — Established subscription and professional-services models. |
| Community-owned infrastructure | Medium–High — Feasible with membership, demand and reliable financing. |
| Federated digital services | High — Open protocols and independent operators already exist. |
| GNU Hurd production deployment | Low today — Research and development track, not a critical-service foundation. |
| Constitutional governance | Medium–High — Requires legally appropriate institutions and enforcement. |

Qualitative preliminary assessment, not a completed engineering audit or audited financial forecast.

**Important evidence distinction:** The historical and technical findings below are grounded in primary project documentation and institutional sources where available. Financial projections and the WARENA design are proposed models, not reported operating results.

### PART I — Evidence base and historical findings

### 1. Red Hat: the commercialisation of enterprise Linux

#### 1.1 The historical transition

The Red Hat model is best understood as three successive development arrangements:

**Three generations of the Red Hat ecosystem**

| Generation | Description |
|------------|-------------|
| Generation 1 — Fedora and RHEL separation | Community innovation is separated from the long-lived enterprise product. Fedora becomes a development and integration environment. |
| Generation 2 — CentOS Linux | An independently built downstream enterprise-compatible distribution becomes an important alternative to purchasing RHEL subscriptions. |
| Generation 3 — CentOS Stream | Development moves to a continuously delivered platform immediately upstream of RHEL releases. |

The 2020 discontinuation announcement and the June 2024 end of CentOS Linux 7 are particularly important historical events. CentOS Stream is not simply the old CentOS Linux with a different name. It occupies a different position in the development lifecycle.

In June 2023, Red Hat announced that CentOS Stream would become its sole public repository for RHEL-related source-code releases, while customer and partner access would continue through its portals.

#### 1.2 The commercial lesson

There are three different assets in an enterprise Linux business:

* The software and its licences.
* The engineering and maintenance capacity.
* The customer relationship and service commitments.

These assets should not be conflated.

A customer may have the legal right to use and modify software while still choosing to pay for professional support, predictable updates, testing, certification and contractual accountability.

This is the commercial opportunity for WARENA.

However, WARENA should avoid a single-vendor development dependency. Its business must remain capable of supporting multiple distributions.

#### 1.3 Enterprise Linux comparison

| Platform | Development and governance | Strongest use case |
|----------|----------------------------|--------------------|
| RHEL | Red Hat enterprise product | Certified enterprise deployments |
| Fedora | Community project | Innovation and integration |
| CentOS Stream | Community collaboration with Red Hat | RHEL development participation |
| Debian | Independent community governance | Stable general-purpose infrastructure |
| Ubuntu LTS | Canonical-led ecosystem | Servers, cloud and general deployments |
| SUSE Linux Enterprise | SUSE enterprise ecosystem | Enterprise and specialised workloads |
| AlmaLinux | Independent community-oriented distribution | RHEL-compatible environments |
| Rocky Linux | Independent community-oriented distribution | Enterprise-compatible infrastructure |
| GNU Guix System | GNU community and declarative configuration model | Reproducibility and controlled deployment |

The correct selection criterion is workload suitability, maintenance capacity, lifecycle, hardware compatibility and exit cost—not brand loyalty.

**Recommended WARENA policy:** maintain distribution independence at the architecture and service layer. Avoid making every service dependent on one distribution's proprietary management interface.

Useful primary references:

* Red Hat: CentOS Stream
* Fedora foundations
* Debian project
* AlmaLinux
* Rocky Linux

### 2. Software freedom and community governance

#### 2.1 Debian as an institutional case study

Debian provides one of the strongest examples of a software project formalising its governance.

Its Constitution establishes decision-making bodies, delegated authority, project leadership and procedures for resolving disputes. Its Social Contract establishes commitments to free software, transparency, users and upstream collaboration.

This is more valuable to WARENA than simply copying Debian's package management.

It demonstrates that a technically sophisticated community can explicitly document:

* Who can make decisions.
* Who can delegate responsibility.
* Who can challenge decisions.
* How disagreements are resolved.
* Which foundational commitments cannot be casually overridden.

#### 2.2 Proposed WARENA constitutional hierarchy

1. FOUNDATIONAL CHARTER — Purpose, freedoms, rights, ownership and non-negotiable commitments
2. MEMBERSHIP CONSTITUTION — Membership, representation, voting, amendment and accountability
3. GOVERNANCE RULES — Authority and mandate
4. TECHNICAL STANDARDS — Architecture and interoperability
5. OPERATING POLICIES — Security and service operations
6. AUDIT POLICIES — Evidence and review

I recommend making the foundational charter more difficult to amend than ordinary operating procedures.

A routine sysadmin change should never be able to alter the institution's fundamental rights or ownership rules.

#### 2.3 Licensing strategy

Use licensing according to the nature of each contribution.

| Asset | Recommended approach |
|-------|----------------------|
| System software modifications | Respect upstream licences; GPL where appropriate |
| Independent libraries | Licence selected for interoperability and intended freedoms |
| Documentation | CC BY-SA or another appropriate free documentation licence |
| Infrastructure configuration | Public repository where security permits |
| Sensitive operational secrets | Restricted access, not public repository |
| Community standards | Open specifications and documented governance |
| Trademarks and identity | Separate trademark and brand governance |

GPL compliance is not the same as institutional accountability. Both are required.

The WARENA licensing policy should include a software bill of materials, licence inventory, upstream attribution, source-code obligations and documented exceptions.

### 3. System administration: the engineering foundation

A sovereign infrastructure project must first be a competent infrastructure operator.

The Linux kernel's administration documentation provides the foundation for kernel interfaces, memory management, cgroups, namespaces, block devices, filesystems, boot configuration and debugging.

#### 3.1 The proposed operations stack

| Domain | Existing technologies to evaluate |
|--------|-----------------------------------|
| Operating system | Debian, Guix System, Ubuntu LTS, RHEL-compatible |
| Init and service supervision | Shepherd, systemd |
| Networking | Linux networking, nftables, WireGuard, FRRouting |
| DNS | Unbound, Knot DNS, BIND |
| Identity | OpenLDAP, FreeIPA, Keycloak |
| Configuration management | Ansible, Guix declarations |
| Virtualisation | KVM, QEMU, libvirt |
| Containers | Podman, OCI |
| Orchestration | Kubernetes when justified |
| Storage | ZFS, Btrfs, LVM, Ceph |
| Backups | BorgBackup, Restic |
| Monitoring | Prometheus, Grafana |
| Logs | journald, Loki, OpenSearch |
| Metrics and diagnostics | node_exporter, smartmontools, sysstat |
| Security | SELinux, AppArmor, auditd, nftables |
| Secrets | age, sops, established secrets-management systems |

These are candidates, not a requirement to install everything.

The policy is **Do Not Recreate Wheels**: adopt established components, test them against requirements and build only where an evidenced gap exists.

#### 3.2 Declarative infrastructure and Guix

GNU Guix deserves particular attention.

Its system configuration model permits administrators to describe the system in a declarative configuration, instantiate that configuration and roll back to earlier generations.

This changes the administration model:

**Traditional approach:**
* Install packages.
* Change configuration files.
* Manually reproduce settings.
* Document what was done.

**Declarative approach:**
* Describe desired state.
* Version-control the configuration.
* Instantiate it.
* Test the resulting system.
* Roll back when necessary.

This is a particularly strong foundation for reproducible administration, HPC environments, edge infrastructure and long-lived systems.

However, declarative configuration does not eliminate operational risk. Secrets, hardware variation, external services, stateful databases and network dependencies still require careful management.

#### 3.3 Security architecture

The security model should follow NIST's Cybersecurity Framework 2.0 and Zero Trust Architecture.

NIST's central Zero Trust principle is that network location or ownership should not automatically confer trust. Access must be evaluated against the user, device, resource and requested action.

I recommend these minimum controls:

* Individual administrator identities.
* Multifactor authentication for privileged access.
* Separate administrative and ordinary accounts.
* Least privilege.
* Documented privileged-access approval.
* Immutable or independently protected audit records.
* Offline and geographically separate backups.
* Tested restoration.
* Security patch management.
* Vulnerability disclosure and incident response procedures.

#### 3.4 Observability and operational accountability

Monitoring is not merely about uptime.

A sovereign operator must be able to establish:

* What happened?
* When did it happen?
* Which system was affected?
* Which administrator acted?
* What changed?
* Was the change authorised?
* Was recovery successful?
* What evidence supports the conclusion?

This is where system observability and institutional auditability become one discipline.

The infrastructure should produce machine-readable operational evidence while protecting personal information and limiting unnecessary surveillance.

### 4. Sovereign infrastructure: Kenyan operating environment

This is where the research becomes more than an abstract Linux architecture.

Kenya already has a regulatory framework that recognises community telecommunications infrastructure.

#### 4.1 Community networks and licensing

**Verified regulatory development**

The Communications Authority of Kenya's revised telecommunications market structure identifies a Community Network and Services Provider Licence.

Its stated scope includes constructing, installing and operating electronic communications systems and providing services to a geographically bounded community or a group sharing an identifiable common interest.

The CA's 2026 published licence document specifies:

| Item | Published amount |
|------|------------------|
| Initial licence fee | KES 5,000 |
| Annual operating fee | KES 5,000 |
| Spectrum and numbering fees | Additional where applicable |

An older government eProcedures page lists an application fee of KES 1,000 and an estimated total of KES 6,000. Because this page and the 2026 licence document are different regulatory artefacts, the application requirements and fee schedule should be reconfirmed directly with CA before budgeting.

This is an important opportunity: a community network is not necessarily restricted to a conventional commercial telecommunications company.

However, licensing does not eliminate the need for technical competence, financial sustainability, land access, power, spectrum compliance and consumer protection.

Official references:

* Communications Authority of Kenya
* Telecommunications market structure
* Universal Service Fund

#### 4.2 Universal Service Fund

Kenya's Universal Service Fund is intended to support widespread ICT access, capacity building and innovation, including projects in rural, remote and underserved urban areas.

Its funding sources include industry levies, government appropriations, grants and donations.

This creates a possible future funding channel for a properly constituted community connectivity project.

It is not guaranteed funding. A WARENA proposal would need to satisfy the relevant application, eligibility, procurement and reporting requirements.

#### 4.3 Data protection

The Constitution's Article 31 and the Data Protection Act, 2019 establish an important legal foundation for privacy.

The Office of the Data Protection Commissioner provides guidance on data-controller and data-processor registration, including the relevant registration regulations.

WARENA must distinguish:

* Infrastructure ownership.
* Data ownership and custodianship.
* Data-controller responsibilities.
* Data-processor responsibilities.
* Technical access privileges.
* Legal authority to process personal information.

A sysadmin with root access does not automatically acquire legitimate authority to inspect or disclose users' private data.

#### 4.4 Cooperative institutional feasibility

The International Cooperative Alliance defines a cooperative as a voluntarily constituted, jointly owned and democratically controlled enterprise.

Its seven principles include democratic member control, member economic participation, autonomy, education, cooperation among cooperatives and concern for community.

Kenya's Ministry of Cooperatives provides a formal registration and oversight framework under the Co-operative Societies Act.

**Recommendation:** investigate a registered Kenyan cooperative as the potential ownership and membership vehicle, subject to legal review of the proposed activities and structure.

A cooperative is not automatically a suitable vehicle for every activity. Telecommunications, commercial software services, charitable activities and public-interest asset ownership may require different legal arrangements.

### PART II — Technical feasibility and architecture

### 5. WARENA technical reference architecture

The architecture should be modular, distribution-independent and replaceable.

#### 5.1 Physical architecture

The proposed deployment has four physical domains.

| Domain | Function | Deployment |
|--------|----------|------------|
| Core | Essential infrastructure services | Primary server location |
| Edge | Local access and caching | Community facilities |
| Compute | Research, development and HPC | Dedicated compute nodes |
| Recovery | Independent disaster recovery | Separate physical location |

The core should not become a single point of failure.

For a small initial deployment, redundancy should be introduced according to actual service criticality rather than purchasing an unnecessarily large cluster.

#### 5.2 Logical architecture

**WARENA sovereign infrastructure blueprint**

MEMBERS, BUSINESSES & COMMUNITY INSTITUTIONS
Independent users and service consumers

SERVICE ACCESS
DNS · TLS · Identity · APIs · Federation · Network gateways

COMPUTE
GNU/Linux · KVM · containers · HPC

STORAGE
Filesystems · object storage · backup

COMMUNICATIONS
Mail · messaging · federation

NETWORKING
Routing · VPN · community access

COMMON OPERATING FOUNDATION
Identity management · security · configuration management · observability · incident response

ASSURANCE AND GOVERNANCE
Independent audit · access control · change approval · financial oversight · rights protection

#### 5.3 Distribution strategy

I recommend a three-track strategy.

**Track A — Debian**
Primary general-purpose infrastructure baseline.

Reasons:
* Independent community governance.
* Extensive package availability.
* Long-established server ecosystem.
* Broad hardware support.

**Track B — GNU Guix**
Reproducible infrastructure and systems research.

Reasons:
* Declarative system configuration.
* Transactional upgrades and rollback.
* Functional package management.
* Reproducible deployment research.

**Track C — Enterprise Linux compatibility**
RHEL, Rocky Linux, AlmaLinux and SUSE evaluations.

Reasons:
* Enterprise interoperability.
* Customer requirements.
* Certification and support comparisons.
* Lifecycle and migration research.

Ubuntu LTS should remain an evaluated alternative, particularly for workloads and hardware where its ecosystem provides a measurable advantage.

This is not a requirement to maintain five production distributions simultaneously. Initially, maintain one production baseline and test alternatives in isolated environments.

#### 5.4 Systems administration architecture

The sysadmin function should be organised into six operational disciplines.

| Discipline | Responsibility | Required evidence |
|------------|----------------|-------------------|
| Provisioning | Install and configure systems | Versioned configurations |
| Operations | Run services and resolve incidents | Service records |
| Security | Protect assets and users | Access and security audits |
| Reliability | Backups, recovery, continuity | Restoration tests |
| Observability | Monitor systems and services | Logs, metrics, alerts |
| Change management | Authorise and validate modifications | Change register |

The administrator should not be the sole author, approver and auditor of a high-impact production change.

#### 5.5 Storage and disaster recovery

A practical initial arrangement:

* Primary storage: redundant disks and tested filesystems.
* Secondary storage: independently managed backup server.
* Offsite storage: encrypted copies under a separate administrative boundary.
* Configuration storage: version-controlled infrastructure definitions.
* Recovery: documented restoration procedures and periodic exercises.

A 3-2-1 backup strategy is a useful starting point: three copies, two different storage media, one offsite.

For high-value data, add immutable or offline backup protection.

**Critical distinction:** replication is not backup. A replicated deletion or corrupted database can propagate to every replica.

#### 5.6 Network design

The first deployment should use a simple routed architecture with clearly defined security zones.

| Zone | Access policy |
|------|---------------|
| Public edge | Only explicitly published services |
| Management | Privileged administration only |
| Internal services | Service-to-service access |
| Storage | Restricted data access |
| Research/compute | Workload isolation |
| Guest/community | Restricted internet and approved services |
| Backup | Separate credentials and network boundaries |

WireGuard can support secure remote administration, while nftables can enforce network policy. Routing protocols and community wireless infrastructure should be added only when the network's scale requires them.

#### 5.7 Automation and observability

Recommended initial combination:

* Guix configuration where appropriate.
* Ansible for cross-distribution automation.
* Git for version control.
* Prometheus for metrics.
* Grafana for dashboards.
* Centralised logs with controlled retention.
* Automated backup verification.
* Alerting based on service-level objectives.

Kubernetes should not be introduced simply because it is popular.

For a small infrastructure, systemd services, Podman and conventional virtualisation may provide lower operational complexity.

#### 5.8 Research track: GNU Hurd

GNU Hurd should remain an architectural research project.

Its translator model raises valuable questions about independently replaceable services, user-space servers and capability-oriented system design.

Proposed research experiments:

* Build a reproducible GNU Hurd development environment.
* Catalogue translator capabilities and limitations.
* Compare filesystem and service architecture with Linux.
* Test service isolation and failure recovery.
* Explore compatibility and interoperability.
* Document reusable architectural lessons for Linux-based infrastructure.

Do not make essential community services dependent on Hurd until reliability, hardware support, operational tooling and recovery capabilities meet production requirements.

### PART III — Institutional feasibility

### 6. Constitutional governance architecture

The constitutional analogy should become a formal institutional design, not merely branding.

#### 6.1 Separation of powers

I recommend five independent functions.

1. **Constituent authority** — General Assembly: Membership, constitutional amendments, strategic mandate, elected representatives and reserved decisions.
2. **Legislative / policy authority** — Governance Council: Budgets, policies, strategic objectives, membership rules and delegated mandates.
3. **Executive authority** — Operations Directorate: System administrators, engineering, support, service delivery and implementation.
4. **Independent oversight** — Audit and Rights Office: Financial oversight, security assurance, complaints, privacy and investigation.
5. **Dispute resolution** — Independent Review Panel: Appeals, procedural disputes, conflicts of interest and disciplinary review.

These are proposed functions, not necessarily five separate legal entities. Their separation must be real in decision-making, access control, appointments and accountability.

#### 6.2 Rights charter

The foundational charter should guarantee:

| Right | Institutional and technical protection |
|-------|---------------------------------------|
| Privacy | Data minimisation and controlled access |
| Software freedom | Freedom-respecting licensing |
| Due process | Documented disciplinary and appeal procedures |
| Transparency | Public policies and accountable decisions |
| Data portability | Exportable data and open formats |
| Security | Responsible protection of systems |
| Participation | Democratic membership rights |
| Exit | Ability to leave without unreasonable data lock-in |
| Non-discrimination | Fair access and membership rules |
| Remedy | Complaints, appeals and compensation where justified |

#### 6.3 Technical authority and constitutional authority

Consider an emergency.

A server is compromised. The security team must isolate it immediately.

The administrator must have the authority to act without waiting for a general assembly.

But emergency powers must be limited:

* The action must address a defined threat.
* The scope must be proportionate.
* The action must be recorded.
* A review must follow.
* Emergency privileges must expire.
* Affected parties must receive appropriate notification.

This is the technical equivalent of emergency powers with constitutional limits.

#### 6.4 Proposed decision-rights matrix

| Decision | Operations | Governance | Oversight |
|----------|------------|------------|-----------|
| Routine patching | Decides and executes | Sets policy | Samples |
| Emergency isolation | Executes | Receives notice | Reviews |
| New major service | Proposes | Approves budget/mandate | Reviews risk |
| Access to sensitive records | Executes approved process | Sets policy | Audits |
| Constitutional amendment | No authority | Recommends | Reviews procedure |
| Annual budget | Provides estimates | Approves | Audits |
| Administrator appointment | Technical assessment | Appoints/delegates | Conflict review |
| Vendor termination | Recommends | Decides | Reviews impact |

The rights of individuals and the security of infrastructure must remain protected even when administrators or governance bodies disagree.

### 7. The Kenyan constitutional connection

Kenya's constitutional framework is particularly useful for thinking about local autonomy and institutional accountability.

Article 174 explicitly identifies democratic and accountable power, self-governance, public participation and recognition of communities' ability to manage their own affairs as objectives of devolution.

This provides a conceptual foundation for a federated model:

* Local community institutions operate local infrastructure.
* A shared technical federation establishes common standards.
* Local members retain meaningful decision-making authority.
* Shared services are accountable to participating institutions.
* National-level coordination does not automatically eliminate local autonomy.

This is an analogy and design inspiration, not an assertion that a private cooperative acquires governmental powers under Article 174.

### 8. Economic feasibility: the enterprise and cooperative model

A technically successful project can still fail because it cannot finance maintenance.

This is arguably the most important operational risk.

#### 8.1 Revenue model

I recommend six complementary revenue streams.

| Revenue stream | Product |
|----------------|---------|
| Managed infrastructure | Server administration and hosting |
| Enterprise support | Linux support and maintenance |
| Infrastructure engineering | Network and systems architecture |
| Training | Linux, networking and sysadmin education |
| Community connectivity | Licensed connectivity services where appropriate |
| Research and development | Reproducibility, HPC and specialised systems engineering |

The cooperative's financial foundation should be recurring service revenue rather than speculative investment or grants alone.

#### 8.2 The Red Hat lesson applied to WARENA

Red Hat monetises expertise, integration, maintenance and assurance.

WARENA can apply that model while keeping the underlying architecture distribution-independent.

For example:

* Customer pays for a managed GNU/Linux server.
* Customer receives documented infrastructure configuration.
* Customer retains control of their data.
* Configuration uses open standards.
* Customer can migrate to another competent operator.
* WARENA earns recurring fees for maintenance and support.

This is a commercially defensible model without requiring proprietary lock-in.

#### 8.3 Illustrative financial scenarios

The following are planning assumptions in Kenyan shillings, not supplier quotations, market-price observations or guaranteed revenues.

Illustrative monthly operating models, excluding initial capital expenditure, financing, taxes and extraordinary equipment replacement.

| Monthly item | Lean pilot | Growing operator | Regional federation |
|--------------|------------|------------------|---------------------|
| Personnel and contractors | 120,000 | 350,000 | 850,000 |
| Connectivity and hosting | 20,000 | 55,000 | 150,000 |
| Power and facilities | 15,000 | 35,000 | 90,000 |
| Equipment reserve | 15,000 | 40,000 | 100,000 |
| Administration and compliance | 10,000 | 25,000 | 60,000 |
| Contingency | 20,000 | 45,000 | 100,000 |
| **Total monthly cost** | **200,000** | **550,000** | **1,350,000** |

#### 8.4 Break-even calculations

Assume a lean pilot costs KES 200,000 monthly.

If the average recurring customer contribution after direct service-delivery costs is KES 10,000 monthly:

$$ N = \frac{200,000}{10,000} = 20 $$

The pilot needs 20 equivalent customer contributions to cover the operating cost.

For the growing operator:

$$ N = \frac{550,000}{15,000} \approx 37 $$

For the regional federation:

$$ N = \frac{1,350,000}{25,000} = 54 $$

These are simplified contribution-based calculations. They do not establish customer demand, collection rates, tax obligations or actual achievable margins.

#### 8.5 Capital expenditure

The pilot should prioritise equipment that is repairable and replaceable.

Potential requirements:

* One primary server.
* One independent backup server.
* Network switching and routing.
* UPS and power protection.
* Appropriate cooling and physical security.
* Spare disks and critical replacement parts.
* Workstations and testing equipment.
* Reliable connectivity.
* Offsite recovery capability.

Obtain at least three independent supplier quotations before committing to hardware.

Avoid purchasing a large rack, extensive storage array or complex cluster before utilisation and customer demand justify it.

#### 8.6 Financial controls

The cooperative should maintain:

* A separate operating account.
* An independently reviewed annual budget.
* A capital replacement reserve.
* A security and disaster recovery reserve.
* Published member financial reports.
* Procurement and conflict-of-interest rules.
* Defined limits on executive spending authority.
* Transparent grant and donation accounting.

The technical team should not have unrestricted control over the financial system simply because it administers the infrastructure.

### PART IV — Implementation and institutional roadmap

### 9. Phased implementation

The correct approach is to establish operational competence before attempting regional infrastructure.

**WARENA implementation roadmap**

* **Phase 0 — Research and constitutional preparation** (0–2 months)
  * Requirements and stakeholder analysis.
  * Technical architecture specification.
  * Legal and cooperative feasibility.
  * Governance charter.
  * Financial and risk assessment.
  * Supplier and hardware evaluation.
  * Exit condition: approved design, budget and accountable project ownership.

* **Phase 1 — Sysadmin laboratory** (2–4 months)
  * Debian infrastructure laboratory.
  * GNU Guix experimentation.
  * Networking and firewall laboratory.
  * Identity and access management.
  * Virtualisation and storage.
  * Automated configuration.
  * Monitoring and backup tests.
  * Exit condition: reproducible infrastructure and documented recovery procedures.

* **Phase 2 — Operational pilot** (4–8 months)
  * Production-like hosting.
  * Managed Linux services.
  * Secure remote administration.
  * Customer onboarding.
  * Service agreements.
  * Incident management.
  * Financial reporting.
  * Exit condition: independently verified operational reliability and paying demand.

* **Phase 3 — Cooperative and community services** (8–14 months)
  * Formalise ownership arrangements.
  * Establish democratic membership.
  * Introduce federated services.
  * Develop cooperative service offerings.
  * Assess community-network licensing.
  * Establish independent audit.
  * Exit condition: sustainable membership and functioning institutional controls.

* **Phase 4 — Federation and regional expansion** (14–24 months)
  * Connect independent operators.
  * Establish shared standards.
  * Expand community connectivity where justified.
  * Introduce HPC and edge-computing services.
  * Develop regional partnerships.
  * Establish common procurement and training.
  * Exit condition: independently sustainable participating institutions.

Planning horizon, not a delivery commitment. Timelines depend on funding, personnel, regulatory approvals and demand.

### 10. Risk register

A serious feasibility study must identify the ways this project could fail.

| Risk | Severity | Mitigation |
|------|----------|------------|
| Founder dependency | High | Succession and delegated authority |
| Vendor lock-in | High | Open standards and tested migrations |
| Insufficient revenue | High | Paid pilot and break-even gates |
| Cyberattack | Critical | Defence in depth and incident response |
| Administrator misconduct | High | Least privilege and independent audit |
| Loss of backups | Critical | Offline and geographically separate recovery |
| Governance capture | High | Democratic control and independent review |
| Regulatory non-compliance | High | Legal review and licensing register |
| Technical overengineering | High | Reuse mature systems and staged deployment |
| Skills shortage | High | Training and shared administration |
| Power instability | High | UPS, power planning and recovery |
| Cooperative conflict | Medium–High | Clear membership and dispute procedures |
| Community trust failure | High | Transparency and privacy protections |

#### 10.1 Five non-negotiable safeguards

* No single person should control infrastructure, finances and oversight.
* No critical service should have only one administrator.
* No important data should exist in only one location.
* No production change should lack traceability and appropriate approval.
* No institution should have unrestricted authority over members' personal data.

### 11. Operational performance indicators

The architecture must be measurable.

| Indicator | Initial target |
|-----------|----------------|
| Critical service availability | 99.5% monthly, progressing by service tier |
| Critical configuration in version control | 100% |
| Critical systems with tested backups | 100% |
| Privileged accounts with MFA | 100% where supported |
| Critical incidents with documented review | 100% |
| Production changes with audit trail | 100% |
| Successful scheduled restoration exercises | 100% of scheduled tests |
| Critical services with named secondary administrator | 100% |
| Vendor dependencies with exit documentation | 100% |
| Quarterly financial reporting | 100% |

Availability targets must be accompanied by defined measurement windows, exclusions and incident reporting.

For backup testing, a successful backup job is not proof of recoverability. Actual restoration is the acceptance test.

### PART V — Proposed WARENA constitutional and technical charter

### 12. Foundational principles

I recommend adopting the following as the initial draft of the WARENA infrastructure charter.

# WARENA — SOVEREIGN COMPUTING & COMMUNITY INFRASTRUCTURE

## Foundational Charter — Research Draft 0.1

### Preamble

WARENA exists to research, develop, operate and enable independently governable computing infrastructure.

Its purpose is to advance technological freedom, local capacity, institutional accountability, economic participation and the sustainable development of shared digital resources.

Its infrastructure shall serve people and institutions rather than require people and institutions to serve infrastructure vendors.

### Article I — Technological Freedom

1. Prioritise free and open-source software.
2. Preserve users' freedoms to use, study, modify and redistribute software.
3. Respect upstream licences and intellectual contributions.
4. Avoid unnecessary proprietary dependencies.
5. Preserve practical migration and replacement capabilities.

### Article II — Sovereignty

1. Promote local and community capacity to operate essential services.
2. Protect data portability and institutional independence.
3. Support distributed and federated infrastructure.
4. Encourage local-first and offline-capable operations.
5. Maintain documented continuity and succession arrangements.

### Article III — Ownership and Economic Participation

1. Shared assets shall have clearly documented ownership and custodianship.
2. Cooperative participation shall be democratic and accountable.
3. Workers and contributors shall receive fair recognition and compensation.
4. Financial sustainability shall be based on transparent economic activity.
5. Community benefit shall be protected against inappropriate asset capture.

### Article IV — Separation of Authority

1. Constitutional authority belongs to the legitimate membership or constituent institution.
2. Policy authority shall be distinct from routine technical operations.
3. System administrators shall exercise only delegated technical privileges.
4. Independent oversight shall review financial, operational and rights-related compliance.
5. No person shall have unlimited authority over the institution.

### Article V — Rights and Privacy

1. Protect privacy and personal information.
2. Apply data minimisation.
3. Restrict access to personal information to legitimate, authorised purposes.
4. Maintain due process and independent appeal mechanisms.
5. Provide appropriate data portability and exit arrangements.

### Article VI — Security and Reliability

1. Apply least privilege and defence in depth.
2. Maintain independently recoverable backups.
3. Document and audit critical changes.
4. Maintain incident response and disclosure procedures.
5. Develop multiple competent administrators.

### Article VII — Governance

1. Publish institutional rules and decision procedures.
2. Maintain a historical record of decisions and amendments.
3. Require transparent procurement and conflict-of-interest disclosure.
4. Establish fair dispute resolution.
5. Protect minority rights and institutional continuity.

### Article VIII — Development and Collaboration

1. Prefer reuse and interoperability over unnecessary reinvention.
2. Contribute improvements upstream wherever appropriate.
3. Support independent projects and community participation.
4. Encourage education, training and knowledge transfer.
5. Preserve the distinction between verified facts, research hypotheses and institutional decisions.

### Article IX — Amendment

This charter may be amended only through a documented, deliberative and appropriately supermajoritarian process established by the institution's constitution.

No operational administrator may unilaterally amend the foundational charter.

**Status:** Proposed research draft. Not yet a registered cooperative constitution, legal instrument or formally adopted institutional policy.

### PART VI — Architecture decisions and recommendations

### 13. Recommended technology decisions

These are preliminary architectural decisions for further validation.

| Architecture decision | Recommendation | Rationale |
|-----------------------|----------------|-----------|
| Primary operating system | Debian | Mature independent community baseline |
| Reproducibility | GNU Guix | Strategic differentiator |
| Enterprise compatibility | RHEL ecosystem and SUSE | Customer interoperability |
| Configuration management | Ansible + Guix | Reuse and declarative control |
| Virtualisation | KVM/QEMU/libvirt | Mature Linux infrastructure |
| Containers | Podman | Avoid unnecessary orchestration |
| Networking | Linux networking + WireGuard | Open, manageable architecture |
| Storage | Evaluate ZFS, Btrfs and ext4 | Workload-specific selection |
| Backup | BorgBackup or Restic | Independent backup tooling |
| Observability | Prometheus + Grafana | Established ecosystem |
| Security | SELinux/AppArmor, nftables, MFA | Defence in depth |
| Governance | Debian-inspired constitution | Documented authority and dispute procedures |
| Ownership | Cooperative feasibility study | Democratic economic participation |
| Community networking | CA-compliant model | Regulatory legitimacy |
| Hurd | Research laboratory | Architectural experimentation |

### 14. What WARENA should NOT build

This is a particularly important conclusion.

The initial project should not attempt to create:

* A new Linux kernel.
* A new package manager.
* A new general-purpose distribution.
* A new hypervisor.
* A new container runtime.
* A proprietary identity platform.
* A new monitoring ecosystem.
* A new cryptographic protocol.
* A replacement for established network standards.

These would consume engineering resources without necessarily creating competitive advantage.

Instead, WARENA should invest in:

* Integration.
* Reproducibility.
* Independent operation.
* Community governance.
* Systems engineering.
* Security assurance.
* Documentation.
* Service delivery.
* Training.
* Upstream contributions.

This is how a comparatively small technical organisation can create substantial infrastructure value.

### PART VII — Research references and primary documentation

The following sources should form the research library. They are preferable to relying on vendor marketing or secondary summaries alone.

### A. GNU/Linux and enterprise infrastructure

* Linux kernel documentation
* Red Hat: CentOS Stream
* Red Hat: Evolution of CentOS Stream
* SUSE product lifecycle
* Ubuntu Pro
* Fedora documentation
* AlmaLinux
* Rocky Linux

### B. Software freedom and governance

* GNU: What is Free Software?
* GNU GPL version 3
* Debian Social Contract
* Debian Constitution
* Software Freedom Conservancy
* Open Source Definition

### C. Systems administration and security

* GNU Guix reference manual
* Linux kernel administration
* NIST Zero Trust Architecture
* NIST Cybersecurity Framework
* WireGuard
* Prometheus documentation

### D. Kenya and cooperative infrastructure

* Constitution of Kenya, 2010
* Communications Authority of Kenya
* Universal Service Fund
* Kenya data protection laws
* Registration of cooperatives
* International Cooperative Alliance principles

### PART VIII — Final strategic determination

### 15. What should WARENA actually become?

My recommendation is not to become another Red Hat, another Debian, or another telecommunications operator.

Instead, WARENA should develop into a sovereign infrastructure engineering and enablement ecosystem.

**WARENA**

**Sovereign Computing & Community Infrastructure**

**GRIT · Infrastructure · Engineering · Enablement**

**Three institutional pillars**

**01 · Enterprise**
WARENA Compute
Infrastructure engineering, systems administration, enterprise Linux, reproducible computing, hosting and professional support.

**02 · Commons**
Community Infrastructure
Shared services, independent operators, cooperative participation, community networking and federated infrastructure.

**03 · Governance**
Sovereignty and Accountability
Rights, institutional continuity, independent audits, constitutional governance and transparent operations.

**The architectural doctrine**

* Libre-first.
* Local-first.
* Reproducible.
* Interoperable.
* Federated.
* Independently operable.
* Cooperatively governable.
* Constitutionally accountable.

**BEAUTIFUL ROOTS. SOVEREIGN SYSTEMS.**

### 16. Decisions requiring formal approval

I would carry the following forward as the proposed architecture baseline, with the distinction between research approval and production authorisation preserved.

| Decision | Recommendation |
|----------|----------------|
| Distribution strategy | Approve Debian baseline and Guix research track |
| Enterprise research | Approve Red Hat, SUSE, Canonical and independent distribution comparison |
| GNU Hurd | Approve research-only track |
| Infrastructure design | Approve modular, federated architecture |
| Automation | Approve declarative and version-controlled configuration |
| Security | Approve least privilege, Zero Trust and independent audit |
| Governance | Approve separation-of-powers design for drafting |
| Ownership | Commission cooperative and legal feasibility |
| Community networks | Commission CA licensing assessment |
| Financial model | Approve pilot economics for validation, not expenditure |
| Production deployment | Require separate implementation approval |

### 17. Immediate execution priorities

My recommended order:

* Produce the complete WARENA Systems Architecture Specification.
* Establish the sysadmin laboratory and reproducible configuration repository.
* Produce the governance constitution and decision-rights register.
* Develop the cooperative and Kenyan regulatory feasibility assessment.
* Build an independently testable infrastructure pilot.
* Validate customer demand and financial sustainability.
* Only then consider expansion into community-operated infrastructure.

**Final recommendation**

Build the institution and operational capability before scaling the infrastructure.

A sovereign system is not merely a server that its owner can administer. It is an infrastructure ecosystem whose users can exercise their rights, whose operators can sustain its services, whose institutions can govern it legitimately, and whose components can be replaced without destroying the whole.

That is the standard WARENA should pursue.

**Scope boundary:** This study is a research and architecture proposal. No repositories, production systems, legal entities, regulatory applications, procurement commitments or live infrastructure have been modified or established.

The next concrete deliverable should be the **WARENA Master Architecture & Governance Specification v1.0**, with an implementation-ready technical design, institutional constitution, service catalogue, financial model, security baseline and traceable decision register.
