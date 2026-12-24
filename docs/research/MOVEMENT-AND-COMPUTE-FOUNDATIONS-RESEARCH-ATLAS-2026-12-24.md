# Movement + Compute — Foundations, Research Atlas and Programme Record

**Research cut-off:** 24 December 2026  
**Status:** CONSOLIDATED RESEARCH / PROPOSED PROGRAMME ARCHITECTURE  
**Authority:** FELOH — research authorship, intellectual direction and governance  
**Systems research:** WARENA  
**Embodied and creative practice:** GENJE ZA WARENA  
**Specialist programme:** KINETOGRAPHY LAB  
**Reflective/spatial research:** IKAI  
**Collaboration programme:** MOVEMENT CODE  
**Toolkit concept:** KineKit (working title; naming clearance unresolved)

> This document consolidates the Movement + Compute work developed in the 24 December 2026 research conversations. It is a research baseline and architecture proposal, not evidence of a completed product, implementation, deployment, validated model, institutional partnership or participant study.

## 1. Executive synthesis

**Movement + Compute** is the proposed umbrella research and practice domain for studying and developing computational methods that understand, represent, process, create and interact with movement across human, biological, cultural, artistic, physical and machine systems.

It is situated within the established international field of **Movement Computing**, represented by the MOCO (International Conference on Movement and Computing) community. Movement + Compute is not a claim to have invented that field. It is a broader organising programme that connects its computational research with formal movement notation, embodied practice, African movement knowledge, reflective computing, creative computation and sovereign infrastructure.

Three complementary propositions organise the domain:

1. **Computing movement** — movement is the subject of computation: capture, representation, analysis, comparison, simulation, reconstruction, generation and preservation.
2. **Computing through movement** — movement is an input, medium or organising principle for interaction, control, performance and creative systems.
3. **Movement as computation** — bodily coordination, perception, adaptation, rhythm and collective interaction may be studied as information-processing phenomena. This is a theoretical research direction, not a claim that all movement is reducible to computation.

Movement is simultaneously physical activity, embodied knowledge, cultural practice, expression, communication, interaction and measurable change. A computational representation can illuminate some aspects while omitting others. No sensor, model, notation or data format is the authority on what a movement means.

## 2. Terminology and boundaries

| Term | Meaning | Boundary |
|---|---|---|
| Movement + Compute | Umbrella research/practice programme | Proposed organising concept |
| Movement Computing | Established interdisciplinary research and creative field | Not newly invented by this programme |
| Computational movement | Methods and systems for representing, analysing, simulating or generating movement | A technical activity, not a single discipline |
| Embodied computing | Computation involving bodily experience, action and situated interaction | Not synonymous with pose estimation |
| Kinetography Laban / Labanotation | Formal movement notation tradition | Not a general-purpose motion-capture format |
| Laban Movement Analysis (LMA) | Framework for observing and analysing movement through Body, Effort, Shape and Space | Not a complete notation system |
| Bartenieff Fundamentals | Related embodied movement practice | Not a data schema |
| Movement Intermediate Representation (MIR) | Proposed neutral computational model linking multiple representations and evidence | Not an adopted international standard |
| KINETOGRAPHY LAB | Specialist programme for notation, movement knowledge, computational notation and preservation | Not a commercial enterprise |
| MOVEMENT CODE | Developer/creative collaboration and learning programme | Not a software product |
| KineKit | Proposed toolkit/workbench concept for practical movement research workflows | Working name only; not implemented or name-cleared |

**Kinematics** describes motion (position, velocity, acceleration) without requiring an account of the forces producing it. **Kinetics** studies forces and torques. **Kinetography** is a formal notation tradition. These terms must not be interchanged.

A domain model defines concepts; a schema structures them; a file format encodes them; a container packages files; a protocol transports data; a database supports indexing and querying; a renderer presents a representation. A single system may use several of these layers without collapsing their responsibilities.

## 3. Research foundations and disciplinary map

Movement + Compute is transdisciplinary. Its research map includes:

