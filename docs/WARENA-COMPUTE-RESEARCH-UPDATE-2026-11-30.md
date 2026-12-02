# WARENA COMPUTE — Research Update and Architecture Reconciliation

**Research update:** 30 November 2026  
**Parent dossier:** [The Malleable Computer — Technical Research & Implementation Plan](WARENA-COMPUTE-MALLEABLE-COMPUTER-TECHNICAL-RESEARCH-AND-IMPLEMENTATION-PLAN-2026-11-30.md)  
**Status:** RESEARCH / ARCHITECTURE RECONCILIATION — NOT A BUILD, INSTALLATION OR DEPLOYMENT REPORT

## 1. Purpose and decision

This update reconciles the Malleable Computer dossier with WARENA's existing X11-first desktop policy, workstation research, technology constitution and upstream project state inspected on 30 November 2026.

The governing thesis remains:

> **WE CAN FIX EVERYTHING. WITHOUT RECREATING EVERYTHING.**

WARENA should integrate proven libre technologies, contribute upstream where possible, and create new components only where a demonstrated gap remains. Human authority, local control, reproducibility, source provenance and recovery are architectural requirements.

This is an update to the existing dossier, not a competing architecture. It does not claim that a Guix installation, GNUstep/Gershwin build, X server benchmark, hardware qualification, sandbox penetration test or deployment has occurred.

## 2. Executive decision register

| ID | Area | Current WARENA decision | Evidence state |
|---|---|---|---|
| G1 | GNU Guix | Adopt as reference system foundation; retain compatibility environments | Architecture decision; target-host qualification pending |
| G2 | GNUstep / Gershwin | First-class Guix packaging and integration target; prototype, not default desktop | Upstream project exists; WARENA Guix integration unverified |
| G3 | Guile-WM | Experimental / research only; not production default | Upstream maintenance and modern Guile compatibility require audit |
| G4 | X.Org / XLibre | X.Org remains control baseline; XLibre is a parallel candidate | Upstream activity exists; WARENA comparative tests absent |
| G5 | Human-governed agents | Develop a constrained control plane with independent human authorization | Architecture proposal; adversarial qualification pending |
| H1 | HP EliteBook 835 G8 | Reference hardware only | Exact SKU, device IDs and host state remain unknown |
| M1 | Multimedia | PipeWire/WirePlumber are preferred integration candidates | Workload and hardware qualification pending |
| R1 | Storage and recovery | Btrfs plus independent backup is the reference research direction | No restore or rollback test claimed |
| P1 | Provenance | Git, source pinning, hashes, licence review and verifiable build records | Required policy; implementation evidence varies |

### Decision interpretation

**G1 — Guix is adopted as the WARENA reference foundation, not declared the only supported host.** Preserve Debian/Arch or other upstream-compatible environments where they reduce packaging and debugging risk. A Guix package existing upstream is not evidence that it is installed or works on the reference laptop.

**G2 — Gershwin is a serious desktop packaging target, not an assumed production desktop.** Preserve the native Objective-C/GNUstep architecture and upstream component boundaries. Its Guix packaging, login/session lifecycle, accessibility, application compatibility and recovery all require demonstration.

**G3 — Guile-WM is experimental.** Do not conflate upstream mwitmer/guile-wm with WARENA's separate WM-NG research. WM-NG is a distinct proposed native C/XCB window-management core with Guile policy/configuration; it must retain its own evidence and maturity record. Neither track becomes a default session by documentation alone.

**G4 — X.Org remains the control configuration.** XLibre is an actively developed alternative, but a release candidate or upstream commit is not equivalent to WARENA compatibility, security or performance qualification.

**G5 — an agent may propose and construct a change but cannot authorize its own deployment.** No unrestricted root, self-escalation, unattended firmware/bootloader modification or unreviewed security-policy change.

## 3. Upstream status snapshot — 30 November 2026

This snapshot distinguishes repository metadata, pushed source history, releases and WARENA integration. It is not a substitute for a full source-code audit.

