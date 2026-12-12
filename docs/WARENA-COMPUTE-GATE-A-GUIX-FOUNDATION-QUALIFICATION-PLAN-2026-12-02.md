# WARENA COMPUTE — Gate A: Guix Foundation Qualification Plan

**Plan date:** 2 December 2026  
**Target:** HP EliteBook 835 G8 · AMD Ryzen 5 PRO 5650U (reference family; exact machine configuration not yet verified)  
**Gate:** A — reproducible Guix installation and demonstrated rollback  
**Status:** PLAN / NOT EXECUTED

## 1. Purpose

Gate A is the first implementation qualification milestone for the Malleable Computer. Its purpose is to establish whether GNU Guix System can serve as a recoverable, reproducible reference foundation on the actual target laptop and nominated workloads.

Passing Gate A does not qualify Gershwin, XLibre, Guile-WM, the agent control plane, or any production service. It does not make Guix the only supported WARENA host.

**No installation, repartitioning, bootloader change, firmware change or data migration is authorized by this plan.** Those actions require a separate operator decision after the preflight evidence and recovery readiness have been reviewed.

## 2. Gate A acceptance criteria

Gate A passes only when all required criteria are evidenced:

| ID | Criterion | Required evidence |
|---|---|---|
| A-01 | Exact target identity | Product number/SKU, CPU, RAM, NVMe, Wi-Fi/Bluetooth IDs, BIOS/UEFI version recorded privately |
| A-02 | Data protection | Independent backup completed and a representative restore verified |
| A-03 | Recovery readiness | Bootable recovery media and documented path to restore the pre-test operating system/data |
| A-04 | Installation provenance | Guix installer image/version, source URL, checksum/signature verification and installation configuration recorded |
| A-05 | Hardware operation | CPU, graphics, storage, Wi-Fi, Bluetooth, audio, USB, external display and suspend/resume results recorded |
| A-06 | System configuration | Guix channel revisions, configuration source, package inputs and system generation recorded |
| A-07 | Reproducibility | Same declared configuration can be rebuilt from pinned inputs; build/substitute provenance recorded |
| A-08 | Rollback | A deliberate, non-destructive configuration change is activated and successfully rolled back to the prior generation |
| A-09 | Independent recovery | Recovery procedure and backup restoration are verified separately from Guix generation rollback |
| A-10 | Evidence review | Logs, commands, failures, exceptions and unresolved issues reviewed before gate decision |

A missing result is **NOT TESTED**, not PASS. A failed result remains visible; do not silently remove failed hardware or substitute results from another machine.

## 3. Phase 0 — Read-only hardware inventory

Run read-only inventory commands from the currently working operating system; do not assume that the host currently runs Linux. Use the [Host Inventory Record template](host-inventory-template.md) for the structured record and Windows PowerShell equivalents. Keep the complete record private; do not publish serial numbers, UUIDs, MAC addresses, asset tags or other private identifiers.

### 3.1 Platform and operating system

```sh
uname -a
cat /etc/os-release
lscpu
```

Record:
- exact HP product name and product number;
- CPU model and microcode;
- installed RAM and module population;
- BIOS/UEFI version and date;
- Secure Boot state and TPM availability;
- current OS, kernel and boot mode.

Where available, query only the non-unique SMBIOS fields required for qualification. Avoid a full DMI dump because it can expose serial numbers and asset identifiers:

```sh
sudo dmidecode -s system-manufacturer
sudo dmidecode -s system-product-name
sudo dmidecode -s system-sku-number
sudo dmidecode -s bios-version
sudo dmidecode -s bios-release-date
mokutil --sb-state
```

### 3.2 PCI, USB, storage and radio inventory

```sh
lspci -nnk
lsusb
lsblk -o NAME,SIZE,MODEL,TRAN,FSTYPE,MOUNTPOINTS
rfkill list
```

Record exact PCI vendor/device IDs for Wi-Fi, Bluetooth, graphics and storage controllers. Do not infer the wireless module from the EliteBook model family; configurations vary.

### 3.3 Firmware and driver evidence

```sh
dmesg --level=err,warn
```

Where fwupd is installed:

