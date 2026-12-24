# GNU/MAVERIK Historical Architecture — Evidence Extraction Notes

**Date:** 24 December 2026  
**Status:** HISTORICAL RESEARCH NOTES; source-level verification pending  
**Scope:** Explain the original system only; no modern successor specification.

## 1. Historical description

The 2001 paper by Hubbold, Cook, Keates, Gibson, Howard, Murta, West and Pettifer describes GNU/MAVERIK as a publicly available VR system forming one component of a complete VR operating system. Its abstract identifies application-aware use of data through a callback mechanism supporting an object-oriented framework of classes, objects and methods.

The 1999 Eurographics education paper describes MAVERIK as a high-level system for creating and managing interactive virtual environments, modular and extensible, and using Mesa as a free OpenGL-like graphics system. A historical package catalogue describes the 6.5 archive as managing graphics and interaction in virtual-reality applications, with Mesa or OpenGL rendering.

These sources establish historical design intent. They do not prove that the term microkernel means an OS microkernel with address-space isolation, message-passing IPC or independently protected services. In this context, treat “microkernel” as the authors' VR-system architecture terminology until source and full paper analysis establish its precise boundaries.

## 2. Questions that source inspection must resolve

| Area | Evidence to locate | Why it matters |
|---|---|---|
| Core boundary | Core headers, library targets, module layout | Distinguish kernel/toolkit from demos |
| Object model | Class/object structures, registration APIs | Understand application extension model |
| Callback model | Callback types, registration and dispatch | Reconstruct interaction lifecycle |
| Application data | User-data pointers and ownership conventions | Memory safety and application awareness |
| Spatial representation | Transform, geometry and spatial-query code | Understand scene organization |
| Rendering | OpenGL/Mesa calls and renderer abstraction | Identify legacy API coupling |
| Input | Event loop and input handlers | Determine portability |
| Window system | Xlib/GLX or other backend code | Identify platform constraints |
| Timing | Frame loop, timers, synchronization | Runtime behavior and performance |
| Lifecycle | Initialization, teardown and resource ownership | Reliable embedding and shutdown |

## 3. Preserve the historical model

The revival should avoid retroactively imposing modern terms on the original source. Record original component names, APIs and abstractions first. A separate mapping may explain how a historical concept corresponds to a modern category, but must retain both labels and note any mismatch.

Do not assume:
- MAVERIK is a general-purpose OS kernel;
- DEVA3 is a separate installable package;
- the original code supports OpenXR;
- a renderer abstraction exists merely because Mesa/OpenGL are mentioned;
- every demo is source-rebuildable or redistributable;
- historical callback semantics are thread-safe.

## 4. DEVA relationship boundary

DEVA is the higher-level distributed virtual-environment research lineage associated with MAVERIK. DEVA3 is associated with the title of a 2000 architecture paper. They are contextual research references, not part of this historical MAVERIK 6.5 source revival unless the recovered source distribution proves bundled integration. This programme does not revive DEVA or DEVA3.

## 5. Sources

- 2001 paper: https://doi.org/10.1162/105474601750182298
- University of Manchester research record: https://research.manchester.ac.uk/en/publications/gnumaverik-a-microkernel-for-large-scale-virtual-environments/
- 1999 Eurographics digital library record: https://diglib.eg.org/items/08ded232-2532-4fa8-b951-9bd19cc96d4c
- GNU archive: https://ftp.gnu.org/gnu/maverik/
- Fossies archive catalogue: https://fossies.org/linux/misc/old/maverik-6.5.tar.gz/index_sa.html

Source-level claims must be added only after original source recovery, with file path and line evidence.
