# WARENA COMPUTE

## The Malleable Computer — Technical Research & Implementation Plan

**RESEARCH DOSSIER · 30 NOVEMBER 2026 · ARCHITECTURE / FEASIBILITY / ENGINEERING**

> **Current decision status:** See [WARENA COMPUTE — Research Update and Architecture Reconciliation](WARENA-COMPUTE-RESEARCH-UPDATE-2026-11-30.md). That update reconciles this baseline with the current X11-first policy and records the latest G1–G5 decisions and upstream evidence. The original dossier is retained as the baseline research record; neither document claims completed laboratory qualification or deployment.

### WE CAN FIX EVERYTHING.
### WITHOUT RECREATING EVERYTHING.

**Research thesis**

WARENA should build a reproducible, programmable and human-governed computing environment by integrating proven libre technologies, improving upstream projects and creating new components only where a demonstrable architectural gap exists.

---

### Executive assessment

My preliminary recommendation is to make GNU Guix the leading candidate for the WARENA reference operating system, but not yet declare it the definitive foundation.

The five decisions should be treated independently. In particular:

* Guix can be the system foundation without requiring every desktop component to be written in Guile.
* Gershwin can be packaged for Guix without becoming a Guix-native project.
* Guile-WM can be valuable even if it is not mature enough for production.
* XLibre can be evaluated without abandoning X.Org.
* AI agents can modify the computer without receiving unrestricted administrative authority.

**Initial decision register**

| Research question            | Initial position |
| ---------------------------- | ---------------- |
| GNU Guix foundation          |                  |
| Gershwin desktop             |                  |
| Guile-WM                     |                  |
| XLibre                       |                  |
| AI modification architecture |                  |

These are proposed engineering decisions, not claims that the integrations have already passed testing.

### Research methodology

The investigation should distinguish four kinds of evidence:

* Upstream evidence: project documentation, source code, releases, issue trackers and maintainers.
* Integration evidence: successful builds, package derivations, dependency resolution and runtime tests.
* Operational evidence: repeatability, recovery, hardware support, security and maintenance costs.
* Performance evidence: measured behaviour on the actual target hardware and real workloads.

A project being open source, compilable or technically interesting is not sufficient evidence of production readiness.

---

## PART I — GNU Guix as the system foundation

### 1. Should Guix become definitive?

**GNU Guix**  
Functional package manager and system configuration framework  
**Preferred**

### 1.1 What the evidence establishes

Guix System is built around declarative system configuration, functional package management and transactional generations. Its operating-system model uses GNU Shepherd for service management and supports system rollback.

This is a close architectural fit for WARENA.

There are, however, two separate decisions:

* Whether to adopt Guix as the reference system.
* Whether to depend exclusively on the Guix package ecosystem for all software.

I recommend the first, not the second.

### 1.2 Hardware support

The HP EliteBook 835 G8 is a suitable reference platform, but the product family has several configurations.

HP documents the Ryzen 5 PRO 5650U, Radeon graphics and several optional wireless modules, including Intel, Realtek, Qualcomm and MediaTek variants. These differences matter because Wi-Fi and Bluetooth compatibility depends on the actual installed device, not just the laptop model.

**Hardware evaluation matrix**

| Subsystem           | Guix/Linux outlook      | Required validation                  |
| ------------------- | ----------------------- | ------------------------------------ |
| Ryzen CPU           | Strong                  | CPU frequency and thermal management |
| AMD Radeon          | Strong                  | Mesa, kernel DRM, acceleration       |
| NVMe                | Strong                  | Firmware and power management        |
| Wi-Fi               | Configuration-dependent | Exact PCI ID and firmware            |
| Bluetooth           | Configuration-dependent | Kernel and firmware                  |
| Audio               | Generally favourable    | PipeWire and codec                   |
| Suspend/resume      | Must test               | Repeated sleep/wake cycles           |
| USB-C / DisplayPort | Must test               | External displays and docks          |
| Fingerprint reader  | Uncertain               | Exact device and driver              |
| UEFI                | Generally favourable    | Boot and firmware configuration      |

Important limitation: Guix System's Linux-Libre default is relevant to hardware freedom, but firmware requirements can create compatibility gaps. A libre kernel does not guarantee that every laptop component operates without proprietary firmware.

The practical recommendation is to maintain two documented test configurations:

* A strict libre-software configuration.
* A hardware-compatibility configuration that explicitly documents any nonfree firmware requirement.

Do not silently compromise the project's freedom policy.

### 1.3 Package availability