| Project | Evidence inspected | Assessment for WARENA |
|---|---|---|
| GNU Guix | Official manual and Bordeaux build-farm resources | Mature declarative foundation; exact channel/package closure must be pinned for each experiment |
| Gershwin Desktop | gershwin-desktop/gershwin-desktop repository metadata, commit history and release list | Upstream project active; repository metadata showed an update on 30 Nov and latest pushed activity on 22 Nov. Distribution release tags exist, but no Guix support is established |
| Guile-WM | mwitmer/guile-wm repository metadata, releases and push metadata | No formal GitHub releases returned; repository API reports last push on 8 July 2019. A metadata update timestamp is not evidence of recent source activity |
| XLibre | X11Libre/xserver releases and commit history | xlibre-xserver-25.2.4-rc1 published on 20 Nov 2026; commits were present on 30 Nov. This is active upstream development and a release-candidate state, not WARENA qualification |
| X.Org | Official security information | Retain as compatibility/security control baseline; do not describe it as abandoned |
| Bubblewrap | Upstream project and security guidance | Useful sandbox construction tool; not a complete policy or security boundary by itself |
| PipeWire | Official project documentation | Appropriate shared multimedia graph candidate; session-manager and device integration still require tests |

### Evidence interpretation

- Repository updated may reflect issue, metadata or other activity; inspect commit/push history before describing source maintenance.
- Release candidate must remain labelled as such; do not silently promote it to a stable release.
- Upstream support does not establish Guix packaging, successful builds, ABI compatibility, hardware operation or WARENA deployment.
- Feature claims such as TearFree, namespace isolation or driver support require independent functional and security tests before being treated as WARENA findings.
- Package counts are volatile and are not a useful substitute for workload-specific dependency coverage.

## 4. Reference system architecture

The architecture remains X11-first and native-first, consistent with the WARENA Technology Constitution.

| Layer | Reference candidate | Boundary / qualification |
|---|---|---|
| Hardware | HP EliteBook 835 G8, Ryzen 5 PRO 5650U | Reference target; exact machine inventory required |
| Firmware / boot | UEFI; bootloader and firmware configuration under human control | No unattended firmware or bootloader changes |
| Kernel | Linux and Linux-Libre qualification tracks | Record exact kernel, firmware and driver differences |
| System | GNU Guix System | Preferred reference foundation; reproducible install and rollback gate |
| Services | GNU Shepherd | System services and graphical user-session services must be tested separately |
| Display | X.Org baseline; XLibre candidate | Same hardware, kernel, Mesa and workload for comparison |
| Desktop | Gershwin / GNUstep | Packaging prototype; not a hard OS dependency |
| Window management | Gershwin WM; separate Guile-WM and WM-NG research tracks | No default session until capability and recovery tests pass |
| Graphics | Mesa, DRM/KMS, AMDGPU | Graphics support does not imply ROCm compute support |
| Multimedia | PipeWire and WirePlumber | Validate audio, MIDI, video, device permissions and latency |
| Application / development | GNUstep, Emacs, Guile, C and other justified native toolchains | Polyglot; no forced Scheme rewrite of unrelated software |
| Isolation | Bubblewrap, namespaces, seccomp; evaluate Landlock | Explicit policy, resource limits and host-resource mediation required |
| Virtualisation | QEMU/KVM | Isolated integration and recovery testing |
| Provenance | Git, pinned sources, hashes, licence records and attestations where appropriate | Source provenance and build provenance are separate |
| Recovery | Guix generations, Btrfs snapshots and independent backups | Snapshots are not backups; restore must be demonstrated |

### Architecture rule

Guix may be the foundation without requiring every application or desktop component to be written in Guile. Gershwin may be packaged for Guix without becoming Guix-native. The display server, window manager, desktop environment, session manager and operating system are separate components with separate qualification gates.

## 5. Reference hardware and firmware qualification

The HP EliteBook 835 G8 / Ryzen 5 PRO 5650U remains the nominated reference platform. The exact product number, memory population, NVMe model, Wi-Fi/Bluetooth device, BIOS version, TPM state, battery condition and installed operating system have not been supplied as machine evidence.

### Required inventory

Record, with private identifiers and serial numbers redacted:

- lspci -nnk — PCI devices and bound drivers.
- lsusb — USB devices.
- dmidecode — platform and memory information.
- lsblk -o NAME,SIZE,MODEL,FSTYPE — storage inventory.
- rfkill list — wireless radio state.
- firmware/driver messages from dmesg.
- fwupdmgr get-devices, where supported.
- BIOS/UEFI version, Secure Boot state and TPM availability.
- actual RAM modules, SSD health and battery condition.

