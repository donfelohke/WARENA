# WGRP-004 — GNU Guix Package and Service Inventory Schema

**Programme:** WARENA × GNU Guix Research and Engineering Programme  
**Status:** DATA SPECIFICATION — IMPLEMENTATION PENDING  
**Priority:** P0  
**Depends on:** WGRP-002 and WGRP-003

## 1. Purpose

Define a normalized, provenance-preserving data model for Guix package bindings, unique package objects, service types, extension relationships and qualification observations.

This is a logical schema. It does not claim that an inventory database has been generated.

## 2. Identity model

Do not conflate:
- source declaration;
- exported binding;
- resolved runtime object;
- package/service domain entity;
- build derivation;
- build or runtime observation.

A binding can alias another binding or resolve to the same object. An object may be exported by multiple modules. Keep these relationships explicit.

## 3. Core entities

| Entity | Purpose | Important fields |
|---|---|---|
| baseline | Immutable source identity | repository, commit, tree, trust evidence |
| extraction_run | Reproducible analysis execution | tool versions, environment, timestamp |
| source_file | Revision-bound source file | path, content hash |
| module | Scheme module | module name, source file |
| binding | Exported identifier | name, exporting module, defining module |
| declaration | Static source candidate | syntax kind, location, parse status |
| package_object | Unique resolved package object | run-local object key, name, version |
| package_binding | Binding-to-package relationship | binding ID, package object ID, alias status |
| package_input | Dependency relationship | package, input kind, input reference |
| package_system | Declared platform support | package, system, declaration evidence |
| service_type | Resolved service type | name, domain, configuration metadata |
| service_binding | Binding-to-service relationship | binding ID, service type ID |
| service_extension | Directed extension relationship | source type, target type, procedure provenance |
| derivation | Build derivation | drv path/hash, system, target |
| qualification | Test/build observation | subject, dimension, status, environment |
| substitute_observation | Cache observation | derivation/output, server, timestamp, signature result |
| evidence_artifact | Retained evidence | path, media type, digest, collection method |

## 4. Qualification dimensions

Keep these independent:

1. definition discovery;
2. declared system support;
3. derivation generation;
4. build execution;
5. runtime execution;
6. test result;
7. substitute availability;
8. substitute signature verification;
9. reproducibility comparison.

A PASS in one dimension must not automatically imply a PASS in another.

Recommended statuses: PASS, PARTIAL, FAIL, UNTESTED, NOT_APPLICABLE, UNRESOLVED, SKIPPED, ERROR.

Each observation records exact baseline, host system, target system, Guix/Guile versions, command or test identifier, timestamp, exit status and evidence references.

## 5. Relationship semantics

- Package inputs are typed edges, not an undifferentiated dependency list.
- Service extensions are directed edges with procedure provenance.
- Binding aliases and re-exports are binding relationships, not duplicate package objects.
- Derivations are build artifacts associated with package objects and a specific build context.
- Substitutes are observations against named servers at a particular time, not intrinsic package properties.
- Runtime results are tied to the environment in which the test ran.

## 6. SQLite implementation guidance

Use foreign keys and explicit uniqueness constraints. Suggested indexes include:
- baseline commit/tree;
- source file path and digest;
- module name;
- binding name and module;
- package name/version;
- service domain/name;
- extension source/target;
- qualification subject/dimension/status;
- observation timestamp.

Store structured metadata in normalized columns where queried frequently. JSON columns may be used for versioned, less frequently queried details, but should not replace core relational identity or graph edges.

Enable foreign-key enforcement. Use transactions for each extraction run. Never overwrite prior qualification observations; append new observations and associate them with their baseline.

## 7. JSON interchange

JSON export must include a schema version and baseline identity. Arrays should be deterministically ordered by stable identifiers. Do not serialize Guile memory addresses as persistent IDs.

Suggested top-level structure:

~~~json
{
  "schema_version": "0.1",
  "baseline_id": "PENDING",
  "extraction_run_id": "PENDING",
  "packages": [],
  "package_bindings": [],
  "services": [],
  "service_bindings": [],
  "service_extensions": [],
  "qualifications": [],
  "exceptions": [],
  "evidence": []
}
~~~

## 8. Data quality rules

- Every resolved object has at least one provenance path or an explicit provenance exception.
- Every binding references a known module/interface record.
- Every package/service relationship references a record in the same baseline and extraction run.
- No architecture claim exists without declaration or execution evidence.
- No substitute claim exists without named server, query time and result evidence.
- No successful qualification is inferred from missing failure data.
- Incomplete extraction is labelled incomplete.

## 9. Acceptance criteria

- [ ] Schema version declared.
- [ ] Baseline and extraction run identities mandatory.
- [ ] Binding/object distinction represented.
- [ ] Package input kinds preserved.
- [ ] System and Home service domains represented.
- [ ] Service extension graph represented.
- [ ] Qualification dimensions independent.
- [ ] Evidence artifacts hash-addressed.
- [ ] Referential integrity tests pass.
- [ ] Deterministic export test passes.

## 10. Non-claims

This document defines a proposed schema only. No SQLite database, JSON inventory or measured package/service totals are claimed.

**Data principle:** preserve identity, provenance, relationships and uncertainty as first-class records.