Guix has a substantial package collection and binary substitute infrastructure. The Bordeaux build farm documents availability for x86_64-linux, aarch64-linux and several other architectures.

But package count is a poor measure of whether Guix is suitable for a particular workstation.

WARENA should establish an application compatibility register:

| Software category        | Evaluation target                  |
| ------------------------ | ---------------------------------- |
| GNU development tools    | Native Guix                        |
| LLVM / Clang             | Native Guix                        |
| GNUstep                  | Packaging investigation            |
| Gershwin                 | New packaging work                 |
| X.Org                    | Native Guix                        |
| XLibre                   | Packaging and ABI investigation    |
| PipeWire                 | Native Guix                        |
| Emacs                    | Native Guix                        |
| Local AI inference       | Native Guix or isolated deployment |
| Proprietary applications | Explicit compatibility exception   |

For every dependency, record the package name, version, source, licence, build status, upstream activity and substitute availability.

### 1.4 Service management

Shepherd is a particularly strong reason to investigate Guix.

Its Scheme-based service definitions fit the proposed WARENA approach. This creates opportunities for:

* Declarative service composition.
* Explicit dependency relationships.
* Service lifecycle management.
* Consistent configuration.
* Reproducible system generations.

However, system services should not be confused with desktop session services. Graphical login, D-Bus, user-session processes, multimedia services and graphical agents need separate integration tests.

### 1.5 Operational maturity

| Criterion                    | Assessment                                     |
| ---------------------------- | ---------------------------------------------- |
| Declarative configuration    | Strong                                         |
| Rollback model               | Strong                                         |
| Scheme integration           | Excellent                                      |
| Package ecosystem            | Substantial, but uneven                        |
| Hardware support             | Linux-dependent                                |
| Desktop integration          | Requires work                                  |
| Documentation                | Strong                                         |
| Enterprise desktop ecosystem | Less established than mainstream distributions |
| Long-term governance         | Community-dependent                            |

The main operational risk is not the package manager itself. It is the engineering burden of integrating unusual desktop components and maintaining custom packages.

### Decision G1

**Recommend adoption as reference OS**

Adopt Guix System as WARENA's reference foundation, subject to a hardware and workload qualification gate.

Do not yet promise that Guix will be the only supported host distribution. Preserve a Debian or Arch-based integration environment for upstream compatibility and comparative testing.

---

## PART II — Gershwin as a first-class Guix desktop

### 2. What is Gershwin actually made of?

**Gershwin**  
Objective-C · GNUstep · X11  
**Prototype**

Gershwin is not merely a theme or a window manager.

Its architecture includes a Workspace, global menu, native X11 window manager, login screen, terminal, text editor, system preferences and UI automation bridge.

That makes it more interesting as a complete native desktop research direction.

### 2.1 Dependency architecture

The upstream build documentation identifies:

* Clang / LLVM.
* GNUstep Make.
* X.Org development headers.
* GNUstep Base, GUI and Back.
* libobjc2.
* Multiple independent Gershwin components.

Its documented build workflow uses a central `gershwin-build` orchestration repository, which builds core libraries and desktop components separately.

The critical integration challenge is that Gershwin is not simply a collection of ordinary applications.

Its runtime compatibility depends on a coherent GNUstep environment.

**Proposed Guix dependency graph**

```
Gershwin desktop session
├── Workspace
│   └── Window manager · Menu · Preferences
├── Applications
│   └── Terminal · TextEdit · UIBridge
├── GNUstep runtime
│   └── Base · GUI · Back · Make · libobjc2
└── Guix-managed graphics and system dependencies
    └── X server · Mesa · DRM · D-Bus · Fonts · Input
```

This is a proposed integration model, not a verified dependency graph. Actual dependencies must be extracted from the upstream build scripts and source repositories.

### 2.2 X11 integration

The upstream documentation explicitly identifies X.Org development headers and a native X11 window manager.

This creates a useful integration advantage for WARENA:

* Gershwin does not require a Wayland-first architecture.
* It can be tested against the X.Org baseline.
* XLibre can later be evaluated as an alternative server.
* The window manager can be developed independently of Guile-WM.

However, X11 compatibility is not sufficient by itself. Session startup, authentication, input devices, compositing, display configuration, clipboard handling, D-Bus and application discovery must all work.

### 2.3 Packaging strategy

Do not begin by packaging the entire desktop in one monolithic derivation.

Create independent Guix packages:

| Package                    | Responsibility                    |
| -------------------------- | --------------------------------- |
| gnustep-make               | Build tooling                     |
| libobjc2                   | Objective-C runtime               |
| gnustep-base               | Core framework                    |
| gnustep-gui                | GUI framework                     |
| gnustep-back               | Graphics backend                  |
| gershwin-workspace         | Desktop and file manager          |
| gershwin-windowmanager     | X11 window manager                |
| gershwin-components        | Menu and system components        |
| gershwin-terminal          | Terminal                          |
| gershwin-textedit          | Text editor                       |
| gershwin-systempreferences | Settings                          |
| gershwin-uibridge          | Runtime inspection and automation |
| gershwin-desktop-service   | Session integration               |

Package names above are proposed names, not existing Guix package identifiers.

**Packaging rules**

* Preserve the upstream component boundaries.
* Pin source revisions and verify source hashes.
* Avoid downloading dependencies during builds.
* Build against Guix-provided dependencies.
* Separate build-time and runtime inputs.
* Make every package independently testable.
* Track Objective-C ABI compatibility.
* Keep application bundles usable where practical.
* Avoid a private fork unless upstream changes are necessary.

The central build repository should be used as the initial integration reference, rather than reconstructing the desktop from scratch.

### 2.4 Maintainability

The upstream project reports support and build workflows for several operating systems, with multiple development and release-candidate tracks. That is encouraging, but does not establish long-term stability.

Potential risks:

* Rapid upstream changes.
* Cross-repository version coordination.
* GNUstep ABI compatibility.
* Incomplete distribution packaging.
* Volunteer-maintenance constraints.
* Session and login integration.
* Incomplete accessibility and application compatibility.

### Decision G2

**Recommend Guix packaging prototype**

Treat Gershwin as a serious first-class desktop candidate, but make first-class status conditional on:

* A reproducible complete build.
* A working login and logout cycle.
* A functional native application session.
* Reliable graphics and input.
* Session restart and recovery.
* At least one sustained upstream-compatible release cycle.

Do not make Gershwin a hard dependency of the operating system.

---

## PART III — Guile-WM maturity audit

### 3. Is Guile-WM ready for production?

**Guile-WM**  
Repository: mwitmer/guile-wm  
**Experimental**

This is the component where architectural enthusiasm must be separated from actual maturity.

### 3.1 Source and maintenance evidence

The public repository's releases page currently reports no formal releases. It also lists nine issues and no pull requests on the page inspected.

That is not proof of abandonment, but it is insufficient evidence for production adoption.

A rigorous audit still needs to inspect:

* Latest commit date and commit frequency.
* Open issues and whether they have maintainers.
* Build and test automation.
* Guile version compatibility.
* Guile-XCB dependency compatibility.
* X11 protocol coverage.
* Window-management correctness.
* Crash recovery and multi-monitor handling.

I would not infer maintenance health from repository popularity or a few successful demonstrations.

### 3.2 Maturity scorecard

Preliminary assessment; not a completed source-code test.

| Dimension                  | Assessment          |
| -------------------------- | ------------------- |
| Scheme architectural fit   | Excellent           |
| Conceptual relevance       | High                |
| Formal releases            | Weak evidence       |
| Automated testing          | Not yet established |
| Maintenance continuity     | Unverified          |
| Hardware integration       | Unverified          |
| Production reliability     | Not established     |
| Documentation completeness | Requires audit      |

### 3.3 Required capability audit

A window manager must do substantially more than arrange windows.

| Capability                | Acceptance test                                      |
| ------------------------- | ---------------------------------------------------- |
| Basic window management   | Map, move, resize, close                             |
| Focus policy              | Predictable keyboard and pointer focus               |
| ICCCM                     | Correct client interaction                           |
| EWMH                      | Compatibility with mainstream applications           |
| XRandR                    | Display and monitor configuration                    |
| XInput2                   | Keyboard and pointing devices                        |
| Multi-monitor             | Hotplug, removal and repositioning                   |
| Compositing               | No tearing or corrupted frames                       |
| Session handling          | Restart without losing recoverability                |
| Accessibility             | Keyboard-only operation and focus visibility         |
| D-Bus integration         | Desktop application interoperability                 |
| Application compatibility | Test representative GTK, Qt and GNUstep applications |

These are qualification requirements, not assertions that Guile-WM currently lacks every listed feature.

### 3.4 The correct architecture

Do not make Guile-WM the only available window manager.

**WARENA graphical session strategy**