```sh
fwupdmgr get-devices
```

Do not run firmware updates as part of inventory. Firmware updates are a separate, manually approved operation with stable power and a recovery plan.

### 3.4 Hardware inventory result

Complete one copy of the [Host Inventory Record template](host-inventory-template.md). Keep the full record private and create a separately redacted shareable extract if needed. Record:
- machine identity (redacted in public reports);
- exact component IDs;
- driver/module currently in use;
- firmware requirement and licence/source where known;
- observed errors;
- unknowns requiring follow-up.

## 4. Phase 1 — Data protection and recovery readiness

Before any disk or boot changes:

1. Identify every internal and external storage device.
2. Identify the current OS boot mode, partition table and encryption arrangement.
3. Create a backup to independent storage.
4. Verify backup integrity using the backup tool's verification mechanism.
5. Restore a representative file and verify its contents.
6. Confirm that encryption keys and recovery credentials are available to the owner, not only on the target laptop.
7. Prepare bootable recovery media and test that it boots without modifying internal storage.
8. Document how to restore the prior OS and user data.

A snapshot on the same internal disk is not an independent backup. A successful backup command is not a restore test. Do not continue if the recovery path is uncertain.

## 5. Phase 2 — Select the explicit hardware-freedom profile

Maintain two separate test profiles.

### Profile L — Libre-first

- Linux-Libre as the kernel evaluation target.
- Free software and firmware wherever supported.
- Record every device that is unavailable or degraded.
- Do not imply that the entire laptop is fully functional if a device needs unavailable firmware.

### Profile C — Hardware compatibility

- Conventional Linux kernel where needed for a specific hardware component.
- Record exact nonfree firmware, source, licence and device dependency.
- Keep this exception explicit and scoped.
- Do not silently blend Profile C into Profile L.

The decision is not “freedom versus functionality” as an abstract slogan. It is a documented choice based on exact hardware IDs and the user's stated policy.

## 6. Phase 3 — Installation design review

Before installation, prepare and review:

- target disk identity and capacity;
- current partition and encryption map;
- intended partition layout;
- filesystem and encryption choices;
- bootloader and UEFI plan;
- network access requirements;
- Guix installer image and verification result;
- initial system configuration;
- backup and recovery procedure;
- expected impact on existing operating systems and data.

**Destructive commands are deliberately omitted from this plan.** The actual installation procedure must be written for the verified disk layout and reviewed immediately before execution. Never copy a generic partitioning command into a live session.

## 7. Phase 4 — Baseline system configuration

The baseline configuration should be as small as practical:

- GNU Guix System;
- GNU Shepherd services required for a bootable and manageable host;
- networking needed for updates and substitutes;
- storage, encryption and boot configuration appropriate to the verified hardware;
- essential diagnostic tools;
- one ordinary non-administrator user;
- no Gershwin, XLibre, Guile-WM or agent deployment at this stage.

Keep the configuration in a version-controlled repository. Record:
- Guix channel names and exact commits;
- configuration commit;
- system generation identifier;
- package manifest;
- installer and image checksums;
- build logs and substitute origins.

A configuration file in Git is not proof that the installed host matches it. Capture the installed system's actual Guix description and generation.

## 8. Phase 5 — Hardware acceptance tests

| Subsystem | Test | Pass condition |
|---|---|---|
| CPU | sustained load and thermal observation | no unexplained throttling, crashes or thermal faults |
| Memory | extended memory test | no reported memory errors |
| NVMe | health and I/O checks | device stable; no critical media errors |
| Graphics | native display, video playback, external display | stable rendering, no repeated GPU faults |
| Wi-Fi | connect, reconnect, suspend/resume | correct device/firmware and stable connectivity |
| Bluetooth | discover and pair a test peripheral | reliable operation if hardware is present |
| Audio | input/output, volume and device switching | expected devices work without persistent errors |
| USB | test representative ports and devices | enumeration and transfer stable |
| Suspend/resume | repeated sleep/wake cycles | resume succeeds without data loss or device failure |
| Battery/power | idle and workload observation | no severe unexplained drain or power-management fault |
| UEFI | cold boot and reboot | expected boot path; no unapproved firmware change |

