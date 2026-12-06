# WARENA Capability & Technology Audit — Reference Workstation and GNU/Linux Foundation

**Document ID:** WARENA-AUDIT-FOUNDATION-2026-12-06  
**Audit stage:** A — Pursuit / capability inventory; B — requirements and foundation qualification  
**Target:** HP EliteBook 835 G8 · AMD Ryzen 5 PRO 5650U (reference family; exact unit UNKNOWN)  
**Status:** RESEARCH / SPECIFICATION / NOT EXECUTED  
**Authority:** WARENA technical architecture; shared governance and provenance remain with the FELOH Corpus.  
**Governing rule:** specification ≠ configuration ≠ build ≠ host verification ≠ deployment.

## 0. Executive finding

The EliteBook 835 G8 is a credible x86-64 reference platform for WARENA's first reproducible GNU/Linux workstation qualification. HP's family specification supports the Ryzen 5 PRO 5650U (6 cores / 12 threads), integrated Radeon graphics, two customer-accessible DDR4-3200 SODIMM slots, up to 64 GB memory, M.2 storage and multiple possible wireless modules. Those are family-level facts, not a verified inventory of the actual laptop.

**The first engineering task is not installation. It is identification, recovery readiness and hardware qualification.** The actual product number, RAM population, SSD, wireless chipset, BIOS/UEFI version, battery health, display variant, Secure Boot state and current operating system remain unknown until read-only inspection is performed.

### Current architectural disposition

| Layer | WARENA direction | Current evidence status |
|---|---|---|
| Reference hardware | HP EliteBook 835 G8 / Ryzen 5 PRO 5650U | Model family specified; exact unit unknown |
| System foundation | GNU Guix System | Reference foundation adopted; Gate A not executed |
| Configuration | Guix System + Guix Home + RDE | Research/configuration direction; coherent pinned set not yet host-verified |
| Service supervision | GNU Shepherd | Guix system service model; workload and graphical-session integration still require tests |
| Kernel | Separate Linux-Libre and conventional Linux profiles | Hardware-freedom and compatibility profiles; exact firmware requirements unknown |
| Graphics | Kernel DRM/amdgpu + Mesa | Strong upstream path for Cezanne; actual rendering/acceleration not tested |
| Desktop | X11-first: X.Org baseline; XLibre experiment; Gershwin and Guile-WM/WM-NG separate tracks | Architecture/research, not a deployed session |
| Wayland | Secondary/experimental; dwl-guile research, Sway comparison/recovery, Niri/Noctalia historical comparator | Not current default |
| Storage | Btrfs research direction plus independent backup; ext4 comparator | No selected on-disk layout or restore evidence |
| Development | Emacs, Org, Magit, Eglot, Geiser; Guile/Scheme, C, Python as workload requires | Candidate workbench; host installation unknown |
| Networking | NetworkManager/Guix networking, iproute2, nftables, OpenSSH | Requirements and candidates; exact topology not implemented |
| Operations | Backup, restore, monitoring, logs, updates and incident procedures | Runbook proposals; no live operational evidence |

Nix/NixOS remains an alternative reproducibility and declarative-system comparator, not a replacement for the Guix reference decision. Niri + Noctalia v5 is preserved as historical Wayland research; it does not supersede the current X11-first desktop policy.

## 1. Scope and method

This audit covers WARENA's first foundational dependency chain:

`hardware → firmware → boot → kernel → drivers → storage → services → network/security → display/session → development → operations`

For every item, record:

1. **Pursuit:** why WARENA needs it.
2. **Activity:** what engineering work is performed.
3. **Capability:** what the system must do.
4. **Tool candidate:** an existing implementation.
5. **Adoption decision:** core, conditional, specialist, research, deferred or rejected.
6. **Evidence:** upstream source, package status, exact revision, host observation, test output.
7. **Risk and recovery:** failure modes, rollback and replacement path.

Do not infer an implementation from a package definition, a successful build from an upstream release, or host operation from a configuration file.

## 2. Reference hardware inventory

### 2.1 Family-level facts versus unit-level unknowns