```
X.Org / XLibre display server
├── Gershwin WM
│   └── Native desktop · GNUstep integration
└── Guile-WM
    └── Experimental · Scheme-native control

Shared user applications and session infrastructure
```

This provides a way to compare both approaches without making one a dependency of the other.

### Decision G3

**Do not adopt as production default yet**

Retain Guile-WM as a research project and possible WARENA integration target.

If its maintenance or compatibility proves inadequate, contribute improvements upstream or select an existing mature window manager. A WARENA fork should be a last resort.

---

## PART IV — XLibre versus X.Org

### 4. Should XLibre become the preferred X11 server?

**XLibre**  
Forked from X.Org on 5 June 2025  
**Evaluate**

This question has become more interesting because XLibre has developed beyond being a simple fork.

### 4.1 Current project evidence

XLibre describes its goals as maintaining X11 compatibility while cleaning up and extending the server.

Its published achievements include:

* TearFree modesetting by default.
* Optional atomic modesetting.
* Xnamespace client separation.
* Additional legacy NVIDIA driver support.
* `seatd` seat-management support.
* Xfbdev restoration.
* Backported X.Org security fixes.

These are upstream project claims, which should be independently verified in builds and tests.

### 4.2 A critical correction to the X.Org comparison

X.Org should not be described as completely abandoned.

The X.Org security page records November 2026 security advisories, including fixes for X server and Xwayland vulnerabilities.

This is important because the comparison is not between an actively maintained XLibre and a dead X.Org.

It is between two evolving implementations with different development structures.

XLibre also reports its own security releases. In June 2026, it published security fixes for multiple X.Org-related CVEs.

### 4.3 Comparative assessment

| Criterion                          | X.Org                                       | XLibre                              |
| ---------------------------------- | ------------------------------------------- | ----------------------------------- |
| Protocol                           | X11                                         | X11                                 |
| Existing application compatibility | Established                                 | Intended compatibility              |
| Existing distribution integration  | Broad                                       | Growing                             |
| Legacy driver support              | Established but variable                    | Additional restored drivers         |
| Recent development                 | Active security and maintenance             | Active feature development          |
| TearFree                           | Available through configuration and drivers | Project claims default integration  |
| Atomic modesetting                 | Existing support varies by path             | Project advertises optional support |
| Xnamespace                         | Not established as equivalent feature       | Available                           |
| Operational history                | Longer                                      | Shorter                             |
| WARENA suitability                 | Baseline                                    | Candidate                           |

### 4.4 Benchmark methodology

A meaningful benchmark must use identical hardware, kernel, Mesa, driver, desktop, monitor and workload.

**Test platform**

* HP EliteBook 835 G8.
* Ryzen 5 PRO 5650U.
* Radeon integrated graphics.
* Identical Guix environment.
* Identical kernel and Mesa versions.
* Same display resolution and refresh rate.
* Same Gershwin or reference desktop session.

**Test configurations**

* X.Org baseline (Control)
* XLibre candidate (Treatment)

**Benchmark workload**

| Test                      | Measurement                     |
| ------------------------- | ------------------------------- |
| Cold session startup      | Time to usable desktop          |
| Warm session startup      | Time after first login          |
| Idle system               | CPU, RAM, wakeups               |
| Window operations         | Latency and responsiveness      |
| Rendering                 | Frame pacing and dropped frames |
| Full-screen video         | Frame drops and tearing         |
| Browser workload          | Rendering and interaction       |
| Multi-monitor             | Hotplug and display stability   |
| Suspend/resume            | Recovery success                |
| Long-duration session     | Crashes and memory growth       |
| Application compatibility | Failures and regressions        |

**Tools**

* `glxinfo` / `glxgears` — graphics information and a basic sanity check, not authoritative performance benchmarks.
* `glmark2` — graphics workload comparison.
* `apitrace` — graphics API tracing.
* `perf` — CPU and kernel performance profiling.
* `amdgpu_top` — AMD GPU monitoring where supported.
* `xrandr` — display configuration.
* `journalctl` — logs and fault analysis.
* `fio` — storage measurements when investigating broader system effects.

### 4.5 Statistical methodology

For each configuration:

* Perform at least five warm-up runs.
* Run at least 20 measured repetitions for timing-sensitive workloads.
* Record median and 95th-percentile latency.
* Record CPU utilization and memory usage.
* Repeat cold-boot tests separately.
* Repeat after changing the kernel or graphics driver only as a separately labelled experiment.
* Preserve raw results and scripts.

Do not claim a performance advantage without measurements.

### 4.6 Security qualification