### 3.1 Movement, dance and performance
- Choreography, improvisation, dance studies, theatre, performance studies.
- Movement notation and score interpretation.
- Dance ethnography, oral transmission, repertoire reconstruction and pedagogy.
- Rhythm, musicality, timing, phrasing, ensemble coordination and audience interaction.
- Creative coding, live performance, generative sound and visual systems.

### 3.2 Human movement and physical sciences
- Biomechanics, kinesiology, motor control, gait and locomotion.
- Sports science, physical activity and ergonomics.
- Neuroscience and embodied cognition.
- Rehabilitation and clinical movement research, subject to clinical validation and professional governance.
- Physics, dynamics, contact, balance, force and energy.

### 3.3 Computing and engineering
- Computer vision, pose estimation, motion capture and tracking.
- Signal processing, time-series analysis and functional data analysis.
- Machine learning, classification, segmentation, similarity and generation.
- Robotics, control systems, simulation and human-robot interaction.
- HCI, interaction design, accessibility and ubiquitous computing.
- Graphics, animation, spatial computing, XR and digital twins.
- Databases, data engineering, preservation and reproducible computing.

### 3.4 Cultural, historical and social research
- Anthropology, ethnomusicology, cultural studies and African studies.
- Indigenous and community knowledge governance.
- Archives, oral histories, repertoire documentation and intellectual property.
- Disability studies, inclusive movement practice and accessible interaction.
- Political economy of data, platform extraction, attribution and benefit-sharing.

### 3.5 Mathematical and computational foundations
- Geometry and coordinate transformations.
- Linear algebra and rigid-body transformations.
- Calculus, differential equations and dynamical systems.
- Signal processing and sampling theory.
- Probability, statistics, uncertainty and measurement theory.
- Graph theory and network analysis.
- Topology and configuration spaces.
- Information theory and coding.
- Control theory and state estimation.
- Optimisation and numerical methods.
- Machine learning and functional data analysis.

These are foundations to draw upon when the question requires them, not a mandate to make every project mathematically elaborate.

## 4. A multidimensional movement model

A useful research model distinguishes at least nine dimensions:

1. **Body** — body parts, segments, articulations, support and body organisation.
2. **Space** — location, direction, orientation, pathways, levels, personal and shared space.
3. **Time** — onset, duration, tempo, rhythm, phrasing, simultaneity, sequence and pause.
4. **Dynamics** — force, acceleration, weight, effort, flow and energy, with explicit distinction between measured and interpreted quantities.
5. **Action** — steps, gestures, turns, jumps, transfers, locomotion, stillness and transitions.
6. **Quality** — expressive or qualitative characteristics, including LMA Effort and Shape descriptions.
7. **Relation** — relations between body parts, performers, objects, sound, environment and audience.
8. **Meaning** — participant-authored, practitioner-interpreted, culturally situated or contested meanings.
9. **Context** — place, history, purpose, tradition, social setting, conditions, permissions and provenance.

Not every dimension is directly measurable. A camera may estimate a joint location; a force plate may measure ground-reaction force; a notator may encode a movement phrase; a dancer may explain its meaning. These are different evidence classes.

## 5. Movement representation: plural, linked, non-equivalent

### 5.1 Formal notation traditions

| System | Primary strength | Caution |
|---|---|---|
| Kinetography Laban / Labanotation | Broad body movement notation, spatial and temporal organisation, support and movement relationships | Requires formal orthographic knowledge; not a sensor measurement |
| Benesh Movement Notation | Established professional dance/choreology practice, especially ballet and repertoire | Different grammar and representational conventions |
| Eshkol-Wachman Movement Notation | Articulated segments and geometrically specified directions | Requires its own body model and notation literacy |
| Sutton Movement Writing systems | Cross-domain writing systems including SignWriting and DanceWriting | System-specific scope and conventions |
| Motif Description | Selective, simplified Laban-derived movement ideas | Not a substitute for full Kinetography |
| Feuillet and Stepanov traditions | Historical dance notation and repertoire evidence | Historically situated notation conventions |

LMA (Body, Effort, Shape, Space) is an analytical framework, not a complete notation system. Bartenieff Fundamentals is an embodied practice, not a competing file format. Motion capture is measured or estimated movement evidence, not semantic notation.

### 5.2 Kinetography Laban research foundations