HP's official EliteBook 835 G8 data sheet lists several CPU and wireless configurations. It documents the Ryzen 5 PRO 5650U option, integrated Radeon graphics, two SODIMM slots and up to 64 GB DDR4-3200, M.2 storage variants, and several possible Wi-Fi/Bluetooth modules. The actual device must be identified by PCI/USB IDs and product number rather than inferred from the model name.

| Component | Family-level evidence | Exact target-unit status | Required evidence |
|---|---|---|---|
| Product identity | EliteBook 835 G8 family | UNKNOWN | Product number/SKU; redact serial |
| CPU | Ryzen 5 PRO 5650U option; 6C/12T | Reference target; verify | `lscpu`, DMI |
| Microcode | AMD platform | UNKNOWN | kernel log, microcode package and version |
| RAM | 2 SODIMM; up to 64 GB DDR4-3200 family specification | UNKNOWN | DMI memory records; module part numbers |
| NVMe | M.2 NVMe variants documented | UNKNOWN | model, capacity, firmware, SMART/health |
| Graphics | Integrated AMD Radeon; Cezanne family | Expected from CPU, verify PCI ID | `lspci -nnk`, kernel driver, Mesa renderer |
| Wireless | RTL8822CE / Intel AX200 / Qualcomm WCN6856 / MediaTek MT7921 variants listed | UNKNOWN | PCI IDs and bound driver |
| Bluetooth | Combo-module variants | UNKNOWN | USB ID, firmware, rfkill, pairing test |
| Display | 13.3-inch FHD options with different brightness, gamut, touch/privacy variants | UNKNOWN | SKU, EDID, physical test |
| Audio | Bang & Olufsen-branded speakers and multi-array microphones on family spec | UNKNOWN | codec, ALSA/PipeWire device enumeration |
| Camera | Configuration-dependent | UNKNOWN | USB enumeration and privacy shutter |
| Ports | USB-C with DP Alt Mode, USB-A, HDMI 2.0, audio | Family spec | Test every port and display path |
| Battery | 53 Wh family option | UNKNOWN | cycle count, capacity, wear, suspend drain |
| Firmware | UEFI platform | UNKNOWN | BIOS version/date, Secure Boot, TPM, update path |
| Dock/ethernet | Optional dock/USB adapter path | UNKNOWN | exact dock and NIC chipset |

**Do not publish** serial numbers, asset tags, UUIDs, MAC addresses, recovery keys, WWAN identifiers or customer data. Public audit records should use a safe machine alias and redact identifiers.

### 2.2 Read-only inventory protocol

Run these from the currently working operating system. They are inspection commands; do not add write flags or run firmware updates during this phase.

```sh
uname -a
cat /etc/os-release
lscpu
lsmem
lsblk -o NAME,SIZE,MODEL,TRAN,FSTYPE,MOUNTPOINTS
lspci -nnk
lsusb
rfkill list
ip -br link
ip -br address
findmnt
free -h
```

Where available, collect privately and redact before sharing:

```sh
sudo dmidecode -t system -t bios -t memory
mokutil --sb-state
fwupdmgr get-devices
upower -d
```

For graphics and power:

```sh
lspci -nnk | grep -A4 -Ei 'VGA|Display|3D'
glxinfo -B
cat /sys/devices/system/cpu/amd_pstate/status 2>/dev/null
grep . /sys/devices/system/cpu/cpu0/cpufreq/scaling_driver 2>/dev/null
dmesg --level=err,warn
```

Some commands may be unavailable or require packages not installed. Record NOT AVAILABLE rather than installing tools during the read-only audit. Redact serials, UUIDs, MAC addresses, usernames, hostnames and network details before adding logs to Git.

### 2.3 Hardware acceptance requirements

- CPU: sustained compile and representative workloads; record temperature, frequency behaviour, throttling and crashes.
- Memory: memory test across a meaningful duration; record module population and errors.
- NVMe: device health, firmware, temperature and I/O error review; no destructive benchmark.
- Graphics: native rendering, video decode, external display, suspend/resume and repeated kernel/GPU error review.
- Wireless: exact module and firmware provenance; connect/reconnect and suspend/resume.
- Bluetooth: pairing, reconnection, audio/input peripheral test if present.
- Audio: input/output, microphone, mute controls, device switching and latency for creative workloads.
- Ports: USB-A, USB-C data/charging/DisplayPort, HDMI, audio and dock paths.
- Power: idle, ordinary work and sustained workload; battery drain and suspend behaviour.
- Firmware: current BIOS, Secure Boot, TPM and update availability; no update without a separate approval and recovery plan.

