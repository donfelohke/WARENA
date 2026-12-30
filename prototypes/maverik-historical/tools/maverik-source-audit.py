#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Read-only metadata audit for historical GNU/MAVERIK source archives.

Does not extract or execute archive members. Uses only Python's standard library.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import os
import pathlib
import tarfile

INTERESTING = ("README", "INSTALL", "COPYING", "LICENSE", "Makefile", "configure", "config.h.in")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=pathlib.Path)
    parser.add_argument("--output", type=pathlib.Path, help="write JSON report (default: stdout)")
    args = parser.parse_args()
    archive = args.archive
    if not archive.is_file():
        parser.error(f"not a regular file: {archive}")

    digest = hashlib.sha256()
    with archive.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)

    report = {
        "schema": "warena.maverik.archive-audit.v1",
        "archive": archive.name,
        "size_bytes": archive.stat().st_size,
        "sha256": digest.hexdigest(),
        "inspection": "metadata-only; no extraction or execution",
        "member_count": 0,
        "regular_files": 0,
        "directories": 0,
        "symlinks": [],
        "hardlinks": [],
        "special_files": [],
        "unsafe_paths": [],
        "top_level": [],
        "extensions": {},
        "interesting_paths": [],
        "largest_files": [],
    }
    extensions = collections.Counter()
    top_level = set()
    largest_files = []

    try:
        with tarfile.open(archive, mode="r:gz") as tar:
            for member in tar:
                report["member_count"] += 1
                raw_path = member.name
                normalized = os.path.normpath(raw_path)
                parts = pathlib.PurePosixPath(raw_path).parts
                if (
                    raw_path.startswith("/")
                    or normalized == ".."
                    or normalized.startswith("../")
                    or ".." in parts
                ):
                    report["unsafe_paths"].append(raw_path)

                if parts and parts[0] not in (".", "..", "/"):
                    top_level.add(parts[0])

                if member.isfile():
                    report["regular_files"] += 1
                    suffix = pathlib.PurePosixPath(raw_path).suffix.lower() or "[no extension]"
                    extensions[suffix] += 1
                    largest_files.append({"path": raw_path, "size_bytes": member.size})
                    if pathlib.PurePosixPath(raw_path).name in INTERESTING:
                        report["interesting_paths"].append(raw_path)
                elif member.isdir():
                    report["directories"] += 1
                elif member.issym():
                    report["symlinks"].append({"path": raw_path, "target": member.linkname})
                elif member.islnk():
                    report["hardlinks"].append({"path": raw_path, "target": member.linkname})
                else:
                    kind = member.type.decode("ascii", "replace") if isinstance(member.type, bytes) else str(member.type)
                    report["special_files"].append({"path": raw_path, "type": kind})

    except (tarfile.TarError, OSError) as error:
        report["archive_error"] = f"{type(error).__name__}: {error}"
        result = json.dumps(report, indent=2, sort_keys=True) + "\n"
        if args.output:
            args.output.write_text(result, encoding="utf-8")
        else:
            print(result, end="")
        return 2

    report["top_level"] = sorted(top_level)
    report["extensions"] = dict(sorted(extensions.items()))
    report["interesting_paths"] = sorted(report["interesting_paths"])
    report["largest_files"] = sorted(largest_files, key=lambda item: item["size_bytes"], reverse=True)[:20]
    report["review_flags"] = {
        "unsafe_paths_present": bool(report["unsafe_paths"]),
        "links_present": bool(report["symlinks"] or report["hardlinks"]),
        "special_files_present": bool(report["special_files"]),
        "license_file_candidates_found": any(
            pathlib.PurePosixPath(path).name in ("COPYING", "LICENSE")
            for path in report["interesting_paths"]
        ),
    }

    result = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(result, encoding="utf-8")
    else:
        print(result, end="")
    return 1 if report["unsafe_paths"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