The historical and technical research line includes:
- Rudolf Laban — movement theory, spatial thinking and notation.
- Albrecht Knust — systematisation and orthographic development.
- Lisa Ullmann — preservation, education and dissemination.
- Ann Hutchinson Guest — modern exposition, notation teaching and documentation.
- Jacqueline Challet-Haas — notation grammar and technical instruction.
- János Fügedi — Kinetography and traditional dance documentation.
- Vera Maletic — Laban's theoretical and historical development.

The International Council of Kinetography Laban (ICKL), founded in 1959, is an important institutional reference for orthography and international notation practice. Institutional rules and current orthographic decisions should be checked against ICKL publications rather than inferred from symbol illustrations alone.

Frequently introduced fundamentals include direction, body part, level and duration. A score is conventionally read upward from the bottom; body-part columns are organised around a central staff. Full notation grammar includes support and weight transfer, steps, gestures, jumps, turns, simultaneity, transitions, spatial pathways, modifiers and other formal relationships. Introductory symbol recognition is not mastery of the system.

### 5.3 Digital notation tools and open questions

- **LabanWriter** is a historic Macintosh Labanotation editor with a large symbol set. Ohio State's current resource page describes version 4.7.2 as requiring macOS 10.12.3 or earlier; it is valuable for historical compatibility and corpus investigation, but should not be assumed to be a viable modern platform.
- **KineScribe** is an iPad application for reading and editing structured Labanotation, Motif and Language of Dance scores. It is an important reference for touch interaction, contextual symbol editing and notation pedagogy.
- **StreamingLaban** is a research proposal concerning chronological encoding and real-time transmission; it is a research lead, not an adopted international standard.
- **LabanXML / MovementXML** and any Microsoft-associated Labanotation software or suite require exact product identity, source, schema, export behaviour, licensing and maintenance verification before technical adoption. Do not conflate a notation suite with Microsoft Kinect, Kinect SDK or Kinect movement-tracking products.
- The Knotation research line explores pen-based choreographic sketching, personal notation, timelines and floor plans; it should be assessed as a complementary authoring approach, not assumed to encode formal Kinetography.

A digital notation engine must model semantic symbol roles, body-part tracks, duration, direction, modifiers and relations. A page-layout editor that places glyphs is not automatically a notation parser, validator or semantic engine.

### 5.4 Historical and scholarly source set

Starting bibliography:
- Rudolf Laban, *Schrifttanz* (1928).
- Rudolf Laban, *Principles of Dance and Movement Notation* (1954).
- Ann Hutchinson Guest, *Labanotation: The System of Analyzing and Recording Movement* (4th ed., 2005).
- Christine Eckerle, *An Introduction to Kinetography Laban* (1997).
- Jacqueline Challet-Haas, *Grammaire de la notation Laban*.
- Albrecht Knust, *Abriss der Kinetographie Laban*.
- Vera Maletic, *Body—Space—Expression*.
- Hutchinson Guest and Rob Van Haarst, *Canon Forms* and *Shape, Design, Trace Patterns*.
- Dick McCaw (ed.), *The Art of Movement: Rudolf Laban's Unpublished Writings* (2024).
- Nicolás Salazar Sutil, *Motion and Representation: The Language of Human Movement* (MIT Press, 2015).

Research institutions and archives to consult:
- International Council of Kinetography Laban (ICKL).
- University of Surrey — National Resource Centre for Dance / Rudolf Laban Archive.
- Trinity Laban — Laban Library & Archive and Valerie Preston-Dunlop collection.
- University of Leeds Special Collections — John Hodgson and Dick McCaw Laban-related collections.
- ICKL proceedings and textbook bibliography.

The reported ICKL score bibliography containing more than 3,000 dance and non-dance transcription references is a discovery lead; confirm edition, coverage and access directly before using the count in formal claims.

## 6. Movement data: classes, formats and interchange

Do not choose one universal file format. Preserve source material and link representations through explicit metadata and provenance.

