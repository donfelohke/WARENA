#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Regression tests for the read-only MAVERIK archive metadata audit."""
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "prototypes" / "maverik-historical" / "tools" / "maverik-source-audit.py"


class MaverikSourceAuditTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tempdir.cleanup)
        self.directory = Path(self.tempdir.name)
        self.archive = self.directory / "sample.tar.gz"

    def add_file(self, archive, name, content):
        info = tarfile.TarInfo(name)
        info.size = len(content)
        archive.addfile(info, io.BytesIO(content))

    def run_audit(self, *arguments):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *map(str, arguments)],
            capture_output=True,
            text=True,
            check=False,
        )

    def make_safe_archive(self):
        with tarfile.open(self.archive, "w:gz") as archive:
            directory = tarfile.TarInfo("project")
            directory.type = tarfile.DIRTYPE
            archive.addfile(directory)
            self.add_file(archive, "project/COPYING", b"Example licence text\n")

            symlink = tarfile.TarInfo("project/current")
            symlink.type = tarfile.SYMTYPE
            symlink.linkname = "COPYING"
            archive.addfile(symlink)

            hardlink = tarfile.TarInfo("project/COPYING-link")
            hardlink.type = tarfile.LNKTYPE
            hardlink.linkname = "project/COPYING"
            archive.addfile(hardlink)

    def test_reports_archive_metadata_without_extracting(self):
        self.make_safe_archive()
        result = self.run_audit(self.archive)

        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["schema"], "warena.maverik.archive-audit.v1")
        self.assertEqual(report["inspection"], "metadata-only; no extraction or execution")
        self.assertEqual(report["member_count"], 4)
        self.assertEqual(report["regular_files"], 1)
        self.assertEqual(report["directories"], 1)
        self.assertEqual(report["top_level"], ["project"])
        self.assertEqual(report["interesting_paths"], ["project/COPYING"])
        self.assertEqual(report["extensions"], {"[no extension]": 1})
        self.assertEqual(report["sha256"], hashlib.sha256(self.archive.read_bytes()).hexdigest())
        self.assertEqual(report["symlinks"], [{"path": "project/current", "target": "COPYING"}])
        self.assertEqual(report["hardlinks"], [{"path": "project/COPYING-link", "target": "project/COPYING"}])
        self.assertTrue(report["review_flags"]["links_present"])
        self.assertTrue(report["review_flags"]["license_file_candidates_found"])
        self.assertFalse(report["review_flags"]["unsafe_paths_present"])

    def test_flags_parent_traversal_member_paths(self):
        with tarfile.open(self.archive, "w:gz") as archive:
            self.add_file(archive, "../outside.txt", b"must not be extracted")

        result = self.run_audit(self.archive)

        self.assertEqual(result.returncode, 1, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["unsafe_paths"], ["../outside.txt"])
        self.assertTrue(report["review_flags"]["unsafe_paths_present"])

    def test_invalid_archive_returns_structured_error(self):
        self.archive.write_bytes(b"not a gzip tar archive")

        result = self.run_audit(self.archive)

        self.assertEqual(result.returncode, 2)
        report = json.loads(result.stdout)
        self.assertIn("archive_error", report)
        self.assertEqual(report["member_count"], 0)

    def test_output_option_writes_json_report(self):
        self.make_safe_archive()
        output = self.directory / "report.json"

        result = self.run_audit(self.archive, "--output", output)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")
        report = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(report["archive"], self.archive.name)


if __name__ == "__main__":
    unittest.main()