A display server is a sensitive part of the desktop architecture.

Test:

* CVE remediation latency.
* Release signing and source provenance.
* Driver ABI compatibility.
* Client isolation.
* Xnamespace semantics.
* Seat management.
* Privilege boundaries.
* Security regression testing.

Xnamespace should be investigated carefully: X11's traditional client trust model is not equivalent to a fully isolated modern application sandbox.

### Decision G4

**Parallel-track evaluation**

Do not replace X.Org as the WARENA baseline yet.

Build and test both servers. If XLibre passes application compatibility, security maintenance and performance qualification, promote it to the preferred X11 implementation.

This allows WARENA to support XLibre without becoming dependent on it prematurely.

---

## PART V — Human-governed AI modification

### 5. How should agents modify the computer?

**Proceed with controlled implementation**

This is arguably the most consequential architectural decision.

The malleable computer should permit AI agents to modify its software and configuration, but it must not make the agent the ultimate authority over the machine.

The system should distinguish between:

* Understanding the system.
* Proposing a change.
* Making a change.
* Authorizing a privileged operation.
* Deploying a change.
* Reversing a change.

These are different capabilities and should have different permissions.

### 5.1 Existing engineering foundations

There are three useful foundations.

**A. Bubblewrap**  
Linux namespace-based process isolation, filesystem views, network isolation and optional seccomp filtering.

Its maintainers explicitly warn that bubblewrap is a sandbox construction tool, not a complete security policy. The calling application must define the actual security boundary.

**B. Guix**  
Use isolated build environments, package derivations and system generations to separate development from system deployment.

**C. Git**  
Use versioned configuration, branches, patches, review and signed commits as the record of intended changes.

A useful additional reference is the September 2026 ENISA draft technical advisory on AI-assisted software development. It emphasizes that functional code is not necessarily secure code, and that review, approval, verification and supporting evidence belong in the development lifecycle.

### 5.2 Proposed WARENA agent architecture

**WARENA COMPUTE AGENT CONTROL PLANE**

```
HUMAN AUTHORITY
Intent · Consent · Approval · Revocation

AGENT ORCHESTRATOR
Task planning · Context · Tool permissions · Audit log

├── Observer — Inspect and explain
├── Planner  — Propose changes
├── Builder  — Develop in isolation
└── Verifier — Test and audit

DEPLOYMENT GATE
Review · Approval · Activation · Rollback

WARENA COMPUTING ENVIRONMENT
User environment · System services · Hardware interfaces
```

The observer, planner, builder and verifier are logical responsibilities. They do not need to be four separate AI models.

### 5.3 Permission model

The key principle is least privilege.

| Level | Permission                                            | Default             |
| ----- | ----------------------------------------------------- | ------------------- |
| P0    | Read approved documentation                           | Allow               |
| P1    | Inspect authorized system state                       | Allow               |
| P2    | Modify isolated workspace                             | Allow               |
| P3    | Build and run tests in sandbox                        | Allow               |
| P4    | Access approved external networks                     | Approval            |
| P5    | Modify user configuration                             | Approval            |
| P6    | Install or activate system packages                   | Explicit approval   |
| P7    | Change services, boot or kernel                       | Explicit approval   |
| P8    | Firmware, disk partitioning or destructive operations | Manual intervention |

An important distinction: an agent should not be able to promote itself from P2 to P7 simply by requesting additional tools.

### 5.4 Proposed execution technologies

| Technology       | Function                          | Decision               |
| ---------------- | --------------------------------- | ---------------------- |
| Bubblewrap       | Lightweight process isolation     | Adopt                  |
| Linux namespaces | Resource separation               | Adopt                  |
| Seccomp-BPF      | System-call filtering             | Adopt where compatible |
| Git              | Change history and review         | Adopt                  |
| Guix derivations | Reproducible builds               | Adopt                  |
| Guix generations | System rollback                   | Adopt                  |
| QEMU/KVM         | Full-system testing               | Evaluate               |
| D-Bus proxies    | Constrained desktop IPC           | Evaluate               |
| MCP              | Structured agent-tool integration | Supporting interface   |

Bubblewrap's own documentation makes an important point: exposing a D-Bus socket or other host resource can undermine isolation. WARENA must not blindly bind the host's session bus into an agent sandbox.

### 5.5 Change lifecycle