### 6.1 Data classes
1. Human/contextual records: participant-defined descriptors, body-model assumptions, cultural and social context, permissions.
2. Observational records: video, audio, photographs, field notes and human annotation.
3. Kinematic/spatial records: positions, joint landmarks, trajectories, orientations, velocity and acceleration.
4. Physical measurement records: force, torque, pressure, EMG, inertial signals and other instrument readings.
5. Semantic/notational records: movement events, Kinetography, LMA observations, gesture descriptions and participant interpretations.
6. Creative/computational records: choreographic scores, animation, simulations, generative systems and interactive performance states.
7. Evidence/governance records: provenance, author, method, calibration, confidence, correction, consent, rights and retention.

### 6.2 Format families and likely roles

| Format / technology | Suitable role | Important limitation |
|---|---|---|
| MP4 / MKV / WebM | Video evidence and review | Container/codec choices, frame timing and compression affect evidence |
| WAV / FLAC | Audio masters and analysis | Sample rate, bit depth, channel mapping and clock alignment matter |
| JPEG / PNG / TIFF / OpenEXR | Still images and image sequences | Colour space, bit depth and compression differ |
| CSV / TSV | Tabular observations and simple measurements | Weak typing and metadata unless carefully specified |
| JSON + JSON Schema | Interchange and structured event data | Schema does not itself establish movement semantics |
| SQLite | Local indexing and transactional records | Database is not an archival interchange format |
| C3D | Synchronized 3D point and analog measurement data | Primarily physical/motion-analysis data, not choreography semantics |
| BVH | Hierarchical skeletal animation/motion data | Skeleton and channel conventions vary; limited context |
| TRC / MOT / STO | Motion trajectories and OpenSim workflows | Workflow-specific semantics and metadata |
| FBX | DCC and animation interchange | Proprietary format; implementation compatibility varies |
| glTF / GLB | Efficient 3D asset and animation delivery | Not a full research corpus or semantic movement ontology |
| OpenUSD | Composable 3D scene description and production interchange | Not a motion-capture measurement standard or runtime |
| EAF (ELAN) | Time-aligned annotation tiers | Annotation model, not full movement kinematics |
| WebVTT | Timed captions and simple event overlays | Limited for complex movement semantics |
| MCAP | Timestamped robotics/sensor streams and replay | Transport/logging container, not a movement ontology |
| HDF5 / NetCDF / Parquet | Large scientific arrays, datasets and analytical tables | Require governance and schema conventions |
| SVG / PDF | Human-readable notation and publication | Visual output alone may not preserve editable semantics |
| OSC / MIDI | Real-time creative control and event transport | Not archival movement representations |
| ROS 2 bags | Robotics and sensor-stream recording | Middleware/ecosystem-specific |

C3D's public specification describes a format for 3D coordinates and analog data in a single trial file, including measurement parameters and linked sample rates. It is a strong candidate for laboratory biomechanics and instrumented capture, not a substitute for Labanotation or a cultural archive.

### 6.3 Synchronisation and coordinate integrity

Every multi-stream session must account for:
- clock source, clock drift and timestamp origin;
- frame/sample rates and dropped frames;
- calibration and sensor placement;
- coordinate frame identity, handedness, axes and units;
- skeleton topology and joint naming;
- measurement residuals, confidence and uncertainty;
- missing data, occlusion and interpolation;
- transformations, resampling and information loss.

Conversion records must state what was preserved, transformed, estimated, omitted or lost. A conversion that appears visually plausible is not necessarily semantically or scientifically faithful.

## 7. Movement Intermediate Representation (MIR)

MIR is a proposed domain-independent computational representation to link, not flatten, movement records.

### 7.1 Required concepts
- Session, work, phrase and event identifiers.
- Performer/body references using explicit, non-identifying or participant-controlled identifiers.
- Body model and topology references.
- Named coordinate frames, units and transform provenance.
- Temporal instants, intervals, sequence, overlap and simultaneity.
- Actions, support, contact, transitions and relations.
- Notation assertions with system name, version, source score and symbol-level references.
- Measurement observations with device, method, calibration, units and uncertainty.
- Annotation and interpretation with author, role, timestamp and correction history.
- Links to source video/audio/image and exact time ranges.
- Context, provenance, rights, consent, access policy and retention.
- Transformation records, software version, parameters and known information loss.