## 3. Firmware, freedom and boot

### 3.1 Two explicit qualification profiles

**Profile L — Libre-first**
- Linux-Libre and free software as the default evaluation.
- Inventory every device that requires nonfree firmware.
- Record unavailable or degraded functions honestly.
- Do not imply full laptop functionality if a radio or other device cannot operate without excluded firmware.

**Profile C — Compatibility exception**
- Conventional Linux kernel and explicitly scoped firmware where required for a named device.
- Record exact firmware package, source, version, licence and device ID.
- Keep the exception visible in the machine profile and software bill of materials.
- Do not silently merge Profile C into Profile L.

The Nonguix documentation describes Guix System configuration using a conventional Linux kernel and firmware packages for devices requiring them. This is an option for a documented compatibility profile, not automatic permission to introduce nonfree components.

### 3.2 Firmware lifecycle

Required capability: inspect firmware versions, identify vendor-supported updates, verify authenticity, apply updates safely and preserve a recovery path.

Candidates:
- HP's model-specific firmware and security advisories.
- fwupd and LVFS where the exact device is supported.
- Vendor UEFI update workflow as a fallback when no LVFS release is available.

Required procedure:
1. Identify exact SKU and installed BIOS revision.
2. Check current HP advisory and supported update path.
3. Check `fwupdmgr get-devices` and `fwupdmgr get-updates` where fwupd is available.
4. Verify source, signature and applicability.
5. Confirm AC power, battery state and recovery procedure.
6. Obtain explicit operator approval.
7. Apply update and record resulting version and tests.

**No firmware update is part of this audit.** Secure Boot state, TPM configuration and BIOS settings must not be changed merely to simplify a driver experiment.

## 4. Kernel, CPU, graphics and device drivers

### 4.1 CPU and microcode

Ryzen 5 PRO 5650U belongs to AMD's Cezanne/Ryzen 5000 mobile family. The Linux kernel documents Cezanne among platforms with AMD P-State support, but actual operation depends on the processor, ACPI/firmware exposure and kernel. Verify the active scaling driver at runtime; do not assume `amd-pstate` is active because the CPU family is eligible.

Required capabilities:
- correct CPU identification and microcode;
- stable scheduling and frequency control;
- predictable suspend/resume;
- observable power and thermal behaviour;
- no unverified manual SMU or voltage controls.

Candidates: Linux CPUFreq/amd-pstate, schedutil, platform profiles and standard thermal interfaces. Any tuning utility is a later specialist experiment, not part of the base system.

### 4.2 Graphics

The kernel's AMD hardware table maps Ryzen 5000/Cezanne to the Green Sardine/Cezanne family and documents the associated display, graphics and video blocks. The expected native path is:
- kernel DRM/KMS and `amdgpu`;
- Mesa userspace drivers;
- Vulkan/OpenGL only where the exact Mesa stack supports the workload;
- VA-API/video acceleration qualification where needed.

Separate these claims:
- kernel driver binds;
- modesetting works;
- OpenGL/Vulkan renderer works;
- video decode/encode works;
- external displays work;
- compositing works;
- a specific creative or IKAI workload meets its performance target.

Do not infer ROCm or GPU inference support from the presence of AMD Radeon graphics. Start with CPU-based inference only if a defined workload justifies it; benchmark memory, thermals and throughput first.

### 4.3 Wireless and peripheral firmware

Wireless compatibility is the largest obvious configuration variable in this laptop family. The same EliteBook model can contain different wireless modules. For each installed module, map:
- PCI/USB ID;
- kernel driver;
- firmware filename/package;
- firmware licence and source;
- Guix/Linux-Libre behaviour;
- conventional Linux behaviour;
- suspend/reconnect stability.