1. **Observe** — Agent inspects approved configuration, system state and relevant logs. It cannot modify anything.
2. **Diagnose** — Agent explains the problem, identifies upstream fixes and establishes a testable hypothesis.
3. **Propose** — Agent produces a patch, package definition or configuration change with rationale and expected impact.
4. **Isolate** — Agent creates a dedicated Git branch and a clean development environment.
5. **Build and test** — Agent builds packages, runs tests and records outputs without privileged host access.
6. **Review** — Human reviews the diff, dependency changes, permissions, security implications and test evidence.
7. **Authorize** — Human explicitly approves the requested deployment scope.
8. **Deploy** — System activates a new configuration or system generation.
9. **Verify and recover** — Health checks confirm operation. Failure triggers rollback or manual recovery.

### 5.6 Transactional deployment

For Guix, the proposed deployment flow is:

```text
Current working generation
          |
          v
Create isolated change
          |
          v
Build candidate configuration
          |
          v
Run automated verification
          |
          v
Human approval
          |
          v
guix system reconfigure
          |
          v
New system generation
          |
          v
Health checks
       /     \
    PASS     FAIL
     |         |
   Accept    Rollback
```

The crucial safeguard is that package building and configuration evaluation happen before deployment.

Guix generations provide a valuable recovery mechanism, but rollback must be tested under realistic conditions. It is not a substitute for independent data backups, firmware recovery or a bootable rescue environment.

### 5.7 Agent governance

I recommend these non-negotiable policies:

* No unrestricted root shell.
* No automatic `sudo` escalation.
* No unattended bootloader, kernel or firmware modifications.
* No silent dependency substitution.
* No automatic deletion of user data.
* No network access by default for build tasks.
* No secrets in agent-visible logs.
* No deployment without explicit authorization.
* No modifications to Git history that obscure provenance.
* No unreviewed changes to security policies.
* Every change must have a recovery procedure.

### Decision G5

**Approve architectural development**

Implement an agent control plane around existing sandboxing, version control and reproducible build technologies.

Do not build a custom sandbox runtime unless a documented gap in existing tools justifies it.

---

## PART VI — Integrated implementation programme

### 6. Work breakdown structure

The five decisions now translate into an engineering programme.

| Workstream | Deliverable                              | Priority   |
| ---------- | ---------------------------------------- | ---------- |
| W1         | Guix reference system                    | Critical   |
| W2         | Hardware qualification                   | Critical   |
| W3         | Gershwin package set                     | High       |
| W4         | Guile-WM audit and prototype             | Medium     |
| W5         | XLibre comparison                        | High       |
| W6         | Agent permission architecture            | Critical   |
| W7         | Recovery and deployment framework        | Critical   |
| W8         | Documentation and upstream contributions | Continuous |

### 6.1 Proposed 12-week programme

Planning estimate, not a commitment to completed work. Assumes access to the target laptop and sufficient engineering time.

**Weeks 1–2 · Evidence and baseline**  
Foundation

* Inventory actual hardware.
* Establish Guix installation.
* Record kernel, firmware and driver versions.
* Establish Git-managed system configuration.
* Test rollback and recovery.
* Freeze the baseline environment.

**Weeks 3–4 · GNUstep and Gershwin**

* Build GNUstep dependencies.
* Package core libraries.
* Build Gershwin components.
* Test the session in a separate graphical environment.
* Document missing Guix packages.

**Weeks 5–6 · X11 and Guile-WM**

* Audit Guile-WM source and dependencies.
* Establish X.Org baseline.
* Build XLibre separately.
* Run window-management compatibility tests.
* Compare Gershwin and Guile-WM.

**Weeks 7–8 · Agent security**

* Establish Bubblewrap sandbox profiles.
* Integrate Git-based patch workflows.
* Define network and filesystem policies.
* Test approval boundaries.
* Test malicious and accidental agent behaviours.

**Weeks 9–10 · Integration**

* Integrate qualified desktop components.
* Run system-level tests.
* Verify hardware operation.
* Test upgrades and rollback.
* Collect performance measurements.

**Weeks 11–12 · Reference release**

* Finalize system configuration.
* Publish reproducible build instructions.
* Publish benchmark data.
* Document limitations and recovery.
* Produce a reference implementation release candidate.

### 6.2 Acceptance criteria

The programme should not be considered complete because the desktop looks good or because the installer works once.

| Area          | Minimum acceptance                               |
| ------------- | ------------------------------------------------ |
| Guix          | Clean reproducible installation                  |
| Hardware      | All essential devices functional                 |
| Recovery      | Demonstrated rollback                            |
| Gershwin      | Complete build and usable session                |
| Guile-WM      | Documented compatibility and maturity assessment |
| XLibre        | Comparative benchmark and security report        |
| Agents        | Verified filesystem and network restrictions     |
| Deployment    | Human-approved activation                        |
| Documentation | Reproducible instructions                        |
| Upstream      | Identified contribution opportunities            |

