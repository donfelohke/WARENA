# Host Inventory Record

**Status: TEMPLATE.** Copy this file for one specific host. Do not fill it with guessed values. This is a read-only inventory record; it does not authorize installation, firmware updates, repartitioning, backup deletion or other system changes.

**Privacy rule:** keep the complete record in a private location controlled by the owner. Public reports must omit serial numbers, UUIDs, MAC addresses, asset tags, usernames, local IP addresses, disk encryption identifiers, Wi-Fi network names and other sensitive identifiers. Never record passwords, recovery keys, private keys, tokens or backup repository credentials.

## 1. Record metadata

- Record ID:
- Collection date/time (ISO 8601 with timezone):
- Operator:
- Reviewer:
- Evidence location (private reference; no secret-bearing URL):
- Status: `UNKNOWN` until observed
- Collection method: `Linux` / `Windows` / `Other`
- Was collection read-only? `YES` / `NO` — explain any exception:

## 2. Purpose and ownership

- Host/system safe alias:
- Purpose and intended workloads:
- Owner / approval contact:
- Physical or virtual:
- Location description (omit sensitive details in public records):
- Current operational importance:
- Downtime tolerance / recovery objective (owner-defined; do not invent):

## 3. Exact hardware and firmware

Record observed values and their evidence source. Do not infer a component from the product family or reseller listing.

| Component | Observed value | Evidence / command | Status |
|---|---|---|---|
| Manufacturer and model | UNKNOWN | | NOT TESTED |
| Product number / SKU | UNKNOWN | | NOT TESTED |
| CPU model / architecture | UNKNOWN | | NOT TESTED |
| Installed RAM total | UNKNOWN | | NOT TESTED |
| RAM module population / speed | UNKNOWN | | NOT TESTED |
| Internal storage model / capacity | UNKNOWN | | NOT TESTED |
| Storage controller / mode | UNKNOWN | | NOT TESTED |
| GPU / PCI vendor-device ID | UNKNOWN | | NOT TESTED |
| Wi-Fi chipset / PCI ID | UNKNOWN | | NOT TESTED |
| Bluetooth controller / USB or PCI ID | UNKNOWN | | NOT TESTED |
| Ethernet controller / ID | UNKNOWN | | NOT TESTED |
| Audio controller / codec | UNKNOWN | | NOT TESTED |
| BIOS/UEFI version and date | UNKNOWN | | NOT TESTED |
| UEFI or legacy boot mode | UNKNOWN | | NOT TESTED |
| Secure Boot state | UNKNOWN | | NOT TESTED |
| TPM presence / version / readiness | UNKNOWN | | NOT TESTED |
| Battery health / cycle data | UNKNOWN | | NOT TESTED |
| Display panel / resolution | UNKNOWN | | NOT TESTED |
| Ports / required peripherals | UNKNOWN | | NOT TESTED |

Record exact PCI/USB vendor and device IDs for components that determine driver and firmware support. A device being enumerated is not proof that its function works.

### 3.1 Linux read-only collection examples

Run only commands available on the currently installed operating system. These commands are examples, not a script to execute blindly.

```sh
uname -a
cat /etc/os-release
lscpu
free -h
lsblk -o NAME,SIZE,MODEL,TRAN,TYPE,FSTYPE,MOUNTPOINTS
lspci -nnk
lsusb
rfkill list
```

Where installed and permitted, retrieve only non-unique SMBIOS fields rather than dumping the full DMI table:

```sh
sudo dmidecode -s system-manufacturer
sudo dmidecode -s system-product-name
sudo dmidecode -s system-sku-number
sudo dmidecode -s bios-version
sudo dmidecode -s bios-release-date
mokutil --sb-state
```

For firmware/device inventory, `fwupdmgr get-devices` is an inspection command when fwupd is installed. **Do not** run refresh, update, unlock, or firmware-install commands during inventory.

Kernel logs can contain private identifiers and device details. Inspect locally; do not attach raw logs to public issues. If relevant warnings are copied into evidence, redact identifiers and credentials first.

### 3.2 Windows read-only collection examples

Run in PowerShell. These commands query the local machine; do not include serial-number or unique-identifier fields in public output.

```powershell
Get-CimInstance Win32_ComputerSystem |
  Select-Object Manufacturer, Model, SystemType, SystemSKUNumber, TotalPhysicalMemory

Get-CimInstance Win32_Processor |
  Select-Object Name, NumberOfCores, NumberOfLogicalProcessors

Get-CimInstance Win32_PhysicalMemory |
  Select-Object Manufacturer, Capacity, Speed, ConfiguredClockSpeed, SMBIOSMemoryType

Get-CimInstance Win32_DiskDrive |
  Select-Object Model, InterfaceType, MediaType, Size

Get-CimInstance Win32_BIOS |
  Select-Object Manufacturer, SMBIOSBIOSVersion, ReleaseDate

Get-PnpDevice -PresentOnly |
  Select-Object Class, FriendlyName, InstanceId, Status

Confirm-SecureBootUEFI
Get-Tpm
```