Do not select a firmware package until the device ID is known.

## 5. Storage, encryption and recovery

### 5.1 Required capabilities

- encrypted data at rest;
- clear separation of system configuration, mutable state, user data and secrets;
- filesystem health and capacity monitoring;
- reproducible system generations;
- independent backup and verified restore;
- documented recovery when the primary OS or internal disk fails.

### 5.2 Filesystem candidates

| Candidate | Role | Strengths | Qualification / caution |
|---|---|---|---|
| Btrfs | Preferred research candidate | Subvolumes, checksums, snapshots, compression | Snapshot design, maintenance, boot integration and restore must be tested |
| ext4 | Conservative comparator | Mature, simple recovery and broad support | No native copy-on-write snapshots |
| LUKS/dm-crypt | Encryption layer where selected | Established block-device encryption | Key recovery, boot integration and performance must be tested |
| Guix generations | System configuration rollback | Reverts system profile/configuration generations | Does not restore user data or repair a failed disk |
| Restic | Backup candidate | Encrypted, deduplicated backup workflow | Must test repository integrity and representative restore |
| BorgBackup / Kopia | Backup comparators | Alternative backup models | Select only after workload and recovery comparison |

**Snapshot ≠ backup.** A snapshot on the same physical disk is not independent protection. A Guix generation rollback is not a user-data restore. A successful backup command is not proof of recovery.

### 5.3 Storage decision gate

Do not partition or reformat until:
- exact disk and current partition map are known;
- encryption and boot arrangement are documented;
- independent backup is complete;
- representative restore is verified;
- bootable recovery media is tested;
- the operator explicitly approves the installation plan.

No destructive partitioning commands are included in this audit.

## 6. GNU/Linux and Guix foundation

### 6.1 System architecture

Preferred reference:
- GNU Guix System;
- GNU Shepherd for system service supervision;
- Guix Home for user services and environment;
- RDE as a configuration layer, pinned to a reviewed upstream commit;
- declarative machine profiles in WARENA;
- source/channel revisions and package inputs recorded;
- generations and rollback tested;
- compatibility environments retained where they reduce upstream debugging friction.

Guix is the reference foundation, not a claim that every application must be written in Guile or that every package exists in Guix. A package definition is only one stage in the evidence chain: source exists → package definition exists → evaluation succeeds → build succeeds → substitute is available → installation succeeds → runtime works → recovery works.

### 6.2 Channel and configuration controls

Every experiment must record:
- Guix version and system target;
- channel URLs, branch names, commits and introduction fingerprints;
- RDE source and exact commit;
- package manifest and configuration commit;
- kernel and firmware profile;
- build inputs, hashes and substitute provenance;
- system generation;
- test host alias and date;
- known deviations and manual state.

Do not invent a compatible lock from unrelated channel snapshots. Keep credentials, private keys, model weights, caches and mutable user state out of public source repositories.

### 6.3 Service architecture

Shepherd is the system-service supervisor. Do not assume that system services alone solve graphical user-session lifecycle. Separately qualify:
- login/session start and termination;
- D-Bus session and service activation;
- audio and multimedia session services;
- display manager / greeter / session selection;
- user-level background services;
- network and power controls;
- crash recovery and logout cleanup.

System service definitions and Guix Home user services need distinct ownership and test cases.

## 7. Desktop and graphical environment

The current WARENA policy is X11-first and native-first. The earlier Niri + Noctalia v5 recommendation is historical research and must not be used as the default architecture.

| Track | Components | Current role | Required proof |
|---|---|---|---|
| X11 baseline | X.Org + matching driver/Mesa stack | Initial compatibility control | Build, login, display, input, apps, recovery |
| X11 alternative | XLibre + matching driver stack | Parallel compatibility experiment | Same workload and exact matched components |
| Native desktop | Gershwin / GNUstep / Objective-C | First-class packaging and integration target; prototype | Dependency graph, ABI, session lifecycle, accessibility, apps |
| Programmable WM | Guile-WM and WM-NG | Separate research tracks; not conflated | Source audit, Guile compatibility, control/recovery, security |
| Wayland research | dwl-guile | Experimental Scheme-native track | wlroots pin, package build, session and recovery |
| Wayland comparator | Sway | Comparison/recovery baseline | Session and app interoperability |
| Historical candidate | Niri + Noctalia | Historical comparison only | Reopen only through a new decision record |