### 7.2 Core design rule

An event can be linked to a video interval, a Kinetography score segment, a skeleton trajectory, a force measurement and a dancer's own description. The links do not make those records equivalent. MIR should preserve disagreement, uncertainty and multiple interpretations.

### 7.3 Data governance
- Raw sensor streams, derived estimates, human annotations and authored interpretations are separate record types.
- The participant or knowledge-holder may correct, annotate, restrict, export or withdraw records subject to documented archival/legal constraints.
- Consent to record is not blanket consent to publish, train models, commercialise or redistribute.
- Access restrictions and cultural protocols must be machine-readable where feasible and human-readable at all times.
- No default biometric identity, emotion, personality, health or capability inference.

## 8. Eight capabilities of Movement + Compute

1. **Capture** — observe movement with cameras, IMUs, depth sensors, force plates, wearables or human observation.
2. **Representation** — encode movement through notation, trajectories, events, annotations, scores and scene data.
3. **Analysis** — compare, segment, describe and investigate movement with explicit evidence and uncertainty.
4. **Interaction** — use movement to interact with systems and use systems to support movement practice.
5. **Simulation** — model body, environment, contact, dynamics and spatial relationships.
6. **Generation** — create choreographic, animated, musical, visual or interactive movement structures.
7. **Embodiment** — support learning, rehearsal, performance, reflection and physical practice.
8. **Memory** — preserve movement records, versions, context, provenance, rights and future interpretability.

These are capabilities, not a compulsory pipeline. A project may begin with manual notation and preservation without using cameras or AI.

## 9. Computational methods and technology landscape

### 9.1 Capture and observation
Candidate research tools: OpenCV, MediaPipe, MMPose, OpenPose and depth/IMU systems. Selection depends on licence, target hardware, model provenance, offline operation, calibration, data access and validation. Pose estimation output is a model estimate, not ground truth.

### 9.2 Annotation and notation
Candidate tools: ELAN, BORIS, Praat (audio/phonetic analysis), Kinetography Laban tools, KineScribe (as a reference), and custom notation interfaces only where mature upstream tools do not meet a demonstrated need.

### 9.3 Scientific computation
Python, NumPy, SciPy, pandas, R and domain-specific biomechanics tools are candidates. Functional data analysis should be considered when movement trajectories are time-varying functions; reducing every phrase to a single average or fixed feature vector can erase timing and variation.

### 9.4 Graphics, animation and simulation
Blender, OpenUSD, glTF, OpenSim and Godot are distinct tools with distinct responsibilities. Blender is an authoring and reconstruction environment; glTF is a delivery/interchange format; USD is a scene composition ecosystem; OpenSim is a musculoskeletal modelling/simulation platform; Godot is an interactive application engine. None is a universal movement data model.

### 9.5 Robotics and spatial interaction
ROS 2 and MCAP may support robotics/sensor workflows. OpenXR and Monado are relevant to XR application/runtime interoperability. IKAI's reflective spatial research retains separate physical, mirror, reflected, sensor and virtual coordinate frames. XR is optional, not a prerequisite for Movement + Compute.

### 9.6 Creative computation
SuperCollider, TidalCycles, Pure Data, Csound, Hydra, Processing and Blender can support movement-driven sound, visuals, generative scores and performance. OSC and MIDI are useful real-time interfaces, not archival formats.

### 9.7 Systems and preservation
GNU/Linux, GNU Guix, C23, Guile, SQLite, Git, BagIt, checksums and documented open formats are candidate foundations. WARENA's engineering policy is libre-first, local-first, native-first where appropriate, reproducible and CPU-first where feasible. A package being available does not prove integration or hardware qualification.

No tool in this section is claimed to be installed, selected, built, benchmarked or validated for this programme.

## 10. African Movement Computing

African Movement Computing is a research priority, not a dataset acquisition strategy. Movement knowledge can be embodied, oral, collective, contextual, place-specific and transmitted through practice. Digitisation can preserve evidence while also changing, abstracting or extracting the knowledge.

