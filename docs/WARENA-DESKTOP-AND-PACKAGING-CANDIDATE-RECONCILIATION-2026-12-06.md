# WARENA Desktop and Packaging Candidate Reconciliation — 6 December 2026

**Status:** RESEARCH UPDATE / DECISION RECONCILIATION.  
**Scope:** GNU Guix, Nonguix, RDE, Nix/NixOS, X.Org, XLibre, Gershwin, Guile-WM/dwl-guile, Niri and Noctalia.  
**No system migration, installation, package build, compositor launch or runtime test is claimed.**

## 1. Decision summary

- GNU Guix / Guix System remains the preferred system and package-management research baseline.
- Nonguix is a conditional firmware exception, not a silent change to libre-first policy.
- RDE is a candidate configuration layer within Guix, not a separate OS.
- X.Org remains the compatibility-first desktop baseline.
- XLibre is an experiment, not an assumed drop-in replacement.
- Gershwin remains a GNUstep/Objective-C desktop research target.
- Guile-WM and dwl-guile remain programmable Wayland experiments.
- Niri is a candidate Wayland compositor for a separate test profile.
- Noctalia is an optional desktop shell, not a compositor or OS.
- Nix/Nixpkgs are comparative package/build tools; NixOS is a separate distribution and is not adopted.

No candidate displaces pursuit-to-capability analysis. The reference workstation must pass Gate A before installation or migration.

## 2. Category correction

| Name | Correct category | Not the same as |
|---|---|---|
| GNU Guix | Functional package manager; basis of Guix System | NixOS |
| Guix System | GNU/Linux distribution built around Guix | Guix package manager alone |
| Nonguix | External Guix channel and package/firmware source | Official Guix project |
| RDE | Guix-oriented configuration framework | Distribution or package manager |
| Nix | Functional package/build manager | NixOS |
| Nixpkgs | Nix package collection | NixOS |
| NixOS | Linux distribution using Nix | Nix package manager alone |
| X.Org | X11 display-server implementation | Desktop environment |
| XLibre | X server project in X.Org lineage | Wayland compositor |
| Gershwin | GNUstep-oriented desktop environment | X server or package manager |
| Guile-WM / dwl-guile | Guile-oriented window-management/compositor experiment | Full OS |
| Niri | Scrollable-tiling Wayland compositor | Desktop shell |
| Noctalia | Desktop shell and widgets for supported compositors | Compositor or OS |
| Flatpak | Application packaging and sandbox format | Host OS |

## 3. Current upstream observations

### GNU Guix

The 2026 research snapshot identifies GNU Guix 1.5.0 as the current release. Re-check the official announcement, manual and package branch before pinning channels. The release number does not establish support for the exact EliteBook hardware, installed firmware or selected RDE configuration.

Qualification:
- pin exact channel commit and record authentication context;
- decide whether the target uses the libre kernel or a documented Nonguix path;
- evaluate essential packages and services against the pinned revision;
- build and test on a disposable target before touching the primary workstation;
- preserve recovery media and a known-good generation.

Project: https://guix.gnu.org/  
Release announcement: https://guix.gnu.org/blog/2026/gnu-guix-1.5.0-released/

### Nix and NixOS

Nix is a package/build ecosystem; NixOS is a distribution whose system configuration is built around Nix. Assess them separately.

Retain Nix for bounded package comparison, development environments where upstream provides a flake, and cross-build/reproducibility experiments (including the previously documented Hurd research). Do not introduce NixOS as a parallel default. Record exact flake inputs, lock file, revision, cache trust and store closure. Avoid two competing host-level configuration authorities unless a test requires it.

Project: https://nixos.org/  
Nix reference: https://nix.dev/

### X.Org and XLibre

X.Org remains the known compatibility baseline. Evaluate XLibre as a distinct server implementation with its own upstream, patch set, driver coverage, security response and distribution integration.

Compare GPU/Mesa, input/accessibility, multi-monitor/scaling/colour, compositing/capture/remote desktop, power/suspend, application compatibility, security maintenance, packaging and rollback. Do not call XLibre a proven drop-in replacement until tests pass on the actual target.

### Gershwin

Retain Gershwin as a GNUstep-oriented desktop research path. Its relevance is the native Objective-C/GNUstep ecosystem, not a claim of complete Linux application coverage.

Record upstream revision, GNUstep dependencies, X11/session integration, application coverage, accessibility, input/audio/power/multi-monitor behavior, packaging and maintenance ownership.