Do not unify X11 and Wayland under a fictitious shared compositor API. Shared policy may cover keyboard intent, display profiles, launch and recovery where interfaces genuinely overlap.

## 8. Development and engineering toolchain

### 8.1 Core environment

| Capability | Preferred candidate | Alternatives / conditions | Status |
|---|---|---|---|
| Editing and knowledge work | GNU Emacs, Org-mode, Dired | Other editor only for a defined need | RETAINED direction |
| Git and review | Git + Magit | CLI Git always remains usable | RETAINED |
| Guile development | Guile, Geiser | Guile REPL and tests | RETAINED direction |
| Language integration | Eglot / LSP | Per-language server | CONDITIONAL |
| C toolchain | GCC, binutils, make; C23 where supported | Clang/LLVM for specific upstream compatibility | RETAINED / CONDITIONAL |
| Systems scripting | Guile/Scheme and POSIX shell | Python for analysis and data workflows | RETAINED direction |
| Rust | Cargo/rustc where bounded workload needs it | Not a default dependency | CONDITIONAL |
| Build orchestration | Make; Meson/Ninja where upstream uses it | Preserve upstream build systems | RETAINED / CONDITIONAL |
| Debugging | GDB, strace, perf, valgrind where supported | Tool support varies by kernel | PROPOSED |
| Profiling | perf, sysstat, hyperfine | Benchmark methodology before tool sprawl | PROPOSED |
| Documentation | Org, Markdown, Pandoc | AsciiDoc for relevant projects | RETAINED |
| Reproducible builds | Guix derivations, pinned source, hashes | Nix as comparator | RETAINED / RESEARCH |

Do not introduce a second language or framework for a capability already well served by the preferred stack without recording the reason and the cost.

### 8.2 Developer workload qualification

Representative tests:
- rebuild a small C utility from pinned sources;
- build a Guile module and run its test suite;
- create and reproduce an Emacs/Guix Home profile;
- build a representative upstream X11 application;
- package one independent native component;
- rebuild with network disabled after all required sources and substitutes have been cached;
- compare a Guix environment with a pinned Nix development shell only where that comparison answers a concrete question.

## 9. Networking and security foundation

### 9.1 Networking capabilities

| Capability | Candidate | Adoption boundary |
|---|---|---|
| Interface and route inspection | iproute2 | Core diagnostic baseline |
| Wireless management | Guix-supported NetworkManager or explicitly configured alternatives | Select one primary manager; avoid competing managers |
| DNS | system resolver / local caching resolver if justified | Document trust and fallback |
| Firewall | nftables | Core policy candidate; rules must be reviewed and tested |
| Packet inspection | tcpdump, Wireshark | Specialist diagnostics |
| Network analysis | Zeek | Specialist environment only when traffic volume and purpose justify it |
| VPN | WireGuard; OpenVPN where interoperability requires | Threat model and key lifecycle first |
| Remote administration | OpenSSH | Key-only, least privilege, explicit exposure |
| Network simulation | network namespaces, veth, tc/netem; CORE or Mininet as workload demands | Research and lab capability |
| Monitoring | Netdata, Prometheus, Zabbix | Choose based on local footprint and actual monitoring scope |

Network design must include DNS, DHCP, addressing, routing, firewall zones, service exposure, identity, certificates, remote access, logs and outage recovery. Do not expose a service to the public internet merely because it can be self-hosted.

### 9.2 Security requirements

- threat model each host and service;
- use least privilege and explicit administrative boundaries;
- encrypt disks and backups where appropriate;
- separate secrets from configuration repositories;
- patch and vulnerability response process;
- verify package/source provenance;
- review licences and SBOMs for distributed artefacts;
- secure boot and firmware state recorded, not casually changed;
- firewall defaults deny unsolicited inbound access unless a service requires it;
- incident and credential-revocation runbooks;
- no autonomous root, firmware, bootloader, payment, merge or deployment authority.

