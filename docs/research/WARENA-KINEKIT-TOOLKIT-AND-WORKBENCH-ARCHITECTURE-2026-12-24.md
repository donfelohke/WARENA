# KineKit — Toolkit and Workbench Architecture

**Date:** 24 December 2026  
**Status:** CONCEPT / RESEARCH SPECIFICATION  
**Programme:** Movement + Compute  
**Technical stewardship proposal:** WARENA  
**Specialist domain:** KINETOGRAPHY LAB  
**Creative counterpart:** GENJE ZA WARENA  
**Human governance:** FELOH  
**Reflective/spatial interface research:** IKAI  
**Implementation status:** NOT IMPLEMENTED / NOT VALIDATED  
**Name status:** WORKING TITLE ONLY — clearance unresolved

## 1. Purpose

KineKit is a proposed modular toolkit and workbench for movement research, notation, annotation, evidence linkage, creative exploration and preservation.

It is intended to help researchers and practitioners work across existing movement tools and representations without forcing them into one notation system, sensor pipeline, file format or interpretation.

**Workflow:** Observe · Annotate · Notate · Relate · Explore · Preserve.

KineKit is not:
- a new movement notation system;
- a replacement for Kinetography Laban, Benesh, Eshkol-Wachman or Sutton systems;
- a motion-capture algorithm or pose-estimation model;
- a clinical assessment or rehabilitation device;
- a cultural taxonomy or authority on movement meaning;
- an AI judge of quality, emotion, identity, health or capability;
- a monolithic application that owns all source data;
- a mandatory XR or cloud platform.

## 2. Naming and identity risk

Initial public web discovery found:
- KINEKIT Global, a commercial physiotherapy equipment brand: https://kinekit-global.com/
- Chant KinesicsKit, a movement-tracking developer product for Microsoft Kinect: https://www.chant.net/Products/KinesicsKit
- Unrelated Kinikit/KinKit software naming in developer ecosystems.

The exact string KineKit is therefore not unique in current use. This research has not performed trademark database searches, jurisdictional legal review, company-name clearance, domain clearance or app-store review. Do not represent KineKit as a cleared product or registered brand. Keep it as an internal working title until formal review. No affiliation with KINEKIT Global, Chant or other similarly named products is implied.

## 3. Product and system boundary

KineKit should be a **workbench plus a set of interoperable libraries and command-line tools**, not a new all-in-one platform.

| Component | Responsibility | First release priority |
|---|---|---|
| Project workspace | Organise sessions, sources, annotations, scores and exports | High |
| Metadata/provenance core | IDs, timestamps, authorship, methods, rights, versions and transformations | High |
| Movement event model | Typed events, intervals, body references and relations | High |
| Evidence linker | Link events to exact audiovisual time ranges and source records | High |
| Notation adapters | Import/export and link supported notation representations | High, but narrow |
| Score renderer | Human-readable display and export | High |
| Validator | Structural and rule checks for a specified notation/schema version | High |
| Timeline and phrase explorer | Inspect aligned streams and annotations | Medium |
| Format adapters | C3D, BVH, TRC/MOT, EAF, CSV, JSON, glTF/GLB and media | Staged |
| Capture adapters | Import from cameras, IMUs and external systems | Later |
| Analysis plugins | Signal processing, trajectory comparison and optional pose estimates | Later |
| Creative I/O | OSC/MIDI and GENJE workflows | Later |
| Spatial/XR adapter | OpenXR/Monado or other runtime integration | Optional |
| Archive/export packager | Manifests, checksums, rights and portable project bundle | High |

The system should reuse mature upstream applications where possible. KineKit should not reimplement ELAN, Blender, OpenSim, a full media editor or a full notation engine without a demonstrated interoperability gap.

## 4. Architecture principles

1. **Semantics before interface.** Define the domain model and provenance before building a complex UI.
2. **Human-authored first.** Manual annotation and notation must work without sensors or AI.
3. **Plural representation.** Each notation or measurement system keeps its own grammar and data model.
4. **Evidence-linked.** Claims and annotations can point to source evidence and exact time ranges.
5. **Local/offline first.** A project can be created, edited, exported and reopened without WAN access.
6. **Portable data.** Source files remain in documented formats; avoid opaque project lock-in.
7. **Reversible where possible.** Preserve originals and record conversion loss; do not promise reversibility where it is impossible.
8. **Modular adapters.** Capture, notation, analysis, rendering and archive components are replaceable.
9. **Human control.** No automated publication, classification or interpretation without explicit approval.
10. **Reproducible.** Record software version, configuration, schema version, source revisions and test results.
11. **CPU-first.** Core project, annotation, validation and export workflows must not require a GPU.
12. **Libre-first.** Review upstream licences, dependencies and contribution obligations before adopting components.