Research questions:
- How are movement vocabularies named, taught, adapted and contested?
- How do rhythm, music, call-and-response, terrain, clothing, instruments and social relations shape movement?
- Who has authority to describe a movement and approve its classification?
- How are improvisation, variation, lineage and local terminology preserved?
- What may be recorded, accessed, published, licensed or used in model training?
- How are attribution, benefit-sharing and community access governed?
- How do disability, age, gender, body diversity and local practice affect capture and representation?

Computational similarity does not establish cultural, historical or genealogical equivalence. A classifier's confusion matrix or embedding neighbourhood is a model-derived relation, not a community-approved taxonomy.

A 2026 ACM paper on Afrogenic dance recognition reports a dataset of 964 videos and 49 dance moves, and describes skeletal features, temporal convolutional classification and graph-based similarity. This is an important technical case study; its model-defined affinities must not be treated as cultural authority or a universal taxonomy. The paper's dataset terms, contributor permissions, licensing, representativeness and reuse conditions require direct review before any reuse.

The Songa Mocap project is a discovery lead for African movement capture assets. Its claimed open-source status, capture pipeline, asset licences, participant consent and release state must be verified from primary project records before adoption.

## 11. MOVEMENT CODE — developers and creatives

MOVEMENT CODE is a proposed collaboration programme bringing together:
- software developers and systems engineers;
- creative technologists and livecoders;
- computer-vision and graphics researchers;
- movement notators and choreographers;
- dancers, performers and educators;
- LMA practitioners and movement researchers;
- sound, visual and spatial artists;
- archivists, historians and cultural practitioners.

Collaborative studios:
1. **Notation Studio** — scores, orthography, semantic models, validation and pedagogy.
2. **Movement Capture Lab** — observation, capture, calibration and data quality.
3. **Creative Coding Lab** — movement-driven sound, visuals and generative performance.
4. **Spatial Performance Lab** — interactive space, projection, XR and physical interfaces.
5. **Movement Archive Lab** — provenance, rights, preservation, reconstruction and access.

Flagship exercise: **One movement phrase, multiple representations.** A practitioner performs; a notator scores; a researcher annotates; a developer encodes events; a 3D artist reconstructs; a sound artist interprets rhythm. Participants compare what each representation reveals, transforms and omits. The exercise must not declare the outputs semantically identical.

## 12. Programme architecture and institutional boundaries

| Domain / programme | Responsibility |
|---|---|
| FELOH | Research authorship, intellectual direction, evidence policy and human governance |
| Movement + Compute | Umbrella domain and research programme |
| WARENA | Computing infrastructure, systems engineering, data architecture, reproducibility and technical qualification |
| KINETOGRAPHY LAB | Formal notation, orthography, computational notation, movement documentation and preservation |
| GENJE ZA WARENA | Embodied creative practice, choreography, Genge, livecoding, sound and performance |
| IKAI | Reflective computing, participant-authored records, mirror interfaces and spatial interaction |
| MOVEMENT CODE | Developer/creative collaboration, education and open contribution |
| KineKit | Proposed toolkit/workbench layer connecting practical research workflows |

NAKEBUSEN remains a separate commercial enterprise and is not the owner of this research programme. Do not create a separate commercial checkout or imply that WARENA, IKAI, GENJE or KINETOGRAPHY LAB is a shop.

## 13. KineKit relationship and product boundary

KineKit is proposed as a modular research toolkit/workbench concept. It should support the workflow **Observe · Annotate · Notate · Relate · Explore · Preserve**. It is not a new notation system, a motion-capture algorithm, a universal database or an autonomous movement judge.

Its initial role should be to integrate existing tools and provide reliable project structure, metadata, provenance, preview, validation and export. The KineKit technical concept is documented separately in [KineKit — Toolkit and Workbench Architecture](WARENA-KINEKIT-TOOLKIT-AND-WORKBENCH-ARCHITECTURE-2026-12-24.md).

**Naming caution:** web discovery found existing commercial use of KINEKIT for physiotherapy equipment, the similarly named KinesicsKit movement-tracking product, and unrelated software using Kinikit/KinKit naming. No legal trademark clearance has been performed. KineKit is therefore a working title only; do not publish it as a cleared brand, register domains, or imply affiliation with those products.

## 14. Research workstreams

