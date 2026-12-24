# GNU Software Engineering and Maintainer Practice — Reference Map

**Date:** 2026-12-24  
**Status:** RESEARCH / UPSTREAM ADOPTION MAP  
**Authority:** WARENA for local engineering policy; GNU Project and each upstream project remain authoritative for their own standards.  
**Related policy:** WARENA Technology Constitution; Engineering Quality and Technical Publication Assurance; Evidence Status; Validation Discipline; WGRP-001–004.

## 1. Purpose

Map established GNU and adjacent engineering standards to WARENA's existing engineering controls. This is not a replacement coding standard and does not create a GNU-derived policy.

## 2. Primary GNU references

### GNU Coding Standards

Official: https://www.gnu.org/prep/standards/  
PDF: https://www.gnu.org/prep/standards/standards.pdf

The official PDF reports a last update of 5 July 2025. Its scope includes keeping free software free, general program design, compatibility and portability, robust behaviour, interfaces, command-line conventions, C programming, documentation and distribution concerns.

**Disposition:** Adopt by reference where writing GNU-oriented software or contributing to GNU projects. Do not impose it on unrelated upstream projects or treat it as a substitute for language-specific and project-specific standards.

### Information for Maintainers of GNU Software

Official: https://www.gnu.org/prep/maintain/

The official document reports a last update of 22 June 2025. It complements GNU Coding Standards and is intended for maintainers of GNU programs on behalf of the GNU Project.

**Disposition:** Use as a maintainer reference for GNU work. Apply relevant good practice selectively to WARENA's own maintenance processes; do not claim GNU maintainer status or affiliation.

## 3. Related upstream and ecosystem references

| Reference | Scope | WARENA disposition |
|---|---|---|
| GNU Guix manual | Packages, build systems, channels, services, system configuration | Primary upstream authority for Guix-specific work |
| GCC Coding Conventions | GCC project-specific contribution rules | Follow when contributing to GCC; not universal |
| Debian Developer's Reference | Debian project and distribution maintenance | Comparative reference for packaging, release and policy |
| REUSE Specification 3.3 | File-level copyright and licensing metadata | Evaluate for portfolio adoption; no mass conversion implied |
| SPDX | Licence identifiers and expressions | Use standard identifiers; do not invent local identifiers |
| OpenChain ISO/IEC 5230 | Organisational open-source licence compliance | Reference for future controls, not a compliance claim |
| OpenSSF | Secure development and supply-chain practices | Select applicable practices by project risk |
| SPDX / CycloneDX | SBOM formats | Choose by use case; an SBOM is not licence compliance |

Sources:
- Guix manual: https://guix.gnu.org/manual/
- GCC conventions: https://gcc.gnu.org/codingconventions.html
- Debian documentation: https://www.debian.org/doc/
- REUSE: https://reuse.software/spec/
- SPDX: https://spdx.org/licenses/
- OpenChain: https://openchainproject.org/
- OpenSSF: https://openssf.org/
- CycloneDX: https://cyclonedx.org/

## 4. Engineering application

For each WARENA-owned codebase or upstream contribution:

1. Identify the governing upstream project and contribution rules.
2. Record language, compiler/toolchain, build system, supported platforms and target ABI.
3. Record exact source revision, licence, notices and local patch delta.
4. Apply relevant language and project coding conventions.
5. Review portability, error handling, interface behaviour, CLI conventions and documentation.
6. Test from a clean checkout in a documented environment.
7. Record tests, exit status, logs, limitations and recovery behaviour.
8. Keep research, prototype, implementation, validation and deployment status distinct.

GNU Coding Standards do not replace threat modelling, secure coding, accessibility, test strategy, reproducible-build evidence or licence compliance.

## 5. WARENA policy relationship

The WARENA Technology Constitution remains canonical for native-first, libre-first, local-first and user-controlled system architecture. Its software-freedom and GPL provisions remain subject to the FELOH Corpus GPL Governance Decision and exact upstream rights.

The existing Engineering Quality and Technical Publication Assurance already requires upstream reuse, exact revisions, licence and maintenance records, clean builds, failure/recovery tests and release evidence. This map supplements that index; it does not supersede those requirements.

## 6. Decisions not made

This document does not change repository licences or copyright notices; adopt a single formatting standard for every language; mandate REUSE conversion; declare OpenChain, SPDX or OpenSSF compliance; authorise dependencies, implementation, packaging or deployment; or claim GNU package status or FSF endorsement.

## 7. Next evidence-bearing work

- Compare current WARENA C, Guile, Scheme, Ada, Rust and shell conventions with relevant upstream standards.
- Audit package metadata and file-level licensing in a representative sample before deciding whether to pilot REUSE.
- Map existing CI and validation workflows to engineering evidence requirements.
- Record actual gaps as bounded issues with acceptance criteria.
- Revisit when upstream standards materially change.

**Conclusion:** WARENA should use GNU standards where GNU work is involved, follow each upstream's rules elsewhere, and retain its existing evidence-first engineering policy.