## 5. Conceptual architecture

```text
                 HUMAN / PRACTITIONER AUTHORITY
                              |
                 KineKit Workbench / CLI
                              |
        +---------------------+----------------------+
        |                     |                      |
   Project Core          Workflow Services       Plugin Boundary
        |                     |                      |
  IDs / Metadata        Observe / Annotate       Capture adapters
  Provenance            Notate / Relate           Notation adapters
  Rights / Consent      Explore / Preserve        Analysis adapters
  Movement Events       Review / Export           Creative I/O
        |                     |                      |
        +---------------------+----------------------+
                              |
                  Movement Intermediate
                     Representation
                              |
       +----------------------+-----------------------+
       |             |             |                 |
    Evidence      Notation      Measurement        Creative
    Video/Audio   Laban etc.     C3D/IMU/pose       Scores/3D
       |             |             |                 |
       +----------------------+-----------------------+
                              |
                   Portable project archive
                  manifest / checksums / rights
```

This is a logical architecture, not an implementation diagram. The MIR is an interchange and linking model, not a single authoritative semantic interpretation of a performance.

## 6. Core data model

### 6.1 First-class entities
- **Project** — research or creative inquiry and its governance.
- **Session** — a bounded capture, rehearsal, observation or analysis context.
- **SourceAsset** — video, audio, image, score, sensor file, field note or document.
- **Person/Agent** — author, performer, notator, observer, researcher or tool; use participant-controlled identifiers.
- **BodyModel** — explicit topology and naming conventions where relevant.
- **CoordinateFrame** — name, axes, handedness, units and transform provenance.
- **Event** — movement-related occurrence with temporal extent and typed assertions.
- **Annotation** — authored observation or interpretation, with author and method.
- **NotationScore** — a score in a named notation system and version.
- **MeasurementSeries** — physical or estimated data with sampling, units and calibration.
- **EvidenceLink** — source asset and exact time range or location supporting a record.
- **Transformation** — conversion or processing operation with parameters and software version.
- **RightsPolicy** — permissions, restrictions, attribution and reuse conditions.
- **ConsentRecord** — purpose-specific consent and its scope/status.
- **ArchiveManifest** — asset inventory, checksums, schema and project metadata.

### 6.2 Example event record (illustrative only)

```json
{
  "schema": "movement-event/0.1",
  "event_id": "evt-example-0001",
  "session_id": "session-example-0001",
  "time": {
    "clock_id": "media-clock-01",
    "start_seconds": 2.4,
    "end_seconds": 3.1
  },
  "event_type": "practitioner-annotated",
  "body_reference": {
    "body_model_id": "body-model-example",
    "part": "left-arm"
  },
  "assertion": {
    "label": "gesture",
    "author_type": "human-observer",
    "text": "Example description supplied by the annotator"
  },
  "evidence": [
    {
      "asset_id": "video-example-01",
      "start_seconds": 2.4,
      "end_seconds": 3.1
    }
  ],
  "provenance": {
    "created_by": "researcher-local-id",
    "created_at": "2026-12-24T00:00:00Z",
    "method": "manual-annotation"
  },
  "uncertainty": null,
  "rights_policy_id": "rights-example-01"
}
```

The record is illustrative, not a final schema. The phrase "left-arm gesture" is an annotator's assertion, not a universal movement ontology or an inference of intent.

### 6.3 Required metadata
- schema and software version;
- unique stable IDs;
- time origin, clock and offset;
- units, coordinate frames and handedness;
- sampling rate and missing-data markers;
- sensor/device, calibration and processing method;
- author, role, timestamp and correction history;
- source links and evidence ranges;
- uncertainty/confidence where meaningful;
- licence, consent, access and retention constraints;
- transformation history and known losses.

## 7. Notation subsystem

The first notation subsystem should be a **Kinetography Laban research adapter and validator**, not a claim to support the entire orthography from day one.

Stages:
1. Establish the authoritative orthography/version and test bibliography with ICKL and specialist notators.
2. Identify score examples with clear rights for development and redistribution.
3. Define a symbol catalogue with stable IDs, semantic roles, glyph references and versioned definitions.
4. Define staff/column structure, body-part tracks, duration and relationships.
5. Implement a small phrase model and validator for a tightly scoped subset.
6. Render a readable score and preserve a machine-readable representation.
7. Round-trip the example and compare it with the source score under notator review.
8. Add notation-system adapters only when each grammar has its own domain expert and tests.

