# GNU/MAVERIK Historical Revival Prototype

**Status:** Prototype scaffold; archive not yet acquired  
**Scope:** Read-only archive metadata audit and isolated-build preparation  
**No original MAVERIK code has been compiled or executed.**

## Tool

The Python 3 standard-library utility at tools/maverik-source-audit.py reads a gzip-compressed tar archive without extracting or executing members. It reports archive SHA-256, member inventory, paths/types, file sizes, extensions and selected README/INSTALL/COPYING/Makefile candidates.

Run:

    python3 tools/maverik-source-audit.py /path/to/maverik-6.5.tar.gz
    python3 tools/maverik-source-audit.py /path/to/maverik-6.5.tar.gz --output audit.json

Exit status:
- 0: archive parsed; no parent-traversal or absolute member paths detected.
- 1: archive parsed but unsafe member paths were detected.
- 2: input or archive parsing error.

The helper does not verify detached signatures, scan malicious payloads, validate link targets, extract files, or prove that an archive is safe. It is not a replacement for GnuPG verification or a safe extraction policy.

## Regression tests

The standard-library suite in `tests/test_maverik_source_audit.py` exercises safe archive inventory, SHA-256 reporting, symlink and hard-link metadata, parent-traversal detection, structured parse errors and JSON file output.

Run from the repository root:

    python3 -m unittest discover -s tests -v

The suite uses synthetic archives. It does not validate or execute an original GNU/MAVERIK source archive.

## Current verification

- Python syntax check: PASS.
- Synthetic tar.gz smoke test with README and COPYING: PASS.
- Real GNU/MAVERIK archive test: NOT RUN; archive retrieval was blocked by DNS resolution failure in the execution environment.
- Signature verification, extraction, build and runtime: NOT RUN.

## Next steps

1. Obtain official source and detached signature.
2. Verify signature and signer identity.
3. Run metadata audit.
4. Review archive entries and licence notices.
5. Extract only into a disposable unprivileged environment.
6. Reconstruct a pinned build environment and attempt an unmodified build first.
