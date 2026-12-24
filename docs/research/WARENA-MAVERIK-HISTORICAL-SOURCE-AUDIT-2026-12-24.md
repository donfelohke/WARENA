# GNU/MAVERIK Historical Source Audit Plan

**Date:** 24 December 2026  
**Programme:** Historical GNU/MAVERIK revival  
**Status:** SOURCE RECOVERY PENDING — archive not obtained in this execution  
**Target:** 6.5 first; compare 6.4, 6.3, 6.2 and 6.1 where available.

## 1. Artifact register

| Artifact | Expected role | Current evidence | State |
|---|---|---|---|
| maverik-6.5.tar.gz | Primary source release | GNU and mirror indexes list it; 5,161,473 bytes | NOT DOWNLOADED |
| maverik-6.5.tar.gz.sig | Detached signature | GNU/mirror listing | NOT DOWNLOADED / NOT VERIFIED |
| maverik-demos-6.4.tar.gz | Separate demo archive | Mirror listing | NOT SELECTED |
| maverik-6.4.tar.gz | Prior release comparison | Mirror listing | NOT DOWNLOADED |
| maverik-6.3.tar.gz | Prior release comparison | Mirror listing | NOT DOWNLOADED |
| maverik-6.2.tar.gz | Prior release comparison | Mirror listing | NOT DOWNLOADED |
| maverik-6.1.tar.gz | Earlier baseline comparison | Mirror listing | NOT DOWNLOADED |

Do not infer that demos are included in the same archive or that a separate demo package matches the 6.5 source release. Confirm release pairing from archive contents and documentation.

## 2. Acquisition and authentication procedure

For every artifact:
1. Record exact HTTPS URL, mirror, retrieval date/time and response metadata.
2. Download to a quarantine directory with no automatic extraction.
3. Calculate SHA-256 locally.
4. Obtain detached signature and signing-key material through independently verified GNU project channels.
5. Verify the signature with GnuPG in a clean keyring.
6. Record full signer fingerprint, key creation/expiry/revocation status and verification output.
7. Compare hashes from at least two independently administered mirrors where possible.
8. Preserve original bytes read-only and record the local storage location in the private evidence log.
9. Never treat successful HTTPS transfer or a mirror checksum as cryptographic source authentication.

If the historical signing key cannot be established, mark authentication UNRESOLVED. Do not claim authenticity based only on filename, mirror reputation or a detached signature's presence.

## 3. Static archive inspection

Before extraction, inspect:
- absolute paths and parent-directory traversal;
- symlinks and hardlinks, including link targets;
- device nodes, FIFOs and other special entries;
- duplicate member paths;
- unusual ownership, permissions and executable bits;
- unexpectedly large files or extreme file counts;
- nested archives and prebuilt executables;
- top-level directory layout.

The prototype helper is metadata-only and does not extract or execute archive members:

- prototypes/maverik-historical/tools/maverik-source-audit.py

It is tested on a synthetic archive fixture only. It is not a malware scanner and does not establish archive safety. Extraction must occur only after review, into a fresh unprivileged disposable directory using a safe extraction procedure.

## 4. Source tree inventory

Record at minimum:
- README, INSTALL, FAQ, ChangeLog and release notes;
- COPYING, copyright notices and source-file headers;
- Makefiles, configure scripts, generated headers and compiler probes;
- public headers and exported symbols;
- core source vs renderer/backend source;
- demos, sample applications, models, textures, fonts and data;
- bundled binaries and platform-specific project files;
- external libraries and copied/vendored code;
- documentation sources and generated PDF/PostScript outputs.

Build a file-level inventory with SHA-256 hashes. Preserve file timestamps and modes as archive metadata, but do not treat timestamps as proof of authorship or release chronology.

## 5. Licence and third-party review

Historical descriptions identify MAVERIK as GNU/GPL software; a historical package record identifies GPL. The exact 6.5 release must still be checked. Inspect:
- top-level COPYING;
- every source header;
- bundled libraries and copied source;
- demo assets and datasets;
- fonts, textures, models and media;
- documentation and screenshots;
- generated binaries and included third-party runtime.

Produce a component-level licence table with source path, copyright holder, licence text/version, modification notices, redistribution obligations and unresolved questions. Do not assume all demos/assets share the core library licence.

## 6. Dependency extraction

Build a dependency graph from actual source and build files. Candidate categories to investigate—not presumed dependencies—include:
- C compiler and language dialect;
- GNU make or other build tools;
- X11/Xlib and window-system integration;
- OpenGL, GLU and Mesa;
- utility, math, image or geometry libraries;
- audio or input libraries, if present;
- platform-specific compatibility layers;
- optional Qt or other GUI frontends;
- demo-specific libraries.

For each dependency record version constraints, headers/symbols used, runtime linkage, licence, present-day availability, Guix package status and a minimal test proving the dependency is needed.

## 7. Source archaeology questions

Trace the main application lifecycle from initialization through scene/object registration, event handling, rendering, interaction callbacks and shutdown. Identify:
- public API entry points;
- callback registration and dispatch;
- object and class representation;
- application-owned versus kernel-owned memory;
- object lifetime and cleanup rules;
- spatial data structures and query complexity;
- visibility/culling behavior;
- input event mapping;
- render-state ownership;
- concurrency assumptions;
- error handling and diagnostics.

Document findings with file paths and line references after source recovery. Do not fill this section with assumptions based only on paper abstracts.

## 8. Output schema

The source audit deliverable must contain:
- artifact manifest;
- archive SHA-256 and signature verification;
- source-tree inventory;
- licence and notices matrix;
- dependency graph;
- public API map;
- build-system description;
- platform assumptions;
- known vulnerabilities and unsafe patterns;
- unresolved questions;
- recommendation: build unchanged, patch minimally, preserve in historical VM, or stop.

**Current outcome:** archive retrieval failed in the execution environment due to DNS name-resolution failure. No real source-tree, licence, dependency or code-level findings are claimed.