Do not infer the wireless chipset from the laptop family name. HP offered multiple wireless configurations; the exact PCI ID determines the driver and firmware path.

### Two explicit qualification tracks

1. **Libre-first track:** Linux-Libre and supported free firmware/drivers; record devices that do not function and provide a wired or external alternative where practical.
2. **Hardware-compatibility track:** conventional Linux where a specific device requires nonfree firmware; document the exact component, firmware licence/source and functional consequence.

Do not silently mix the tracks or imply that Linux-Libre guarantees every device works without proprietary firmware.

### AMD graphics and inference

AMDGPU/Mesa qualification for desktop rendering is separate from ROCm support. Do not infer that the integrated Cezanne GPU is a supported ROCm inference device. Begin local-inference feasibility with CPU-based llama.cpp experiments if a real workload requires it; measure model size, quantisation, memory, thermal load and sustained throughput before selecting a backend. Local inference remains optional and is not a prerequisite for the control plane.

## 6. Desktop and display qualification

### Gershwin / GNUstep

Use upstream build orchestration as the starting point. Extract actual build scripts, dependency versions, compiler assumptions, Objective-C runtime/ABI requirements and component boundaries before writing Guix package recipes.

Proposed package boundaries include GNUstep Make, libobjc2, GNUstep Base/GUI/Back and individual Gershwin components. These are package work units, not assertions that identically named Guix packages already exist.

Required acceptance tests:

- pinned source revisions and verified hashes;
- network-isolated or network-free derivation builds;
- dependency closure and ABI compatibility;
- login, logout, restart and session recovery;
- X.Org baseline operation;
- graphics, input, fonts, clipboard and D-Bus;
- application launch and file associations;
- keyboard-only navigation and accessibility;
- representative GTK, Qt and GNUstep application interoperability;
- logs and reproducible failure reports.

### Guile-WM and WM-NG

The upstream Guile-WM repository has no formal releases in the inspected release endpoint and its API push timestamp indicates no source push since 2019-07-08. This supports experimental classification, not a claim that every feature is absent or that the project is abandoned.

Audit the actual code for Guile compatibility, Guile-XCB requirements, ICCCM/EWMH coverage, focus behaviour, XRandR, XInput2, multi-monitor handling, crash recovery and test automation.

Keep WM-NG distinct: it is a WARENA architecture proposal for native XCB ownership with Guile policy. Do not attribute WM-NG capabilities or maintenance to upstream Guile-WM.

### X.Org / XLibre comparative protocol

Run the same pinned workload against both servers:

- identical EliteBook, kernel, Mesa, firmware and display;
- cold and warm session startup;
- CPU/RAM at idle and under load;
- input-to-visible response and frame pacing;
- full-screen video, browser and representative desktop workloads;
- monitor hotplug and display reconfiguration;
- suspend/resume and long-session stability;
- application/driver compatibility;
- CVE remediation latency, source provenance and release verification.

Use repeated runs, retain raw logs and report median plus tail latency. A graphics microbenchmark alone is not a desktop performance result. Xnamespace or other client-isolation features require a separate threat-model and adversarial test; ordinary X11 client isolation must not be overstated.

## 7. Human-governed agent control plane

### Authority model

The human operator is the principal. The agent is a constrained collaborator. The deployment broker, not the agent, enforces the authorization decision.

| Capability | Default policy |
|---|---|
| Read approved documentation and explicitly scoped system state | Allow within scope |
| Edit an isolated workspace or Git worktree | Allow |
| Build and run tests in a sandbox | Allow within resource limits |
| Access external network | Deny by default; grant narrow, time-bounded access |
| Read secrets, private keys or customer data | Deny |
| Modify user configuration | Explicit approval |
| Install or activate system packages | Explicit approval |
| Modify services, kernel, boot or firewall | Strong, operation-specific approval |
| Firmware, partitioning, destructive storage or irreversible operations | Manual operator action |

The existing P0–P8 model can remain as a human-readable risk scale, but enforcement should use scoped capabilities rather than a simple ladder. An agent cannot promote itself by requesting a higher level.