### 6.3 Go/no-go gates

**Gate A — Foundation**  
No desktop integration until the base system is reproducible and recoverable.

**Gate B — Desktop**  
No default Gershwin session until login, application launching, graphics, input and session recovery pass.

**Gate C — Display server**  
No XLibre preference until compatibility, security updates and benchmark results meet the X.Org baseline.

**Gate D — Automation**  
No privileged agent operations until sandbox escape tests, approval controls and rollback are validated.

---

## PART VII — Engineering repository and governance

### 7. Proposed WARENA repository structure

I recommend one umbrella research repository, with separate repositories only when components become independently maintainable.

```text
warena-malleable-computer/
│
├── README.md
├── LICENSE
├── CONTRIBUTING.md
│
├── doctrine/
│   ├── malleable-computing.md
│   ├── digital-sovereignty.md
│   ├── libre-first.md
│   ├── do-not-recreate-wheels.md
│   └── human-agent-governance.md
│
├── architecture/
│   ├── system-architecture.md
│   ├── guix-foundation.md
│   ├── gershwin-desktop.md
│   ├── guile-wm.md
│   ├── x11-xlibre.md
│   └── agent-control-plane.md
│
├── packages/
│   ├── gershwin/
│   ├── gnustep/
│   ├── xlibre/
│   └── experimental/
│
├── system/
│   ├── guix/
│   ├── services/
│   ├── hardware/
│   └── sessions/
│
├── agents/
│   ├── permissions/
│   ├── sandbox/
│   ├── workflows/
│   ├── verification/
│   └── recovery/
│
├── benchmarks/
│   ├── hardware/
│   ├── graphics/
│   ├── desktop/
│   └── agent-security/
│
├── tests/
│   ├── integration/
│   ├── compatibility/
│   ├── security/
│   └── recovery/
│
├── decisions/
│   ├── ADR-001-guix-foundation.md
│   ├── ADR-002-gershwin.md
│   ├── ADR-003-guile-wm.md
│   ├── ADR-004-xlibre.md
│   └── ADR-005-agent-security.md
│
└── upstream/
    ├── project-register.md
    ├── licences.md
    ├── maintenance-audit.md
    └── contribution-register.md
```

### Governance model

Use Architecture Decision Records (ADRs).

Each decision must include:

* Problem statement.
* Available alternatives.
* Evidence and source references.
* Licence and upstream implications.
* Security implications.
* Performance implications.
* Rejected alternatives and reasons.
* Acceptance criteria.
* Reassessment conditions.

This prevents experimental preferences from silently becoming permanent architecture.

### 8. Principal engineering risks

| Risk                          | Severity    | Mitigation                                   |
| ----------------------------- | ----------- | -------------------------------------------- |
| Guix hardware incompatibility | High        | Early hardware qualification                 |
| GNUstep packaging complexity  | High        | Package dependencies independently           |
| Gershwin upstream instability | Medium–high | Pin revisions and maintain integration tests |
| Guile-WM dependency age       | High        | Source and compatibility audit               |
| XLibre regressions            | High        | Retain X.Org recovery session                |
| Agent privilege escalation    | Critical    | Sandbox and human approval                   |
| AI-generated insecure code    | High        | Independent verification                     |
| Excessive custom maintenance  | High        | Upstream-first contribution strategy         |
| Reproducibility gaps          | Medium–high | Verify builds independently                  |

---

## PART VIII — Final technical recommendations

### 9. The proposed WARENA reference stack

**Recommended architecture — subject to qualification gates**

| Layer                         | Technology                        | Decision             |
| ----------------------------- | --------------------------------- | -------------------- |
| Hardware                      | HP EliteBook 835 G8               | Reference target     |
| Kernel                        | Linux / Linux-Libre evaluation    | Primary              |
| OS                            | GNU Guix System                   | Preferred foundation |
| Package management            | Guix                              | Adopt                |
| Services                      | GNU Shepherd                      | Adopt                |
| Programming                   | Guile / Scheme                    | Primary              |
| Native application framework  | GNUstep                           | Integrate            |
| Desktop                       | Gershwin                          | Prototype            |
| Display server                | X.Org                             | Baseline             |
| Alternative display server    | XLibre                            | Evaluate             |
| Window management             | Gershwin WM                       | Desktop candidate    |
| Scheme window management      | Guile-WM                          | Experimental         |
| Alternative graphical session | dwl / Sway                        | Secondary            |
| User environment              | GNU Emacs                         | Adopt                |
| Live programming              | Pharo / Smalltalk                 | Research             |
| Multimedia                    | PipeWire                          | Adopt                |
| Isolation                     | Bubblewrap / namespaces / seccomp | Adopt                |
| Version control               | Git                               | Adopt                |
| System recovery               | Guix generations                  | Adopt                |
| Local AI                      | Ollama or interchangeable backend | Optional             |
| AI modification               | Controlled agent orchestration    | Develop              |