Treat full PnP instance IDs as potentially identifying. For public records, retain the hardware vendor/device identifiers needed for driver research but redact serial-like suffixes and machine-specific paths. Some commands may be unavailable or require an elevated PowerShell session; record that limitation rather than changing system settings.

## 4. Software baseline

- OS/distribution and version:
- Kernel/build:
- Boot method:
- Package manager / channels:
- Configuration repository and commit:
- Guix/RDE profile or manifest (if applicable):
- Critical services and versions:
- Time synchronisation:
- Encryption configuration (describe only; never include keys):
- Current desktop/session:
- Current backup software and version:

## 5. Network and trust boundaries

- Interface names and roles (redact MAC addresses):
- Addressing method (DHCP/static; do not publish local addresses):
- VLAN/zone:
- Firewall policy reference:
- Exposed services and ports:
- DNS and gateway dependencies:
- Remote access method:
- External connectivity dependencies:
- Wireless firmware requirement and source, if known:
- Threats and trust assumptions:

## 6. Storage and recovery readiness

Do not make changes during inventory. Record current state only.

- Storage device aliases and capacities:
- Partition table type:
- Partition and filesystem layout:
- Encryption method and recovery-key custody (never record keys):
- Current boot entries / bootloader:
- Backup scope:
- Independent backup target (safe reference; not a public location):
- Backup tool/version:
- Last backup result/date:
- Integrity-check result/date:
- Representative restore test result/date:
- Bootable recovery medium and tested boot result/date:
- Prior-OS restoration procedure:
- Rollback procedure:
- Recovery dependencies and limitations:

A snapshot on the same physical disk is not an independent backup. A successful backup command is not a restore test. Guix system-generation rollback does not restore user data, firmware or every bootloader change.

## 7. Validation and evidence

Use `PASS`, `FAIL`, `NOT TESTED` or `NOT APPLICABLE`. Do not convert missing evidence into PASS.

| Check | Command / procedure | Expected result | Observed result | Date | Evidence reference |
|---|---|---|---|---|---|
| Exact model and SKU | | | NOT TESTED | | |
| CPU and architecture | | | NOT TESTED | | |
| RAM capacity and population | | | NOT TESTED | | |
| Storage model, capacity and health | | | NOT TESTED | | |
| GPU and driver | | | NOT TESTED | | |
| Wi-Fi / Bluetooth / Ethernet IDs | | | NOT TESTED | | |
| BIOS/UEFI and boot mode | | | NOT TESTED | | |
| Secure Boot / TPM | | | NOT TESTED | | |
| Current OS and kernel | | | NOT TESTED | | |
| Battery and power state | | | NOT TESTED | | |
| Independent backup | | | NOT TESTED | | |
| Backup integrity check | | | NOT TESTED | | |
| Representative restore | | | NOT TESTED | | |
| Bootable recovery media | | | NOT TESTED | | |

## 8. Gate A crosswalk — Guix foundation qualification

For WARENA Gate A, this host record supplies evidence for A-01 and informs A-02/A-03. It does not pass those criteria by itself.

| Gate A criterion | Host-record evidence | Current result |
|---|---|---|
| A-01 Exact target identity | Sections 1 and 3; exact SKU, CPU, RAM, NVMe, radio IDs and BIOS/UEFI | NOT TESTED |
| A-02 Data protection | Section 6; independent backup and representative restore | NOT TESTED |
| A-03 Recovery readiness | Section 6; bootable recovery and prior-system restoration path | NOT TESTED |
| A-04 Installer provenance | Separate Gate A installation evidence | NOT TESTED |
| A-05 Hardware operation | Separate Gate A subsystem test matrix | NOT TESTED |
| A-06 Configuration provenance | Section 4 plus pinned Guix channels/configuration evidence | NOT TESTED |
| A-07 Reproducibility | Separate clean rebuild evidence | NOT TESTED |
| A-08 Generation rollback | Separate deliberate reversible change and rollback evidence | NOT TESTED |
| A-09 Independent recovery | Section 6 plus verified recovery test | NOT TESTED |
| A-10 Evidence review | Section 9 and Gate A review record | NOT TESTED |

## 9. Changes, exceptions and open risks

- Last reviewed:
- Known issues:
- Unknown hardware/firmware dependencies:
- Pending investigations:
- Exceptions and their approval:
- Rollback owner:
- Retirement/disposal requirements:
- Next review trigger:

## 10. Collection decision

- Inventory complete? `YES` / `NO`
- Sensitive fields redacted from shareable copy? `YES` / `NO`
- Any changes made during collection? `NO` / `YES — explain`
- Is the host ready for backup/recovery assessment? `YES` / `NO` / `UNKNOWN`
- Is the host ready for installation planning? `YES` / `NO` / `UNKNOWN`
- Reviewer decision and rationale:

**Default decision until evidence is reviewed: NO-GO for destructive changes.**

---

**Inventory is observation, not authorization.**  
**Specification ≠ configuration ≠ build ≠ host verification ≠ deployment.**