### Defence in depth

- Bubblewrap for constructing process/filesystem/network namespaces; it is not a complete policy by itself.
- seccomp-BPF to restrict system calls where compatible.
- Landlock as an additional unprivileged access-control layer where supported.
- QEMU/KVM for higher-risk integration tests.
- Git branches/worktrees and reviewable patches.
- Guix derivations for isolated reproducible builds.
- A policy broker for approval, expiry, revocation and deployment scope.
- Protected audit records outside the agent's write authority.
- D-Bus proxies or narrowly scoped IPC; never expose the host session bus indiscriminately.
- Independent verification of the exact patch/hash approved by the human.

### Change lifecycle

1. Observe approved state.
2. Diagnose and state assumptions.
3. Propose a bounded patch and acceptance tests.
4. Build in an isolated workspace.
5. Run tests and independent checks.
6. Present diff, provenance, dependency changes, risks and rollback.
7. Obtain explicit human approval for the exact target and change.
8. Have the broker verify the approved patch identity.
9. Activate the change through the normal system mechanism.
10. Run health checks and preserve a tested recovery path.

No unattended root shell, self-escalation, silent dependency substitution, unreviewed security-policy modification or automatic firmware/bootloader operation is permitted.

## 8. Storage, recovery and reproducibility

Btrfs is the preferred filesystem research candidate for snapshots and send/receive. Restic is a candidate for independent backup. Neither is considered qualified until restore tests are recorded.

Required distinctions:

- Guix generation rollback restores system configuration/package state; it does not restore user data.
- Btrfs snapshots are local recovery aids; they are not independent backups.
- Restic repositories need separate credentials, integrity checks and restore exercises.
- Firmware and bootloader recovery require a separate procedure.
- A successful backup command is not proof of a successful restore.

Record recovery-point objective, recovery-time objective, encryption/key handling, off-device copies, filesystem scrub and SMART monitoring. Test a complete recovery to a separate target before describing the process as proven.

For reproducibility, record Guix channel revisions, source commits, hashes, build inputs, toolchain versions, build logs, output hashes, substitute provenance and independent verification results. Configuration reproducibility, build reproducibility and runtime reproducibility are distinct claims.

## 9. Multimedia and creative computing

PipeWire/WirePlumber should be evaluated as the shared Linux multimedia graph, not assumed to provide a complete studio by itself.

Candidate creative tools already represented in WARENA/GENJE research include Ardour, Pure Data, SuperCollider, Csound, Sonic Pi, LV2 plugins, JACK compatibility, OBS Studio, Blender and FFmpeg. TidalCycles/SuperDirt and related live-coding workflows require a separate compatibility and latency study.

The existing [GENJE Creative-Technology Reference Architecture](GENJE-CREATIVE-TECHNOLOGY-REFERENCE-ARCHITECTURE-2026-11-30.md) owns the creative-production pilot. This Malleable Computer update owns the operating-system, session, multimedia infrastructure and reproducibility boundaries. Do not duplicate its detailed audio-production plan.

Acceptance tests should include device enumeration, sample-rate changes, MIDI routing, buffer/latency measurements, offline operation, session save/reopen, recording integrity, export formats and backup/restore. Do not promise real-time performance without measured results under stated conditions.

## 10. Go / no-go gates

| Gate | No-go condition | Pass evidence |
|---|---|---|
| A — Foundation | No recoverable baseline | Clean Guix install/configuration, pinned channels, bootable rescue path and demonstrated rollback |
| B — Desktop | Incomplete session lifecycle or critical compatibility failure | Reproducible Gershwin build, login/logout, apps, graphics/input, accessibility and session recovery |
| C — Display | XLibre regressions or insufficient security/compatibility evidence | Same-hardware X.Org comparison, logs, compatibility matrix and security review |
| D — Agents | Agent can exceed scope or deploy unapproved content | Adversarial boundary tests, exact-change approval, broker enforcement, audit integrity and rollback |
| E — Storage | Backup exists but restore is untested | Successful independent restore and documented recovery timings |
| F — Multimedia | Audio/video claims lack measured conditions | Reproducible device, routing, latency, recording and offline tests |

No gate is passed by schedule, documentation completion or an upstream project's release announcement.

