# GNU/MAVERIK Archive Metadata Auditor — Engineering Case Study

**Date:** 26 December 2026  
**Repository:** WARENA  
**Status:** IMPLEMENTED · READ-ONLY TOOL · SYNTHETIC-FIXTURE TESTS PASS  
**Scope:** Metadata inspection of gzip-compressed tar archives; no extraction or execution.

## Problem

Historical GNU/MAVERIK source recovery requires an initial inventory that does not execute or extract an untrusted archive. Before source review, an investigator needs a stable archive digest, a member inventory, file-type and path information, and flags for potentially unsafe archive member paths and link/special-file metadata.

## Constraints

- Python standard library only; no runtime dependency installation.
- Read-only inspection: do not extract or execute archive members.
- Calculate SHA-256 over the complete archive bytes.
- Accept gzip-compressed tar archives; malformed input must return a structured error.
- Emit machine-readable JSON to stdout or a caller-selected output path.
- Do not imply signature verification, malware scanning, source authenticity, safe extraction or build success.

## Design

The command-line tool streams the archive bytes through SHA-256, then iterates tar member metadata using Python's tarfile module. It records regular files, directories, symbolic links, hard links and special files; identifies top-level paths and extensions; records selected documentation/licence candidates; and flags absolute or parent-traversal member paths. The JSON report has a versioned schema identifier and explicit inspection-mode statement.

Exit statuses distinguish a completed inventory (0), a report containing unsafe member paths (1), and an archive parsing or I/O error (2).

## Implementation

- Tool: [maverik-source-audit.py](../../prototypes/maverik-historical/tools/maverik-source-audit.py)
- Tests: [test_maverik_source_audit.py](../../tests/test_maverik_source_audit.py)
- Workflow: repository validation runs the standard-library unittest suite.
- Dependencies: Python standard library only.

Example invocation from the repository root:

```sh
python3 prototypes/maverik-historical/tools/maverik-source-audit.py /path/to/archive.tar.gz
python3 prototypes/maverik-historical/tools/maverik-source-audit.py /path/to/archive.tar.gz --output audit-report.json
python3 -m unittest discover -s tests -v
```

## Verification

The regression suite creates synthetic archives in temporary directories. It checks:

1. archive metadata, member counts, SHA-256 and JSON fields;
2. regular-file, directory, symlink and hard-link inventory;
3. detection and non-zero exit status for a parent-traversal member path;
4. structured output for malformed archive input; and
5. JSON report writing to a selected output file.

The WARENA repository validation workflow passed on the PR head and after merge of the test suite. These tests verify the tool against synthetic fixtures; they do not constitute an audit of an original GNU/MAVERIK archive.

## Results

The tool provides a reproducible, dependency-free first-pass inventory that can be reviewed before any decision to acquire, authenticate or inspect historical source. Its output includes the archive digest and enough metadata to guide a later, separately authorised validation stage.

No benchmark or performance claim is made. No original GNU/MAVERIK archive has been authenticated, extracted, built or executed.

## Limitations

- It does not verify detached signatures, checksums against a trusted source, maintainer identity or chain of custody.
- It does not scan archive payloads for malware or malicious source.
- It records symlink and hard-link metadata but does not validate link targets.
- It does not extract files or prove that a future extraction process is safe.
- It does not qualify a compiler, build system, operating system, microkernel, VR runtime or hardware target.
- Synthetic tests do not prove robustness against every malformed, oversized or resource-exhaustion archive.

## Next steps

1. Preserve provenance for any original archive acquired: source URL or custodian, acquisition date, transport method, byte length and SHA-256.
2. Verify authenticity independently using trusted signatures or checksums where available.
3. Expand synthetic tests for absolute paths, unusual path encodings, link-target traversal, special files, truncated streams and large-member/resource limits.
4. Review the JSON schema and exit-code contract before downstream automation depends on it.
5. Keep any extraction or build experiment in a separately isolated, explicitly authorised environment.

**Acceptance boundary:** this case study demonstrates one small, tested read-only tool. It does not claim a GNU/MAVERIK revival, a working microkernel, a qualified VR system or a production WARENA platform.