Candidate tools are not a security architecture. Security is the set of enforced controls and verified operational practices.

## 10. Power, thermal and maintenance

Power and thermals are first-class capabilities on a mobile workstation, not cosmetic tuning.

Measure:
- idle and ordinary-use power;
- sustained CPU compilation;
- graphics/video workload;
- battery discharge and charging behaviour;
- suspend drain and wake reliability;
- fan and temperature response;
- performance on AC and battery;
- performance after thermal saturation.

Use kernel-supported power management first. Consider `amd-pstate` only if the active driver and firmware expose it. Avoid undocumented SMU writes, voltage changes or third-party tuning daemons in the base profile. Keep any thermal tuning in a separate reversible experiment with before/after evidence.

## 11. Monitoring, backup, updates and operations

Required capabilities:
- system and service logs;
- hardware health and SMART/NVMe status;
- temperature, battery, storage and memory observability;
- security updates and firmware review;
- independent backup and periodic restore exercise;
- incident, recovery and retirement procedures.

Candidates:
- journald or Guix/Shepherd-compatible log collection according to selected service stack;
- smartmontools / nvme-cli for storage inspection;
- lm_sensors where sensor support is available;
- sysstat and Netdata for lightweight observation;
- Restic as backup candidate;
- Git for configuration and audit history.

No monitoring dashboard or backup brand is a substitute for alert ownership, retention policy, restoration evidence and an incident process.

## 12. Adoption register — WARENA foundation tranche

Status meanings: RETAINED = existing or established choice; ADOPTED = approved for a bounded workload; CONDITIONAL = use only when a stated need exists; PROPOSED = recommended but not qualified; RESEARCH = compare or investigate; DEFERRED = not presently required; UNKNOWN = insufficient evidence. These labels do not mean installed or deployed.

| ID | Capability / candidate | Decision | Reason / gate |
|---|---|---|---|
| CAP-WAR-001 | GNU/Linux systems engineering | RETAINED | Core pursuit |
| TOOL-WAR-001 | GNU Guix System | ADOPTED as reference foundation | Gate A hardware, reproducibility and rollback pending |
| TOOL-WAR-002 | Guix Home + RDE | RESEARCH / configuration layer | Pin coherent inputs and test user services |
| TOOL-WAR-003 | GNU Shepherd | ADOPTED within Guix system model | Test system/user-session service boundaries |
| TOOL-WAR-004 | Linux-Libre | RESEARCH / Profile L | Inventory hardware freedom and device gaps |
| TOOL-WAR-005 | Conventional Linux + explicit firmware | CONDITIONAL / Profile C | Exact device requirement and licence record |
| TOOL-WAR-006 | Kernel amdgpu + Mesa | PROPOSED baseline | Cezanne path; actual renderer and workload tests required |
| TOOL-WAR-007 | amd-pstate | CONDITIONAL | Confirm ACPI/firmware support and active driver |
| TOOL-WAR-008 | Btrfs | RESEARCH preferred filesystem | Compare with ext4; test boot, maintenance and restore |
| TOOL-WAR-009 | LUKS/dm-crypt | PROPOSED by use | Key recovery and boot integration test |
| TOOL-WAR-010 | Restic | PROPOSED backup tool | Independent target and representative restore test |
| TOOL-WAR-011 | X.Org | RESEARCH / compatibility baseline | Matched driver and application qualification |
| TOOL-WAR-012 | XLibre | RESEARCH | Separate server/driver compatibility experiment |
| TOOL-WAR-013 | Gershwin / GNUstep | RESEARCH / packaging target | Native desktop integration and session tests |
| TOOL-WAR-014 | Guile-WM / WM-NG | RESEARCH | Separate codebases and maturity records |
| TOOL-WAR-015 | dwl-guile | RESEARCH | Secondary Wayland experiment |
| TOOL-WAR-016 | Sway | RESEARCH comparator/recovery | Not the current default desktop |
| TOOL-WAR-017 | Niri + Noctalia | DEFERRED / historical comparator | Superseded by current X11-first policy |
| TOOL-WAR-018 | Nix/NixOS | RESEARCH comparator | No migration decision |
| TOOL-WAR-019 | Emacs + Org + Magit + Geiser | RETAINED direction | Human-controlled engineering workbench |
| TOOL-WAR-020 | Guile/Scheme | RETAINED direction | Bounded programmable system layer |
| TOOL-WAR-021 | C / GCC / Make | RETAINED direction | Native systems work |
| TOOL-WAR-022 | Python | CONDITIONAL | Analysis, data and specialist tooling |
| TOOL-WAR-023 | Rust | CONDITIONAL | Use where a bounded subsystem justifies it |
| TOOL-WAR-024 | iproute2 | PROPOSED core diagnostic | Network inspection |
| TOOL-WAR-025 | nftables | PROPOSED security baseline | Reviewed host/network policy |
| TOOL-WAR-026 | OpenSSH | CONDITIONAL | Only for a defined remote-admin requirement |
| TOOL-WAR-027 | tcpdump / Wireshark | PROPOSED specialist diagnostics | Network troubleshooting |
| TOOL-WAR-028 | Network namespaces / tc-netem | RESEARCH | Isolated network simulation |
| TOOL-WAR-029 | fwupd / LVFS | CONDITIONAL | Exact device and vendor capsule support |
| TOOL-WAR-030 | smartmontools / nvme-cli | PROPOSED diagnostics | Disk health and lifecycle |
| TOOL-WAR-031 | Restic restore process | REQUIRED CAPABILITY | Tool selection alone is not a recovery result |

