# WGRP-003 — GNU Guix Semantic Inventory Architecture

**Programme:** WARENA × GNU Guix Research and Engineering Programme  
**Status:** RESEARCH SPECIFICATION — IMPLEMENTATION PENDING  
**Priority:** P0  
**Depends on:** WGRP-002

## 1. Purpose

Specify a revision-specific inventory pipeline that distinguishes source declarations from resolved Guix objects. The inventory must be auditable, repeatable and explicit about incomplete discovery.

The design is not an assertion that an extractor exists or has been run.

## 2. Two complementary discovery layers

WARENA requires both:

- **Static source inventory:** files, module declarations, imports, exports, syntactic forms, source positions and candidate declarations.
- **Semantic inventory:** resolved module interfaces, exported bindings, actual package/service objects, aliases, re-exports and object relationships.

Static analysis is auditable and can inspect code without importing it. Semantic inspection resolves runtime objects but may execute module code. Neither layer replaces the other.

## 3. Pipeline

1. Accept only a source tree with an authenticated immutable baseline (WGRP-002).
2. Enumerate source files deterministically and record hashes.
3. Parse Scheme forms without evaluating them.
4. Record module names, imports, exports and source locations.
5. Identify candidate package and service declarations.
6. Expand or introspect selected forms only in a constrained environment.
7. Resolve module interfaces and exported bindings.
8. Classify objects using Guix/Guile predicates and supported public interfaces.
9. Preserve binding identity separately from object identity.
10. Reconcile static candidates with semantic discoveries.
11. Emit unresolved, skipped, failed and unsupported cases.
12. Generate deterministic JSON and SQLite outputs with baseline provenance.

## 4. Safety boundary

Module loading and macro expansion can execute code. Do not import an unaudited source tree in an unrestricted user environment or with privileged host access.

The implementation design must include:

- disposable, unprivileged execution environment;
- restricted filesystem and network access;
- explicit module search path;
- pinned Guile and Guix runtime;
- resource limits and execution timeouts;
- logs of every module loaded and operation performed;
- no implicit substitute trust changes;
- no writes to the host Guix profile or system configuration.

Static parsing should run before any semantic loading. Runtime introspection must be an explicit, logged stage.

## 5. Package inventory semantics

Record at least:

- exported binding name;
- exporting module and defining module, when distinguishable;
- source file and source position;
- package object identity within the extraction run;
- package name and version;
- source object and source provenance;
- ordinary, native and propagated inputs;
- build-system identity;
- declared supported systems;
- license and homepage when present;
- inheritance/transform relationships where resolvable;
- alias, re-export and deprecation indicators;
- extraction status and evidence.

Count separately:
1. exported package bindings;
2. unique resolved package objects;
3. source-level candidate declarations;
4. unresolved or unclassified candidates.

Do not treat these totals as equivalent. Object identity is run-local unless a stable semantic identity is deliberately defined; do not persist process memory addresses as stable identifiers.

## 6. Service inventory semantics

Service types are not synonymous with Shepherd daemons. The inventory must preserve service-type identity, configuration semantics and extension relationships.

Classify domains independently:
- Guix System services;
- Guix Home services;
- shared or infrastructure-level service definitions, where applicable.

Record exported binding, defining module, source position, service-type name, default value, extension targets, composition and extension procedures when introspectable, configuration record identity and deprecation information.

An extension edge must retain its source service type, target service type and the identity/provenance of the extension procedure. Do not flatten service composition into a simple daemon list.

## 7. Guile analysis techniques

Evaluate these techniques against the pinned Guile version rather than assuming identical behaviour across versions:

| Technique | Role | Limitation |
|---|---|---|
| Scheme reader | Parse source forms | Does not resolve computed semantics |
| Static module analysis | Discover imports/exports | May miss generated interfaces |
| Macro expansion / Tree-IL | Inspect expanded structure and source properties | Expansion context and evaluation safety |
| Module reflection | Resolve interfaces and bindings | Loading modules can execute code |
| Guix object predicates/accessors | Classify package and service objects | Runtime/version-specific API surface |

Prefer existing Guix package discovery and service registration facilities where they provide the required semantics. Confirm exact API names and contracts against the selected source revision before implementation; do not hard-code assumptions from a different release.

## 8. Reconciliation and completeness

Every candidate declaration must end in one explicit state:

- resolved;
- alias/re-export of another binding;
- duplicate binding to an already counted object;
- intentionally excluded with reason;
- unresolved;
- failed during controlled evaluation;
- unsupported construct;
- not applicable.

A report must include counts for each state and list the evidence paths. Never silently discard failures or label an incomplete run complete.

## 9. Output model

Recommended outputs:

- JSON: portable, revision-bound interchange.
- SQLite: queryable normalized inventory and relationship tables.
- CSV: flat reporting exports, not the authoritative graph representation.
- Markdown: human-readable summaries and exceptions.

Every record must carry the source baseline ID, extraction version, timestamp and provenance. Generated outputs should be deterministic apart from explicitly recorded observation metadata.

## 10. Acceptance tests

Fixtures must cover multiple definitions per module, aliases, re-exports, inherited packages, macro-generated declarations, unresolved bindings, System and Home service types, multiple service extensions and source-location preservation.

Acceptance requires:
- stable repeated results on the same pinned environment;
- no unreported candidate loss;
- binding/object deduplication correctness;
- provenance for resolved and unresolved cases;
- explicit runtime isolation;
- schema validation;
- a machine-readable exception report.

## 11. Non-claims

No extractor implementation, package totals, service totals, build results or runtime qualification are claimed by this specification.

**Design rule:** discover declarations statically; resolve semantics under controlled conditions; preserve every discrepancy.