| ID | Workstream | Core questions / outputs |
|---|---|---|
| MC-01 | Foundations of Movement Computing | Concepts, history, field map, epistemology |
| MC-02 | Movement Mathematics | Geometry, dynamics, time-series, uncertainty, functional data analysis |
| MC-03 | Movement Data | Data model, synchronisation, formats, provenance and interchange |
| MC-04 | Movement Notation | Kinetography, Benesh, Eshkol-Wachman, Sutton and digital notation |
| MC-05 | Movement Intelligence | Segmentation, recognition, similarity, generation and evaluation |
| MC-06 | Embodied Interaction | HCI, accessible interaction, agency and feedback |
| MC-07 | Creative Computation | Choreography, livecoding, sound, visual and generative systems |
| MC-08 | Spatial Movement | Tracking, mapping, simulation, XR and reflective spatial interfaces |
| MC-09 | Movement Archives | Preservation, reconstruction, rights, access and long-term integrity |
| MC-10 | African Movement Computing | Community governance, terminology, context and cultural protocols |
| MC-11 | Movement Economics | Labour, authorship, attribution, licensing, benefit-sharing and platform power |
| MC-12 | Movement Education | Notation literacy, embodied learning, creative coding and developer education |

KINETOGRAPHY LAB's detailed dossiers:
- KL-R01 Historical foundations.
- KL-R02 Orthography and grammar.
- KL-R03 Score corpus and archival sources.
- KL-R04 Digital notation systems.
- KL-R05 Computational notation and semantic engines.
- KL-R06 Movement reconstruction.
- KL-R07 Pedagogy and notation literacy.
- KL-R08 Cultural movement research.
- KL-R09 Preservation and rights.

## 15. First experiments and staged research

1. **Notation round-trip:** encode a short, human-notated phrase; render and reopen it; compare semantic content against the source score.
2. **Evidence-linked annotation:** link manually authored movement events to precise video/audio intervals without automatic interpretation.
3. **Pose-estimation audit:** compare estimated landmarks with human-reviewed annotations; document occlusion, body diversity, uncertainty and failure modes.
4. **Movement-to-sound/visuals:** map selected, participant-approved movement features to OSC, SuperCollider or Hydra; retain human creative control.
5. **Reconstruction comparison:** represent one phrase in Kinetography, event data, skeletal animation and prose; document transformations and information loss.
6. **Community-governed documentation:** co-design a small movement record with practitioners, including terminology, consent, attribution, access and reuse restrictions.

Start with synthetic examples and manual records. Sensors, AI and XR are not prerequisites.

## 16. Evaluation and decision gates

| Gate | Evidence required | No-go condition |
|---|---|---|
| G0 — Domain | Definitions, scope and stakeholder authority | Treating all movement as one data class |
| G1 — Sources | Primary-source bibliography, rights and provenance | Untraceable sources or unverified claims |
| G2 — Semantics | Reviewed domain model and notation distinctions | Treating glyphs, pose vectors and meanings as equivalent |
| G3 — Data | Timestamp, units, coordinate frames, uncertainty and metadata tests | Ambiguous units, clocks or skeleton conventions |
| G4 — Interchange | Round-trip tests and loss reports | Silent loss or undocumented transformations |
| G5 — Human practice | Practitioner review, correction and interpretive authority | Automated system overrides practitioner |
| G6 — Governance | Consent, purpose, retention, access, attribution and reuse rules | Blanket consent or unrestricted training rights |
| G7 — Reproducibility | Exact versions, sources, build/test records and datasets | Unrepeatable or untraceable results |
| G8 — Prototype | Defined workflow, acceptance criteria and rollback | Building a large platform before validating the core use case |

Maturity vocabulary: **RESEARCHED** (sources reviewed), **PROPOSED** (design articulated), **PROTOTYPED** (working experimental artifact), **IMPLEMENTED** (integrated code), **TESTED** (test evidence), **VALIDATED** (criteria and representative conditions met), **DEPLOYED** (operational use with accountable owner). Do not collapse these states into “supported”.

## 17. Non-negotiable principles