## 11. Revised implementation sequence

1. **Hardware inventory and recovery:** inspect the exact laptop, establish rescue media, storage health and independent backups.
2. **Guix foundation:** pin channels, produce a declarative baseline, install and demonstrate rollback before desktop work.
3. **Core graphics and services:** qualify kernel, AMDGPU/Mesa, X.Org, input, D-Bus, networking and PipeWire.
4. **GNUstep/Gershwin packaging:** reproduce upstream builds first, then package dependencies and components independently.
5. **Window-management research:** audit Guile-WM, retain WM-NG as a separate design track and compare mature X11 fallback options.
6. **XLibre:** build separately and execute the same benchmark/security protocol as X.Org.
7. **Agent control plane:** implement scoped capabilities and sandboxed build/test workflows before any privileged deployment integration.
8. **Creative and local-compute workloads:** add only the tools justified by measured use cases.
9. **Reference release:** publish pinned configuration, test evidence, known limitations, recovery instructions and upstream contribution opportunities.

The earlier 12-week plan remains a planning estimate only. The sequence above is dependency-driven; a failed gate pauses dependent work.

## 12. Primary references and source register

Sources below are upstream or standards references to re-check at the point of implementation. Repository metadata snapshots are dated 30 November 2026.

### GNU Guix
- https://guix.gnu.org/manual/
- https://bordeaux.guix.gnu.org/

### Gershwin / GNUstep
- https://github.com/gershwin-desktop/gershwin-desktop
- https://gershwin-desktop.github.io/docs/developer/architecture.html
- https://gershwin-desktop.github.io/docs/developer/building.html
- https://github.com/gnustep

### Guile-WM
- https://github.com/mwitmer/guile-wm
- https://github.com/mwitmer/guile-wm/releases

### X.Org / XLibre
- https://www.x.org/
- https://www.x.org/SecurityPage/
- https://github.com/X11Libre/xserver
- https://github.com/X11Libre/xserver/releases/tag/xlibre-xserver-25.2.4-rc1

### Isolation and provenance
- https://github.com/containers/bubblewrap
- https://docs.kernel.org/userspace-api/seccomp_filter.html
- https://docs.kernel.org/userspace-api/landlock.html
- https://www.qemu.org/docs/master/
- https://in-toto.io/
- https://sigstore.dev/

### Graphics, multimedia and storage
- https://docs.kernel.org/gpu/amdgpu/index.html
- https://pipewire.org/
- https://docs.pipewire.org/
- https://btrfs.readthedocs.io/
- https://restic.net/
- https://github.com/ggerganov/llama.cpp

### WARENA internal references
- [Technology Constitution](TECHNOLOGY-CONSTITUTION-2026-11-17.md)
- [Desktop Architecture](DESKTOP-ARCHITECTURE.md)
- [HP EliteBook 835 G8 Workstation](ELITEBOOK-835-G8-SOVEREIGN-WORKSTATION.md)
- [Stack Register](STACK-REGISTER.md)
- [GENJE Creative-Technology Reference Architecture](GENJE-CREATIVE-TECHNOLOGY-REFERENCE-ARCHITECTURE-2026-11-30.md)
- [Validation Discipline](VALIDATION.md)

## 13. Evidence limitations and current state

As of this update:

- No Guix installation or system generation on the reference laptop is evidenced here.
- The exact laptop SKU, PCI IDs, firmware, RAM, NVMe and battery state remain unknown.
- No WARENA Guix package build for GNUstep/Gershwin is demonstrated.
- Guile-WM has not been ported or tested against a current Guile environment.
- X.Org and XLibre have not been benchmarked on the reference laptop.
- No agent sandbox escape or privilege-boundary test has been completed.
- No independent Btrfs/Restic restore or complete system rollback is claimed.
- No multimedia latency or recording-integrity benchmark is claimed.

The next engineering action is Gate A: exact hardware inventory, a recoverable Guix baseline and a demonstrated rollback. Do not start by building the desktop or granting agents privileged access.

---

**WARENA · CAPABILITY · GRIT**  
**Freedom Is a System.**

**THE MALLEABLE COMPUTER — WE CAN FIX EVERYTHING. WITHOUT RECREATING EVERYTHING.**