## 13. Experiment and decision register

| ID | Experiment | Acceptance evidence | Gate |
|---|---|---|---|
| EXP-WAR-001 | Read-only exact hardware inventory | Redacted DMI, PCI/USB IDs, storage, firmware and OS record | A-01 |
| EXP-WAR-002 | Independent backup and sample restore | Tool/version, backup ID, integrity and restored file validation | A-02/A-09 |
| EXP-WAR-003 | Recovery media boot | Recovery environment boots without modifying internal disk | A-03 |
| EXP-WAR-004 | Linux-Libre device matrix | Each component works or is explicitly documented unavailable | A-05 |
| EXP-WAR-005 | Conventional Linux compatibility profile | Device-specific firmware and licence evidence; functional results | A-05 |
| EXP-WAR-006 | Guix installer provenance | Image version, URL, signature/checksum and configuration | A-04 |
| EXP-WAR-007 | Guix configuration build | Pinned channels and successful reproducible build record | A-06/A-07 |
| EXP-WAR-008 | Hardware acceptance suite | CPU, GPU, Wi-Fi, BT, audio, USB, display, suspend, battery logs | A-05 |
| EXP-WAR-009 | Guix generation rollback | Deliberate harmless config change and successful rollback | A-08 |
| EXP-WAR-010 | Independent data recovery | Restore separate from generation rollback | A-09 |
| EXP-WAR-011 | X.Org baseline session | Login, apps, graphics, input, accessibility, logout/recovery | Desktop gate |
| EXP-WAR-012 | XLibre comparison | Same workload, kernel, Mesa and hardware; differences recorded | Desktop gate |
| EXP-WAR-013 | Network isolation and firewall | Test traffic matrix, expected deny/allow and logs | Security gate |
| EXP-WAR-014 | Offline rebuild | Rebuild with WAN disconnected from recorded local sources/cache | Reproducibility gate |

All experiments begin NOT RUN. A missing result is NOT TESTED, never PASS.

## 14. Risk register