### Guile-WM and dwl-guile

The existing dwl-guile and home-service-dwl-guile repositories remain bounded experiments. Preserve upstream source identity and local deltas. Treat package evaluation, compilation, Guix Home activation and a working Wayland session as separate evidence events.

A successful `make`, Guix evaluation or generated Home configuration is not runtime validation. Record dependency versions, wlroots/Wayland compatibility, logs, input/output behavior and rollback.

### Niri

The upstream release record identifies v26.04 as a 2026 release and describes Niri as a scrollable-tiling Wayland compositor. Release notes include mainline background-effect/blur support and packaging-relevant changes. This makes it a credible comparison candidate, not an automatic WARENA desktop choice.

Test on a disposable profile:
- AMDGPU/Mesa, outputs and multi-monitor behavior;
- keyboard/input, accessibility, portals, screenshots, screen sharing and remote desktop;
- audio, suspend/resume, battery and thermal behavior;
- actual WARENA, GENJE and IKAI applications;
- upgrade and rollback.

Upstream: https://github.com/niri-wm/niri  
Release record: https://github.com/niri-wm/niri/releases

### Noctalia

Noctalia is a shell layer for supported compositors, not a compositor. The current research snapshot surfaced v5.6.0 (20 November 2026), with changes to widgets, settings, plugin API, compositor integrations and packaging. Verify exact release/tag before packaging.

Review:
- shell plugins and their permissions;
- helper executables and PAM integration;
- lock-screen authentication;
- IPC with compositor and system services;
- network-backed widgets and data sources;
- startup/resource use and offline behavior;
- packaging dependencies and configuration migrations.

Noctalia is optional. Do not install it by default merely to obtain a visual theme. First prove the compositor and base session; then test packaging, lock-screen/PAM behavior, plugin isolation and offline operation.

Upstream: https://github.com/noctalia-dev/noctalia  
Release record: https://github.com/noctalia-dev/noctalia/releases

## 4. Candidate disposition

| Candidate | Disposition | Next proof |
|---|---|---|
| Guix / Guix System | Preferred research baseline | Pinned evaluation/build, firmware plan, boot/recovery on disposable target |
| Nonguix | Conditional exception | Exact device firmware requirement, source and licence record |
| RDE | Evaluate within Guix | Maintenance, channel compatibility and reproducible configuration |
| Nix / Nixpkgs | Comparative reference | Bounded development shell or cross-build with pinned inputs |
| NixOS | Not selected | Reopen only if a documented requirement defeats Guix baseline |
| X.Org | Compatibility baseline | Actual device/workload matrix |
| XLibre | Experimental comparison | Driver, security, packaging and app compatibility |
| Gershwin | Research target | GNUstep build, session and app coverage |
| Guile-WM / dwl-guile | Experimental | Separate build, activation, runtime and rollback evidence |
| Niri | Candidate Wayland compositor | Hardware, portals, accessibility, media, power and Guix package |
| Noctalia | Optional shell candidate | Pinned package, PAM helper, plugin and offline tests |
| Flatpak | Per-app exception | Portal, permissions, runtime and data ownership review |

## 5. Required test protocol

For each candidate, record: exact hardware and firmware; upstream URL/tag/commit/licence; package source and build inputs; configuration and hashes; evaluation, build, install/activation and runtime results separately; logs and measured latency/power/resource data; accessibility, privacy, network/offline and security behavior; rollback/recovery; reviewer/date/disposition.

## 6. Immediate next step

The next technical action is a read-only inventory of the actual HP EliteBook 835 G8 and a separately verified backup/restore path. Do not begin Guix installation, partition changes, firmware updates, compositor replacement or desktop migration before Gate A is satisfied.

**Human authority remains explicit: AI suggests. The human decides.**

## XLibre upstream delta · 24 December 2026

A 25.3.0 beta release was reported on 22 December 2026. Preserve the earlier 25.2.x/RC references as historical observations. This does not change the WARENA decision: X.Org remains the control baseline and XLibre remains a separate evaluation candidate. A beta release is not a stable recommendation, a Guix package result, a WARENA build or a host qualification. Compare the same hardware, drivers, display workloads, security fixes, input paths and recovery criteria before considering promotion.

See [WARENA-02 Existing Systems and Upstream Audit](WARENA-02-EXISTING-SYSTEMS-AND-UPSTREAM-AUDIT-2026-12-24.md).

