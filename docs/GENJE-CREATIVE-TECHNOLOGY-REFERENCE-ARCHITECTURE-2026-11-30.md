# GENJE Creative-Technology Reference Architecture

**Date:** 30 November 2026  
**Status:** RESEARCH / PROPOSAL — not installed, integrated or validated  
**Owner:** WARENA — CAPABILITY  
**Creative counterpart:** GENJE — EXPRESSION  
**Canonical case study:** [Santuri East Africa and GENJE implementation roadmap](https://github.com/donfelohke/feloh-corpus/blob/main/docs/research/SANTURI-EAST-AFRICA-CASE-STUDY-AND-GENJE-IMPLEMENTATION-2026-11-30.md)

## 1. Purpose and boundary

Santuri East Africa demonstrates the value of connecting music education, shared production infrastructure, public programming and cultural exchange. WARENA's contribution is a small, reproducible and libre-first creative-technology environment that supports GENJE's actual work.

This record does not establish a deployed studio, production service, selected hardware purchase, integrated livecoding rig or partnership with Santuri.

GENJE owns creative intent, cultural context, artistic authorship and performance records. WARENA owns systems engineering, reproducibility, technical integration and operational evidence. FELOH remains the human author and decision-maker. ONLY NAKEBUSEN TRANSACTS.

## 2. Engineering principles

1. Libre-first, not GNU-exclusive.
2. Local/offline-first for core production workflows.
3. Native interfaces and established standards before browser-based application architecture.
4. Reuse mature upstream tools; do not recreate wheels.
5. Preserve project portability and open archival formats.
6. Record exact versions, configuration, dependencies and test outcomes.
7. Distinguish candidate, installed, configured, tested, validated and deployed states.
8. No telemetry, cloud lock-in or proprietary runtime dependency as a hidden requirement.
9. Human-controlled capture, publication and release decisions.
10. Credit upstream projects and comply with their licences.

## 3. Candidate stack — evaluation required

| Layer | Candidate | Intended responsibility | Verification needed |
|---|---|---|---|
| OS/environment | GNU/Linux, GNU Guix | Reproducible package and environment state | Hardware support, channel pinning and offline closure |
| DAW | Ardour | Multitrack recording, editing and mixing | Device support, latency, routing and export |
| Visual audio programming | Pure Data | Patch-based sound and interaction | Audio/MIDI routing and patch portability |
| Algorithmic audio | SuperCollider, Csound | Synthesis and composition | Runtime versions, audio backend and project reproducibility |
| Accessible livecoding | Sonic Pi | Learning and livecoding experiments | Package availability and performance workflow |
| Plugin format | LV2 | Audio plugin interoperability | Host/plugin compatibility |
| Audio/MIDI routing | JACK and/or PipeWire | Audio graph and MIDI integration | Backend selection, latency distribution and recovery |
| Source/project control | Git | Versioned code, scores and configuration | Large media handling and binary asset policy |
| Preservation | WAV/FLAC, manifests, checksums | Durable masters and integrity verification | Metadata, bit depth/sample rate and backup restore tests |

Candidate selection is workload-specific. Do not assume every candidate integrates seamlessly or is available in the chosen Guix channel. Validate package definitions and upstream support before purchase or commitment.

## 4. Initial system topology

A minimal pilot topology:

`audio sources / MIDI controllers → audio server → DAW and synthesis tools → monitoring / recording → export + project archive`

A livecoding path may run in parallel only after timing, routing and resource contention are measured. Keep the original project, session metadata, source code, dependency versions and rendered outputs together.

Do not introduce a custom middleware layer unless a repeatable interoperability failure demonstrates the need.

## 5. One-workstation pilot

Start with one existing or borrowed machine where possible. Specify CPU, RAM, storage, audio interface, controller, monitoring, ports, firmware and supported operating system before acquiring hardware.

### Acceptance tests

| Test | Procedure | Required evidence |
|---|---|---|
| Rebuild | Recreate the environment from recorded configuration | Exact revision, command log and successful result |
| Audio capture | Record a multitrack session | Source settings, sample rate, bit depth and output files |
| Routing | Route audio and MIDI between selected tools | Graph/configuration and observed signal |
| Latency | Measure round-trip latency under defined load | Repeated measurements and distribution, not one best number |
| Livecoding | Run one documented composition/performance | Source, tool versions, routing and recording |
| Offline use | Disconnect network and repeat core workflow | Recorded pass/fail and missing dependency list |
| Archive | Store project, masters, metadata and checksums | Manifest and successful checksum verification |
| Recovery | Restore from backup to a clean location | Restore log and opened project verification |
| Operator handoff | Have a second operator reproduce the session | Independent reproduction notes and deviations |

A successful installation is not proof of reliable recording. A successful recording is not proof of low latency. A project file is not proof of archival completeness. State each result separately.

## 6. Reproducibility and project record

For each creative production, retain repository commit and configuration revision; Guix channel/commit and package versions; audio server, kernel and interface details; sample rate, buffer size and routing; plugin names, versions and licences; MIDI mappings; project file and external media manifest; source and rendered outputs; checksums and backup location; known limitations and reproduction instructions.

Avoid committing credentials, private participant data or sensitive host/network details. Large binary media should follow a documented storage and backup policy rather than being indiscriminately placed in Git.

## 7. Rights and privacy controls

Technical ability to record or process material is not permission to capture, publish, remix, commercialise or redistribute it.

Require GENJE's approved participant consent, rights and archive policy before public recording. Keep capture opt-in, make recording status visible, provide a clear stop/withdrawal process, and document retention and access. Do not add biometric inference, performer scoring or automated interpretation as a default capability.

## 8. Development phases

| Phase | Work | Gate |
|---|---|---|
| A | Inventory available hardware and workflows | Complete requirements record |
| B | Evaluate candidate software and upstream support | Written selection rationale |
| C | Build one reproducible workstation | Clean rebuild succeeds |
| D | Run audio/MIDI, latency and offline tests | Results recorded under defined conditions |
| E | Produce one GENJE pilot session | Artist rights and technical record complete |
| F | Review costs and utilisation | Evidence supports or rejects expansion |

## 9. Risks and mitigations

- **Hardware mismatch:** test with actual devices before buying; keep a known-good recovery path.
- **Audio instability:** qualify kernel, driver, backend, buffer and load conditions; do not claim realtime guarantees without measurement.
- **Tool sprawl:** select a minimal stack based on a real production requirement.
- **Vendor dependence:** preserve exports, source projects and open formats; maintain compatibility where industry workflows require it.
- **Archive loss:** use tested backups and integrity checks.
- **Rights failure:** technical capture is gated by participant consent and written rights.
- **Overengineering:** reuse mature software and standards; build only against demonstrated gaps.

## 10. Sources and upstream projects

- [GNU Guix](https://guix.gnu.org/)
- [Ardour](https://ardour.org/)
- [Pure Data](https://puredata.info/)
- [SuperCollider](https://supercollider.github.io/)
- [Csound](https://csound.com/)
- [Sonic Pi](https://sonic-pi.net/)
- [LV2](https://lv2plug.in/)
- [PipeWire](https://pipewire.org/)
- [JACK Audio Connection Kit](https://jackaudio.org/)
- [Santuri East Africa](https://santuri.org/)

This is a candidate architecture and test plan. No component is declared installed, selected for production, integrated, benchmarked or deployed by this document.

**WARENA · CAPABILITY · GRIT**  
**Freedom Is a System.**

## Upstream source maintenance note · 24 December 2026

TidalCycles' former GitHub repository is archived and directs active development to the Codeberg project at https://codeberg.org/uzu/tidal. Treat GitHub tags and repository contents as historical mirror evidence, not the current development source. Revalidate the Codeberg source, release/tag, Haskell toolchain, SuperCollider integration and license before selecting a pin. SuperCollider 3.14.1 is the latest upstream release observed in the 24 December 2026 WARENA audit; Guix package resolution and realtime audio qualification remain UNKNOWN.

See [WARENA-02 Existing Systems and Upstream Audit](WARENA-02-EXISTING-SYSTEMS-AND-UPSTREAM-AUDIT-2026-12-24.md).

