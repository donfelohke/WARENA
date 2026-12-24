# WGRP-002 — GNU Guix Source Authentication and Immutable Baseline

**Programme:** WARENA × GNU Guix Research and Engineering Programme  
**Status:** RESEARCH SPECIFICATION — NOT EXECUTED  
**Priority:** P0  
**Depends on:** WGRP-001

## 1. Purpose

Define a repeatable process for selecting, authenticating and recording the exact GNU Guix source revision used by every WGRP inventory and qualification result.

This document does not assert that a candidate revision has been authenticated. The candidate values recorded in WGRP-001 remain unaccepted until the checks below are performed and evidence is retained.

## 2. Baseline principles

1. Use the official upstream repository and documented channel trust model.
2. Pin an immutable commit; never use a moving branch name as the inventory identity.
3. Record release context separately from the selected commit.
4. Authenticate the channel history from a trusted channel introduction.
5. Preserve the exact channel description, introduction, key fingerprints, verification output and source tree identity.
6. Do not disable authentication or silently substitute another trust root.
7. Treat mirrors as transport or corroboration, not as independent proof of authenticity.
8. Re-run authentication when the trust root, channel description or source revision changes.

## 3. Required evidence

| Evidence | Required record |
|---|---|
| Upstream identity | Canonical repository URL and project |
| Channel | Exact channel name and channel description |
| Introduction | Full introduction commit and signing-key fingerprint |
| Revision | Full immutable commit SHA |
| Signature | Verification result and signer identity |
| Tree | Git tree SHA for the selected commit |
| Release context | Release tag/version and relationship to selected commit |
| Retrieval | Date, tool versions and retrieval method |
| Working tree | Clean/dirty state and any local patches |
| Provenance | Evidence file paths, logs and hashes |

Never truncate commit IDs or fingerprints in the machine-readable baseline record.

## 4. Verification procedure

The eventual execution runbook must:

1. Retrieve the official channel description and upstream authentication instructions.
2. Verify the provenance of the channel introduction independently.
3. Configure the channel using the documented introduction mechanism.
4. Perform an authenticated channel update/fetch without bypass flags.
5. Resolve the selected commit from the authenticated channel history.
6. Record the commit and tree identities.
7. Verify that the checkout corresponds exactly to the selected commit.
8. Record whether local modifications exist; reject a dirty source tree for the canonical inventory.
9. Preserve command output, tool versions and timestamps.
10. Have a second reviewer reproduce the verification from the recorded trust root.

Commands must be taken from the manual version corresponding to the selected Guix release/revision. This specification intentionally does not invent a one-size-fits-all command sequence.

## 5. Candidate pin disposition

WGRP-001 records a candidate commit and channel introduction observed through a third-party mirror. Their status remains **CANDIDATE — NOT ACCEPTED** until independently verified against official upstream records and the Guix authentication model.

Do not update the candidate fields merely because a newer commit appears on a mirror or moving branch.

## 6. Machine-readable baseline schema

The following is a schema sketch; values marked pending are not verified facts.

~~~yaml
programme: WGRP
workstream: WGRP-02
upstream:
  project: GNU Guix
  repository: https://codeberg.org/guix/guix
  channel: guix
release_context:
  version: "1.5.0"
  tag: PENDING_VERIFICATION
source:
  commit: PENDING_VERIFICATION
  tree: PENDING_VERIFICATION
  channel_description_sha256: PENDING_VERIFICATION
trust:
  introduction_commit: PENDING_VERIFICATION
  introduction_fingerprint: PENDING_VERIFICATION
  authentication_status: UNVERIFIED
retrieval:
  timestamp_utc: PENDING
  guix_version: PENDING
  guile_version: PENDING
working_tree:
  clean: PENDING
  local_patches: []
qualification:
  status: RESEARCH_ONLY
  evidence_bundle: PENDING
~~~

## 7. Acceptance criteria

- [ ] Official upstream identity recorded.
- [ ] Channel description archived and hashed.
- [ ] Trust introduction provenance independently established.
- [ ] Commit authentication succeeds using the documented trust chain.
- [ ] Full commit and tree identifiers recorded.
- [ ] Release context distinguished from commit identity.
- [ ] Checkout matches the authenticated revision.
- [ ] Working tree is clean or all patches are separately identified.
- [ ] Verification logs and tool versions retained.
- [ ] Independent reproduction completed.

## 8. Failure handling

If authentication fails, stop. Do not proceed to semantic extraction using that source as the canonical baseline. Record the failure, preserve logs, investigate the trust chain and obtain review before retrying.

If upstream moves while the process is running, retain the originally selected immutable revision. A newer revision requires a new baseline record and a new inventory identity.

## 9. Non-claims

This document does not claim that the candidate pin is current, that any commit has been authenticated in this work, or that Guix has been installed or executed.

**Governing rule:** authenticate first; inventory only an immutable, reproducible source baseline.