- Human authority and participant authorship.
- AI suggests; the human decides.
- Multiple representations; no universal movement format.
- Context and cultural authority matter.
- Distinguish observation, measurement, estimation, annotation, interpretation and meaning.
- Preserve uncertainty and disagreement.
- Consent is purpose-specific; recording does not imply publication or model-training rights.
- Local-first and data sovereignty where feasible.
- Reproducibility, provenance and durable export.
- Accessibility across body types, abilities, environments and cultures.
- No face identification, emotion inference, beauty scoring, identity inference, capability ranking or covert profiling.
- No autonomous cultural classification or movement ownership claims.
- Embodiment and practice are not reducible to immersion or analytics.

## 18. Open questions and unresolved research

1. Which precise Kinetography orthography and notation version will form the first validator's normative reference?
2. Which licensed score examples can be used for test fixtures and redistribution?
3. What are the authoritative schemas and export behaviours of LabanXML, MovementXML and the referenced Microsoft-associated notation suite?
4. Which MIR elements should be normative, optional or extension-defined?
5. How should event identity persist across revised annotations and alternate notations?
6. How can uncertainty be represented without creating false precision?
7. Which formats best preserve long-term access to video, audio, score, sensor and contextual records?
8. What is the minimal useful KineKit workflow before any custom capture or inference engine?
9. Which African practitioner communities wish to participate, and what governance structures do they require?
10. What licensing, access and benefit-sharing models are appropriate for community-held movement knowledge?
11. Which parts of the stack can be CPU-first and run offline on modest hardware?
12. How should XR and real-time interaction be integrated without making headsets or cloud services prerequisites?

## 19. Selected source register

### Movement Computing
- MOCO — International Conference on Movement and Computing: https://www.movementcomputing.org/
- MOCO About: https://www.movementcomputing.org/about/
- MOCO proceedings and conference records: https://dl.acm.org/conference/moco

### Notation and archives
- ICKL: https://ickl.org/
- ICKL textbook bibliography: https://ickl.org/resources/textbooks/
- Ohio State — LabanWriter: https://dance.osu.edu/research/dnb/laban-writer
- Ohio State — KineScribe: https://dance.osu.edu/research/dnb/projects/kinescribe
- Reed College — KineScribe: https://www.reed.edu/kinescribe/
- David Ralley — KineScribe development notes: https://www.davidralley.com/kinescribe.html
- University of Surrey — National Resource Centre for Dance: https://www.surrey.ac.uk/library/special-collections/national-resource-centre-dance

### Movement formats and scientific data
- C3D public format documentation: https://www.c3d.org/
- C3D specification: https://www.c3d.org/HTML/Documents/specification.htm
- ELAN: https://archive.mpi.nl/tla/elan
- OpenSim: https://opensim.stanford.edu/
- glTF: https://www.khronos.org/gltf/
- OpenUSD: https://openusd.org/
- MCAP: https://mcap.dev/

### Research and critical perspectives
- Salazar Sutil, *Motion and Representation: The Language of Human Movement*: https://mitpress.mit.edu/9780262029072/motion-and-representation/
- Human movement open-dataset scoping review (ACM DOI): https://doi.org/10.1145/3534970
- Afrogenic dance recognition and analysis, ACM IMX 2026: https://doi.org/10.1145/3788851.3805020
- Osei, *Documenting Ghanaian dances through Labanotation*: https://www.uew.edu.gh/theatre-arts/staff/laosei/publications/29001/detail
- Grim-Feinberg and Wong Santos, *Movement Notation and the Analysis of Embodied Knowledge*: https://jashm.press.uillinois.edu/22.2/grim-feinberg.html

### Existing name references — not endorsements or affiliations
- KINEKIT Global: https://kinekit-global.com/
- Chant KinesicsKit: https://www.chant.net/Products/KinesicsKit
- KineScribe: https://www.reed.edu/kinescribe/

**Evidence status:** The source register is a discovery and verification starting point. Individual releases, licences, data rights, current institutional holdings and product availability must be checked before use. The document does not claim exhaustive literature coverage.

---

**Central proposition:** Movement is not merely something computers observe. It is something humans know, practise, communicate, create and transform. Computation should expand our capacity to understand and work with that knowledge without claiming ownership of its meaning.