| ID | Risk | Impact | Mitigation |
|---|---|---|---|
| RSK-WAR-001 | Wireless module differs from assumed SKU | Installer or runtime networking failure | PCI ID inventory before image selection |
| RSK-WAR-002 | Required firmware absent from Linux-Libre profile | Partial hardware functionality | Separate Profile L and Profile C |
| RSK-WAR-003 | Firmware update path unavailable or unsafe | Boot/platform recovery risk | Verify vendor path and approve separately |
| RSK-WAR-004 | Existing data not independently recoverable | Irreversible loss | Backup + sample restore + recovery media before disk work |
| RSK-WAR-005 | Custom desktop integration expands scope | Delayed usable system | Qualify minimal Guix foundation before desktop packages |
| RSK-WAR-006 | RDE/channel incompatibility | Broken or non-reproducible configuration | Pin and build a coherent source set |
| RSK-WAR-007 | Build substitutes unavailable offline | Installation/rebuild stalls | Closure inventory and cache preparation |
| RSK-WAR-008 | Thermal tuning damages stability | Battery, performance or hardware risk | Standard kernel controls first; no undocumented SMU writes |
| RSK-WAR-009 | Monitoring mistaken for operational assurance | Undetected failure | Ownership, alerts and restore drills |
| RSK-WAR-010 | Public docs expose private hardware identifiers | Privacy/security leakage | Redaction and private evidence storage |

## 15. Execution order

1. **A0 — inventory only:** collect exact machine and OS state; no mutation.
2. **A1 — recovery readiness:** independent backup, restore sample and recovery media.
3. **A2 — profile selection:** choose Profile L or Profile C based on the actual hardware and freedom policy.
4. **A3 — Guix installation design review:** exact disk map, installer provenance, config and recovery plan.
5. **A4 — separate approval checkpoint:** no install or disk operation until the owner approves the reviewed plan.
6. **A5 — minimal Guix foundation:** no desktop experiments or agent services.
7. **A6 — reproducibility and rollback:** prove build, generation rollback and independent data restore.
8. **B1 — networking/security and operations:** add only after the base system is stable.
9. **B2 — desktop qualification:** X.Org baseline first; XLibre/Gershwin/Guile-WM in separate experiments.
10. **B3 — development and specialist environments:** add representative workloads, then GENJE/IKAI/FELOH requirements.

## 16. Upstream and evidence references

- HP, [EliteBook 835 G8 official data sheet](https://h20195.www2.hp.com/v2/getpdf.aspx/4aa7-9683enuc.pdf) — model-family CPU, memory, storage, graphics, display, port and wireless options.
- HP, [EliteBook 835 G8 maintenance and service guide](https://h10032.www1.hp.com/ctg/Manual/c07067670.pdf) — machine-family service information; verify exact SKU.
- GNU Guix, [System manual](https://guix.gnu.org/manual/en/html_node/System-Configuration.html) — system declarations and configuration.
- Nonguix, [nonfree firmware and driver guidance](https://github.com/nonguix/nonguix/blob/master/README.org) — explicit conventional Linux/firmware configuration.
- Linux kernel, [AMD P-State documentation](https://docs.kernel.org/admin-guide/pm/amd-pstate.html) — CPPC, Cezanne support and runtime driver behaviour.
- Linux kernel / DRM, [AMD hardware component table](https://dri.freedesktop.org/docs/drm/gpu/amdgpu/amd-hardware-list-info.html) — Ryzen 5000/Cezanne graphics-family mapping.
- fwupd, [documentation](https://fwupd.org/) and LVFS [device catalogue](https://fwupd.org/lvfs/devicelist) — firmware-update capability; device support must be checked.
- WARENA, [Technology Constitution](TECHNOLOGY-CONSTITUTION-2026-11-17.md), [Gate A plan](WARENA-COMPUTE-GATE-A-GUIX-FOUNDATION-QUALIFICATION-PLAN-2026-12-02.md), [Malleable Computer dossier](WARENA-COMPUTE-MALLEABLE-COMPUTER-TECHNICAL-RESEARCH-AND-IMPLEMENTATION-PLAN-2026-11-30.md), [Research Update](WARENA-COMPUTE-RESEARCH-UPDATE-2026-11-30.md).

## 17. Change control and next tranche

This audit consolidates and extends existing WARENA policy; it does not supersede the Technology Constitution, 30 November architecture reconciliation or 2 December Gate A plan. Where an older candidate document conflicts with current policy, the dated current policy takes precedence. Preserve historical research as history.

**Next WARENA tranche:** execute the read-only inventory protocol and reconcile its redacted results with the hardware matrix. Only then can the audit select a precise firmware profile, storage plan, installer image and hardware test matrix. No machine changes are authorized by this document.