### 10. My five final decisions

**G1 · Guix** — **ADOPT**  
Make GNU Guix the reference system foundation. Retain alternative distributions for compatibility and upstream testing.

**G2 · Gershwin** — **PROTOTYPE**  
Invest in first-class Guix packaging. Preserve GNUstep's native architecture and upstream component boundaries.

**G3 · Guile-WM** — **RESEARCH**  
Do not make it the default production window manager. Its documented feature set and Guile 2.0.9 prerequisite indicate significant maturity and compatibility questions.

**G4 · XLibre** — **BENCHMARK**  
Maintain X.Org as the control configuration and promote XLibre only after qualification.

**G5 · AI agents** — **DEVELOP**  
Implement a human-governed, sandboxed, reproducible modification workflow.

### 11. Further research references

These are the most useful primary sources for the engineering programme.

**GNU Guix**
* [Reference manual](https://guix.gnu.org/manual/)
* [Bordeaux build farm](https://bordeaux.guix.gnu.org/)
* [Source repository](https://git.savannah.gnu.org/cgit/guix.git/)

**Gershwin and GNUstep**
* [Gershwin repository](https://github.com/gershwin-desktop/gershwin-desktop)
* [Architecture](https://gershwin-desktop.github.io/docs/developer/architecture.html)
* [Build instructions](https://gershwin-desktop.github.io/docs/developer/building.html)
* [GNUstep repositories](https://github.com/gnustep)

**Guile-WM**
* [Source repository](https://github.com/mwitmer/guile-wm)
* [Release history](https://github.com/mwitmer/guile-wm/releases)

**X.Org and XLibre**
* [X.Org](https://www.x.org/)
* [X.Org security advisories](https://www.x.org/SecurityPage/)
* [XLibre](https://xlibre.net/)
* [XLibre source](https://github.com/X11Libre/xserver)
* [XLibre announcements and discussions](https://github.com/orgs/X11Libre/discussions)

**Agent security**
* [Bubblewrap source](https://github.com/containers/bubblewrap)
* [Inside the Codex sandbox — November 2026](https://openai.com/index/inside-the-codex-sandbox/)
* [ENISA cybersecurity research](https://www.enisa.europa.eu/)

### 12. Important evidence limitations

This dossier is a source-backed architecture assessment, not a completed laboratory audit.

In particular:

* Guix package availability must be measured against a pinned package-channel revision.
* Gershwin's Guix build has not yet been demonstrated.
* Guile-WM's full dependency and source compatibility have not been tested against current Guile.
* XLibre and X.Org have not been benchmarked on the target laptop.
* The proposed agent security model has not yet undergone adversarial testing.

The Guile-WM repository's own README is particularly revealing: it describes a configurable toolkit with a built-in REPL, some ICCCM support and substantial features still listed as future work. It also specifies Guile 2.0.9. This is much stronger evidence for experimental classification than relying on popularity or appearance.

---

### The larger WARENA proposition

**THE MALLEABLE COMPUTER**

**WE CAN FIX EVERYTHING.**

A computer that belongs to its user.

Not an appliance that dictates how computing must happen.

Not an opaque system that users must blindly trust.

Not an AI agent with unrestricted authority.

An understandable, programmable, reproducible and extensible computing environment.

**WARENA COMPUTE**  
**GRIT · LIBRE TECHNOLOGY · DIGITAL SOVEREIGNTY**

**BEAUTIFUL ROOTS. SOVEREIGN SYSTEMS.**

The most important implementation decision: Start with Guix, Git and a recoverable hardware baseline. Then prove the desktop and agent architecture independently. The result should be a reference computer that can evolve without requiring WARENA to own every component that makes it work.

---

**Scope boundary**  
This document is a research and architecture proposal. No repositories, production systems, legal entities or live infrastructure have been modified or established as a consequence of this study.
