> **Evidence maintenance review · 6 December 2026:** This register contains dated upstream snapshots from October and November 2026. Those dates are part of the evidence, not a claim that every version, release, Guix package, dependency or project status has been re-checked on 6 December. Treat time-sensitive rows as **HISTORICAL SNAPSHOT / REVALIDATION REQUIRED** until the exact upstream source, revision, licence, Guix channel/package result and relevant host/build evidence are refreshed for the implementation being considered. A row marked “exists upstream” establishes only that the referenced version was found at its recorded verification date. It does not establish currentness, compatibility, installation, support or deployment. Do not silently update version strings without retaining the source, check date and supersession trail. See [Validation Discipline](VALIDATION.md) and [Evidence Status](EVIDENCE-STATUS.md).

---

# WARENA stack register

**Status:** RESEARCH / REGISTER CONTRACT · 2026-10-26 · reviewed 2026-11-18  
**Rule:** A version that exists upstream is **not** evidence of deployment.

Public GitHub under @donfelohke documents architecture and intent. It does **not**, by itself, prove a production fleet.

Related: [DESKTOP-ARCHITECTURE.md](./DESKTOP-ARCHITECTURE.md) · [RDE + DWL-Guile reuse audit](./RDE-DWL-GUILE-REUSE-AUDIT-2026-10-28.md) · [GNU Guile ecosystem audit](./GNU-GUILE-ECOSYSTEM-AUDIT-2026-10-30.md) · [Technology Constitution](./TECHNOLOGY-CONSTITUTION-2026-11-17.md) · [Guile-WM / WM-NG audit](./GUILE-WM-WMNG-GUIX-SESSION-AUDIT-2026-11.md) · [FORK-AND-CONFIGURATION-ARCHITECTURE-2026-11.md](./FORK-AND-CONFIGURATION-ARCHITECTURE-2026-11.md) · [VALIDATION.md](./VALIDATION.md) · [feloh-corpus source register](https://github.com/donfelohke/feloh-corpus/blob/main/docs/source-register.md)

---

## Evidence vocabulary

| Maturity | Meaning |
|----------|--------|
| **LIVE** | Named host + resolved config + date + operational observation + recovery path |
| **PROTOTYPE** | Built/run in a controlled environment; not production |
| **RESEARCH** | Documented experiment or study |
| **CONCEPT** | Specified only |
| **UNKNOWN** | Insufficient evidence |

| Field | Required meaning |
|-------|------------------|
| Component | Exact software or service name |
| Claimed version | Version asserted by inventory |
| Upstream evidence | Official release/tag + verification date |
| Guix evidence | Package, channel revision, availability result — or UNKNOWN |
| Host evidence | Named host or **UNKNOWN** |
| Configuration evidence | Manifest / system.scm / lock file ref — or UNKNOWN |
| Maturity | LIVE · PROTOTYPE · RESEARCH · CONCEPT · UNKNOWN |
| Verification | Observation, date, outcome — or UNKNOWN |
| Recovery | Backup/restore or rollback note — or UNKNOWN |
| Evidence link | Commit, release URL, or redacted deploy record |

**Guix package available ≠ installed. Installed ≠ service operational.**

Do **not** use a single ambiguous **CANON** label to mean “production-deployed.”

---

## Configuration ownership (2026-11-09)

`donfelohke/WARENA` is the sole configuration home for RDE notes, Guix Home policy, architecture and maintenance. There is no separate `warena-rde` repository.

| Component | Role | Ownership | Maturity |
|-----------|------|-----------|----------|
| WARENA repository | Configuration home, stack policy | donfelohke/WARENA | DOCUMENTATION / RESEARCH |
| dwl-guile | Guile-configurable Wayland compositor | External upstream: [engstrand-config/dwl-guile](https://github.com/engstrand-config/dwl-guile) | RESEARCH / EXTERNAL REFERENCE |
| home-service-dwl-guile | Guix Home integration | External upstream: [engstrand-config/home-service-dwl-guile](https://github.com/engstrand-config/home-service-dwl-guile) | RESEARCH / EXTERNAL REFERENCE |
| RDE (abcdw/rde) | Declarative environment | Upstream pin | RESEARCH (dependency) |
| gptel | Emacs LLM interface | Upstream package | RESEARCH (dependency) |
| engstrand-config/guix-dotfiles | Reference study only | Upstream reference | REFERENCE ONLY |

These are independently owned external projects. Preserve their upstream licence and attribution when referencing or integrating them; no FELOH fork ownership, local patch set, installation or LIVE session is implied.

---

## Upstream existence checks (selected pins)

Verified as *version exists upstream* on 2026-10-26 unless noted. Deployment remains **UNKNOWN** unless host evidence is added later.

| Component | Claimed | Upstream | Guix | Host | Config | Maturity | Verification | Recovery | Evidence link |
|-----------|---------|----------|------|------|--------|----------|--------------|----------|---------------|
| GNU Guix | 1.5.0 | Exists (released 2026-01-23) | Hurd integration documented; target package coverage must be refreshed | UNKNOWN | UNKNOWN | RESEARCH (Hurd target) / UNKNOWN (host deployment) | Upstream integration and Hurd-specific commits reviewed 2026-11-20 | UNKNOWN | https://guix.gnu.org/blog/2026/gnu-guix-1.5.0-released/ |
| GNU Hurd | 0.9 development series | Upstream master active; recent libports and libnetfs changes reviewed 2026-11-20 | Guix targets i586-gnu and x86_64-gnu; ChildHurd available as experimental VM service | UNKNOWN | UNKNOWN | RESEARCH | Upstream and Guix activity snapshot 2026-11-20; no WARENA image or host validation | UNKNOWN | https://www.gnu.org/software/hurd/ |
| GNU Mach | Hurd microkernel | Upstream component; independent kernel activity tracking required | Indirectly required by GNU/Hurd target | UNKNOWN | UNKNOWN | RESEARCH | No WARENA kernel build or hardware validation | UNKNOWN | https://git.savannah.gnu.org/cgit/hurd/gnumach.git/ |
| GNU Shepherd | 1.0.9 | Exists (released 2025-12-03) | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Version existence only; release record checked 2026-11-21 | UNKNOWN | https://lists.gnu.org/archive/html/info-gnu/2025-12/msg00003.html |
| GNU Guile | 3.0.11 | Exists (released 2025-12-01; current stable 3.0 series on 2026-11-21) | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Version existence only; current stable series checked 2026-11-21 | UNKNOWN | https://lists.gnu.org/archive/html/info-gnu/2025-12/msg00002.html |
| dwl-guile | v2.0.2 observed | engstrand-config/dwl-guile (dwl v0.4 / wlroots 0.16.x base) | UNKNOWN | UNKNOWN | UNKNOWN | RESEARCH / EXTERNAL REFERENCE | Ownership verified 2026-12-23 | UNKNOWN | https://github.com/engstrand-config/dwl-guile |
| home-service-dwl-guile | upstream main | engstrand-config/home-service-dwl-guile | UNKNOWN | UNKNOWN | UNKNOWN | RESEARCH / EXTERNAL REFERENCE | Ownership verified 2026-12-23 | UNKNOWN | https://github.com/engstrand-config/home-service-dwl-guile |
| restic | 0.19.1 | Exists (2026-07-05) | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Version existence only | UNKNOWN | https://github.com/restic/restic/releases/tag/v0.19.1 |
| Yggdrasil | 0.5.13 | Exists (2026-02-24); 0.5.14/0.5.15 also exist | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Version existence only | UNKNOWN | https://github.com/yggdrasil-network/yggdrasil-go/releases/tag/v0.5.13 |
| linux (nonguix) | 6.18 LTS claim | Not verified this pass | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |
| SQLite | 3.47.x claim | Not verified this pass | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |
| nftables | (unpinned) | Generic component | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |
| nginx | 1.30.5 claim | Not verified this pass | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |
| Cage | 0.3.0 claim | Not verified this pass | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |
| OpenSSH | 9.x claim | Generic series | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |
| MagicMirror² | 2.37.0 claim | Not verified this pass | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |
| ungoogled-chromium | (unpinned) | Not verified this pass | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |
| Emacs | 29.x / WMOL claim | Not verified this pass | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |
| WARENA Pay Core | v1.0 | No public deploy evidence in @donfelohke GitHub | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |
| M-Pesa Daraja | 3.0 | External API; integration not evidenced here | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |
| KRA eTIMS | — | External; integration not evidenced here | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |
| H68K (RK3568) | hardware | Hardware claim; no host log in public repos | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |
| “32 Mashakura apps” | inventory claim | Not evidenced as public repos/releases | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | — |

---

## Profile stack (desktop — architecture only; reconciled 2026-11-30)

| Component | Role | Current maturity / decision |
|---|---|---|
| X.Org | X11 control and compatibility baseline | RESEARCH / BASELINE |
| XLibre | Separate X11 server candidate | RESEARCH / RELEASE-CANDIDATE EVALUATION |
| Gershwin | GNUstep / Objective-C desktop environment | RESEARCH / FIRST-CLASS PACKAGING PROTOTYPE; not default |
| Gershwin WM | Window manager within the Gershwin desktop track | RESEARCH / QUALIFICATION REQUIRED |
| Guile-WM | Upstream Scheme window-manager toolkit | EXPERIMENTAL / RESEARCH ONLY; not default |
| WM-NG | Separate WARENA native C/XCB core with Guile policy research | CONCEPT / RESEARCH; do not conflate with upstream Guile-WM |
| Window Maker | Mature X11 comparator / fallback candidate | RESEARCH |
| Sway | Wayland comparison and recovery baseline | RESEARCH |
| dwl-guile + RDE | Secondary programmable Wayland experiment | RESEARCH / EXPERIMENTAL |

**Current policy:** WARENA is X11-first. X.Org is the control baseline; XLibre is evaluated separately. Gershwin is the leading integrated GNUstep desktop packaging target, not a production default. Guile-WM is experimental and is not a default session. WM-NG is a distinct WARENA research architecture. No desktop session is promoted to LIVE or production default without build, login/logout, application, graphics/input, accessibility, stability and recovery evidence.

The older 2026-11-17 description of Guile-WM and Gershwin as intended default selectable sessions is superseded by the 2026-11-30 WARENA COMPUTE decision reconciliation. Historical recommendations remain historical.

See [DESKTOP-ARCHITECTURE.md](./DESKTOP-ARCHITECTURE.md), [Guile-WM / WM-NG audit](./GUILE-WM-WMNG-GUIX-SESSION-AUDIT-2026-11.md), [Malleable Computer research](./WARENA-COMPUTE-MALLEABLE-COMPUTER-TECHNICAL-RESEARCH-AND-IMPLEMENTATION-PLAN-2026-11-30.md) and [research update](./WARENA-COMPUTE-RESEARCH-UPDATE-2026-11-30.md).

---

## WARENA COMPUTE decision reconciliation — 2026-11-30

| ID | Decision | Maturity / evidence boundary |
|---|---|---|
| G1 — GNU Guix | Adopt as reference foundation; keep compatibility environments | Architecture decision; host install and rollback unverified |
| G2 — Gershwin / GNUstep | First-class Guix packaging target | Prototype target; no WARENA Guix build evidenced |
| G3 — Guile-WM | Experimental research only | No formal releases returned; last upstream push metadata 2019-07-08 |
| G4 — X.Org / XLibre | X.Org baseline; XLibre parallel evaluation | XLibre 25.2.4-rc1 upstream; no WARENA benchmark |
| G5 — Agent control plane | Develop human-authorized, capability-scoped workflow | Proposal; adversarial tests pending |
| H1 — EliteBook 835 G8 | Reference hardware | Exact SKU and host inventory UNKNOWN |
| M1 — PipeWire | Preferred multimedia infrastructure candidate | Integration and latency tests pending |
| R1 — Btrfs / Restic | Recovery architecture candidates | Restore not demonstrated |

These entries record WARENA decisions and evidence boundaries. They do not imply installation, build, runtime, benchmark, production or deployment status.


---

## How to promote a row to LIVE

1. Named host (or equivalent durable identity)  
2. Resolved configuration (manifest / system config / channel lock)  
3. Verification date and outcome   
4. Recovery procedure tested or documented   
5. Evidence link retained in-repo or securely referenced  

Until then: keep **UNKNOWN** or **RESEARCH** / **CONCEPT**.

---

## Stewardship

- Prefer updating this register over inventing parallel “CANON lists” in chat.  
- Cross-link FELOH Corpus claim/source registers when claims enter the corpus.  
- Never commit secrets, customer payment data, or private host credentials.  


## Current technology-policy precedence — 2026-11-17

This document must be read subject to the current [WARENA Technology Constitution](https://github.com/donfelohke/WARENA/blob/main/docs/TECHNOLOGY-CONSTITUTION-2026-11-17.md) and [FELOH Corpus technology policy](https://github.com/donfelohke/feloh-corpus/blob/main/docs/technology-policy-2026-11-17.md). JavaScript is prohibited as a language, runtime, framework or dependency; web technologies are excluded as WARENA/IKAI application and runtime architecture. Prefer native, libre, local-first and user-controlled interfaces. Candidate tools listed in this document do not become approved dependencies merely by appearing here. Historical descriptions remain historical; apply this policy to current and future decisions.


## Current desktop decision precedence — 2026-11-18

Read all desktop rows subject to the [WARENA Technology Constitution](./TECHNOLOGY-CONSTITUTION-2026-11-17.md) and the current [X11-first desktop architecture decision](./DESKTOP-ARCHITECTURE.md). The intended session tracks are Gershwin (native GNUstep/Objective-C) and Guile-WM / WM-NG (Guile policy; native XCB ownership for WM-NG). X.Org is the initial compatibility baseline; XLibre is a separate compatibility experiment. Sway is a comparison/recovery baseline; dwl-guile/Wayland is secondary and experimental. This records policy and research direction only: Guix package availability, build, session integration, host installation and recovery remain separate evidence gates.


## Desktop product and portability comparators — 2026-11-22

The following are upstream reference projects, not WARENA dependencies or deployed components. The source review and architectural implications are recorded in [Omarchy / Omaxian comparative desktop research](OMARCHY-OMAXIAN-GUIX-DESKTOP-ARCHITECTURE-RESEARCH-2026-11-22.md).

| Project | Observed upstream evidence | WARENA disposition | WARENA Guix / host / build evidence |
|---|---|---|---|
| Omarchy | v4.5.0 release published 2026-11-05; Quattro shell consolidation documented in v4.0.0 | Product-integration and shell-architecture case study only | UNKNOWN / not tested |
| Quickshell | Official project describes QtQuick/QML desktop-shell toolkit and X11/Wayland-related integrations | Reference implementation only; direct adoption conflicts with current JavaScript/runtime policy pending formal policy change | UNKNOWN / not tested |
| Omaxian | Official repository describes Debian-family X11/XLibre + i3 port; latest release endpoint v1.2.2 published 2026-11-16 | Portability and adaptation case study only; retains Quickshell/QML | UNKNOWN / not tested |
| GNU Guix | Official manual documents declarative configuration, generations and rollback | Existing WARENA foundation; exact host/channel evidence remains independently required | WARENA host deployment UNKNOWN |
| RDE | Upstream Scheme configuration framework; WARENA uses as upstream research dependency | Continue upstream-first evaluation; do not create a duplicate RDE repository | Exact pinned channel/build state UNKNOWN |

Upstream source references:
- https://github.com/omacom/omarchy/releases/tag/v4.5.0
- https://github.com/omacom/omarchy/releases/tag/v4.0.0
- https://quickshell.org/about/
- https://github.com/aozora/omaxian/releases/tag/v1.2.2
- https://guix.gnu.org/manual/en/
- https://github.com/abcdw/rde

**Evidence rule:** upstream release existence is not a Guix package, successful build, installed host, operational service, graphical acceptance test or deployment. Recheck version and channel state before implementation work.

## Upstream revalidation delta · 24 December 2026

This section supersedes older version observations only where it explicitly names a newer upstream observation. Earlier rows remain as dated history. Guix package availability, WARENA builds and host deployment remain UNKNOWN unless separately evidenced.

| Component | Latest observed upstream evidence in this review | WARENA status |
|---|---|---|
| Restic | 0.20.0, released 19 Nov 2026; supersedes 0.19.1 as latest observed upstream version | Guix package, installation and restore test UNKNOWN |
| Yggdrasil | 0.5.15, released 24 Oct 2026; Go 1.26 required to build this release | Package, peer test and deployment UNKNOWN |
| XLibre | 25.3.0 beta reported 22 Dec 2026; beta/testing quality, not a stable-production recommendation | Separate evaluation against X.Org; Guix package and WARENA test UNKNOWN |
| SuperCollider | 3.14.1, released 24 Nov 2026 | Package, audio backend and latency test UNKNOWN |
| libobjc2 | 2.3 listed as latest in surfaced upstream releases | ABI compatibility with chosen GNUstep/Clang versions UNKNOWN |
| RTAB-Map | ROS index lists 0.23.14; maintained ROS package record observed | Sensor pipeline and WARENA hardware test UNKNOWN |
| TidalCycles | GitHub repository archived; project directs active development to Codeberg | Update canonical source reference; revalidate Codeberg releases and dependencies |
| RDE | GitHub repository is a mirror of SourceHut canonical project | Verify canonical upstream revision and channel introduction before pinning |

Do not promote these observations to PACKAGE AVAILABLE, BUILT, PROTOTYPE or LIVE. See [WARENA-02 Existing Systems and Upstream Audit](WARENA-02-EXISTING-SYSTEMS-AND-UPSTREAM-AUDIT-2026-12-24.md) for source references, limitations and the complete next-verification list.