Do not assume a symbol font or PDF image is sufficient for semantic interoperability. Keep symbol identity separate from glyph rendering.

Other notation systems should be separate adapters:
- Benesh;
- Eshkol-Wachman;
- Sutton Movement Writing;
- Motif Description.

A notation adapter must declare what it supports, what it cannot express and which conversions are lossy.

## 8. Data interchange and project packaging

Initial interchange priorities:
- JSON + JSON Schema for structured project/event records.
- CSV/TSV for simple tabular measurements and annotations.
- MP4/MKV/WebM and WAV/FLAC for source media.
- EAF for ELAN time-aligned annotation exchange.
- SVG/PDF for human-readable score output.
- C3D for instrumented 3D and analog measurement data.
- BVH and TRC/MOT/STO for selected skeletal/biomechanical workflows.
- glTF/GLB for compact 3D delivery.
- OpenUSD for more complex scene composition when justified.
- MCAP/ROS 2 bags for robotics/sensor streams where relevant.

A KineKit project bundle should include:
- manifest;
- project metadata;
- original source assets or documented external references;
- authored annotations and scores;
- derived data and transformation records;
- schema/version declarations;
- checksums;
- rights/consent/access metadata;
- software and environment provenance;
- README and export instructions.

Git should version text, schemas, code and small assets. Large media should use a deliberate asset strategy with checksums and explicit backup/archival policy. Git is not a substitute for backup, synchronisation or archival storage.

## 9. Workflow design

### 9.1 Observe
Create a session and register existing evidence. Manual notes and source media are sufficient. Sensor capture is optional.

### 9.2 Annotate
Create time-aligned annotations with author, method, confidence where relevant and evidence link. Allow correction and disagreement.

### 9.3 Notate
Create or import a score using a named notation system. Maintain the source score and notation version.

### 9.4 Relate
Link score events, annotations, measurement intervals and source media. Do not infer semantic equivalence from temporal overlap.

### 9.5 Explore
Inspect timelines, compare phrases, filter annotations and render representations. No automatic quality scores or participant rankings.

### 9.6 Preserve
Export project bundle, validate checksums, record rights and transformations, test reopen and document dependencies.

## 10. Technical implementation candidates

These are evaluation candidates, not adopted dependencies.

| Layer | Candidate | Rationale / caveat |
|---|---|---|
| Core language | Guile, C23; Python for scientific adapters | Align with WARENA systems preferences while retaining ecosystem reach |
| Local store | SQLite + portable files | Simple local indexing; do not make DB the sole archive |
| Schema | JSON Schema; versioned domain model | Human-readable interchange; semantic rules need code and tests |
| CLI | Native command-line tools | Scriptability and batch validation |
| UI | Native desktop UI after core model tests | Avoid premature browser/JS application architecture |
| Media | FFmpeg and established media libraries | Verify licences/build configuration and preserve originals |
| Annotation | ELAN interoperability | Reuse mature specialist workflow |
| Notation | Custom narrow semantic engine only if necessary | Do not recreate mature editors without a gap |
| Scientific | Python, NumPy, SciPy | Broad ecosystem; optional adapter boundary |
| 3D | Blender, glTF, OpenUSD | Authoring and exchange, not domain semantics |
| Archive | BagIt, SHA-256 manifests, Git for text/code | Preservation and integrity; backups separately tested |
| Reproducibility | GNU Guix | Pin environment and dependencies; build success still requires evidence |
| Real-time | OSC/MIDI | Creative interaction only; not authoritative storage |

A native desktop interface is a later decision. The first deliverable can be schemas, sample data, validator and CLI without a graphical application.

## 11. Security, privacy and cultural governance

- No default face identification or biometric identity matching.
- No emotion, personality, health, intention or capability inference.
- No beauty or movement quality score.
- No covert capture; recording state and purpose must be clear.
- Sensor capture is opt-in and not required for core workflows.
- No default cloud upload or mandatory remote account.
- Purpose-specific consent for recording, analysis, publication, training and commercial reuse.
- Clear correction, export, deletion and access-restriction procedures.
- Community protocols and cultural restrictions are first-class project metadata.
- Preserve provenance and attribution; do not detach movement from its context.
- Human practitioners retain authority over notation corrections and interpretations.
- AI-assisted annotation, if ever introduced, is a proposed suggestion requiring review, not an authoritative record.