Record exact commands, kernel, firmware, workload, duration and outcome. A successful boot is not a full hardware qualification.

## 9. Phase 6 — Reproducibility and rollback test

1. Record the initial Guix system generation.
2. Store the complete configuration and channel revisions.
3. Make one small, reversible system configuration change.
4. Reconfigure using the version-controlled configuration.
5. Confirm the new generation is active and the intended change is present.
6. Reboot if the change requires it.
7. Use Guix's documented generation rollback mechanism to return to the previous generation.
8. Confirm the previous system boots and the intended prior state is restored.
9. Preserve both configurations, generation identifiers and logs.

Guix generations cover system configuration and package state. They do not replace independent user-data backups, and they do not automatically restore firmware or every bootloader change.

## 10. Failure handling

| Failure | Response |
|---|---|
| Installer cannot detect storage | Stop; inspect controller mode, kernel support and exact hardware |
| Wi-Fi requires unavailable firmware | Record the exact device and evaluate the two profiles; use wired networking for test continuity |
| Graphics instability | Retain logs; test the supported kernel/Mesa path before adding desktop components |
| Suspend/resume failure | Record as a hardware qualification failure; do not mask it with unrelated desktop changes |
| Reconfiguration fails | Preserve logs and return to the known bootable generation |
| Rollback fails | Stop further changes; use the independent recovery plan |
| Backup restore fails | Gate A remains blocked; repair and retest backup before proceeding |
| Channel or source provenance unclear | Do not claim reproducibility; pin and verify inputs first |

## 11. Gate decision record

Complete this table only after tests have been run.

| Field | Result |
|---|---|
| Test date | NOT RUN |
| Host identity | NOT VERIFIED |
| Guix version / channel commits | NOT RUN |
| Installer verification | NOT RUN |
| Backup restore | NOT RUN |
| Hardware matrix | NOT RUN |
| Reproducibility test | NOT RUN |
| Generation rollback | NOT RUN |
| Independent recovery | NOT RUN |
| Open defects | NOT ASSESSED |
| Gate A decision | **NOT PASSED — NOT EXECUTED** |
| Reviewer | NOT ASSIGNED |

Gate A may be marked PASS only when every mandatory criterion has evidence and all critical defects are resolved or explicitly accepted by the human owner. Any accepted exception must identify its impact and the next review condition.

## 12. Gate A exit and next work

A Gate A pass authorizes planning for Gate B; it does not automatically authorize desktop installation.

The detailed follow-on plan is [Gate B — GNUstep and Gershwin Guix Qualification Plan (2026-12-03)](WARENA-COMPUTE-GATE-B-GNUSTEP-GERSHWIN-GUIX-QUALIFICATION-PLAN-2026-12-03.md). It is a separate package/build qualification and does not authorize host installation.

Gate B will separately qualify:
- Guix package recipes for GNUstep Make, libobjc2 and GNUstep Base/GUI/Back;
- Gershwin upstream component pins and offline/reproducible builds;
- Objective-C ABI compatibility;
- login/logout, application launch, graphics, input, D-Bus and session recovery;
- rollback to a known-good desktop/system state.

X.Org remains the display baseline. XLibre remains a separate evaluation track. Guile-WM remains experimental.

## 13. Primary references

- [GNU Guix Reference Manual](https://guix.gnu.org/manual/en/).
- [GNU Guix Bordeaux build farm](https://bordeaux.guix.gnu.org/).
- [Gershwin build documentation](https://gershwin-desktop.github.io/docs/developer/building.html).
- [WARENA Malleable Computer research dossier](WARENA-COMPUTE-MALLEABLE-COMPUTER-TECHNICAL-RESEARCH-AND-IMPLEMENTATION-PLAN-2026-11-30.md).
- [WARENA COMPUTE research update](WARENA-COMPUTE-RESEARCH-UPDATE-2026-11-30.md).
- [WARENA validation discipline](VALIDATION.md).

---

**Gate A is a qualification exercise, not a promise.**  
**No host installation, package deployment or hardware qualification is claimed by this document.**