## 12. Development roadmap and gates

### K0 — Name and scope
- Keep KineKit internal as working title.
- Record naming collision and defer public brand use.
- Approve narrow first workflow and intended users.

### K1 — Research corpus and schema
- Assemble licensed test records and synthetic fixtures.
- Define project, asset, event, annotation, evidence and provenance schemas.
- Validate IDs, time references, units and rights fields.

### K2 — CLI and project bundle
- Create project, add asset, annotate interval, validate, export and reopen.
- Test fully offline.
- Verify checksums and portability.

### K3 — Notation proof
- Implement one small Kinetography phrase subset with specialist review.
- Render, parse, validate and round-trip.
- Record semantic gaps and unsupported notation cases.

### K4 — Evidence timeline
- Align manual annotations and notation references with media time.
- Test offsets, clock domains, missing media and correction history.

### K5 — Adapter ecosystem
- Add one format at a time based on a demonstrated workflow.
- Publish import/export compatibility and loss matrix.

### K6 — Optional sensing and analysis
- Only after governance, calibration, test data and validation protocols exist.
- Begin with offline, non-identifying and participant-controlled workflows.
- Do not infer personal traits or clinical status.

### K7 — Creative and spatial integration
- Add OSC/MIDI and GENJE creative adapters.
- Consider IKAI/OpenXR only where a concrete embodied interaction use case requires it.

## 13. Acceptance tests for the first useful prototype

The first prototype should not require motion capture or AI. It should pass:
1. Create a project offline.
2. Register a video and a score file without modifying either source.
3. Add a manually authored annotation with exact time range and author.
4. Link annotation to a score phrase.
5. Export the project and manifest.
6. Verify checksums.
7. Reopen the project on a second clean environment.
8. Preserve schema and software version.
9. Report missing assets and unresolved links.
10. Display rights/consent restrictions.
11. Correct an annotation while retaining change history.
12. Export a human-readable report.
13. Demonstrate no cloud dependency and no hidden sensor capture.

Notation-specific acceptance tests:
- stable symbol identity;
- correct track/body-part association;
- temporal ordering and duration;
- invalid combination detection where specified by the orthography;
- renderer/parser agreement;
- notator review of source-vs-output;
- explicit unsupported-feature report.

## 14. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Recreating existing software | Upstream-first audit; build adapters before new editors |
| Flattening notation differences | Independent notation grammars and explicit lossy conversions |
| Overengineering MIR | Start with narrow event/evidence/provenance model |
| Pose estimates treated as truth | Label estimates, retain source, expose uncertainty |
| Cultural extraction | Community governance, purpose-specific consent, attribution and benefit-sharing |
| Data loss or project lock-in | Portable files, manifests, checksums, tested export/reopen |
| Naming conflict | Keep internal working title pending legal clearance |
| Excessive hardware requirements | CPU-first core, optional capture adapters |
| Premature AI | Manual-first workflows and strict human review |
| Clinical misuse | No diagnostic or therapeutic claims; clinical work requires separate qualification |

## 15. Decisions still required

1. Confirm first target workflow: notation-first research archive, annotation-first study, or creative rehearsal records.
2. Confirm first supported Kinetography orthography/version and notator review process.
3. Establish rights-cleared test score corpus.
4. Decide the minimal schema and versioning strategy.
5. Select initial CLI/core implementation language after a small comparative prototype.
6. Decide whether a graphical interface is needed before K3.
7. Resolve name clearance before any public product identity.
8. Define data custody and community governance for any real participant or cultural records.

## 16. Source references

- MOCO / Movement Computing: https://www.movementcomputing.org/
- Ohio State LabanWriter: https://dance.osu.edu/research/dnb/laban-writer
- KineScribe: https://www.reed.edu/kinescribe/
- KineScribe development notes: https://www.davidralley.com/kinescribe.html
- ICKL: https://ickl.org/
- C3D format: https://www.c3d.org/
- ELAN: https://archive.mpi.nl/tla/elan
- OpenSim: https://opensim.stanford.edu/
- glTF: https://www.khronos.org/gltf/
- OpenUSD: https://openusd.org/
- MCAP: https://mcap.dev/
- KINEKIT Global (name collision): https://kinekit-global.com/
- Chant KinesicsKit (similar name / related historical movement-tracking product): https://www.chant.net/Products/KinesicsKit

**Maturity statement:** KineKit is a concept and research specification only. No source code, schema, executable, UI, package, sensor integration, dataset, build, test, benchmark or deployment is claimed to exist.
