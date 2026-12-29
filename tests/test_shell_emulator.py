import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

# Ensure the shell directory is importable without installing a package.
SHELL_DIR = Path(__file__).resolve().parent.parent / "shell"
sys.path.insert(0, str(SHELL_DIR))

import shell_emulator  # noqa: E402


class TestFindInPath(unittest.TestCase):
    def test_finds_executable_in_path(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            exe = Path(tmpdir) / "my_tool"
            exe.write_text("#!/bin/sh\necho ok\n")
            exe.chmod(exe.stat().st_mode | stat.S_IXUSR)

            with mock.patch.dict(os.environ, {"PATH": tmpdir}):
                self.assertEqual(shell_emulator.find_in_path("my_tool"), str(exe))

    def test_ignores_non_executable_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            f = Path(tmpdir) / "not_exec"
            f.write_text("hello")
            f.chmod(0o644)

            with mock.patch.dict(os.environ, {"PATH": tmpdir}):
                self.assertIsNone(shell_emulator.find_in_path("not_exec"))

    def test_ignores_empty_path_segments(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            exe = Path(tmpdir) / "cwd_tool"
            exe.write_text("#!/bin/sh\necho ok\n")
            exe.chmod(exe.stat().st_mode | stat.S_IXUSR)

            prev_cwd = os.getcwd()
            try:
                os.chdir(tmpdir)
                with mock.patch.dict(os.environ, {"PATH": f"{os.pathsep}/nonexistent"}):
                    self.assertIsNone(shell_emulator.find_in_path("cwd_tool"))
            finally:
                os.chdir(prev_cwd)

    def test_returns_none_when_missing(self):
        with mock.patch.dict(os.environ, {"PATH": "/nonexistent"}):
            self.assertIsNone(shell_emulator.find_in_path("definitely_missing_cmd"))


if __name__ == "__main__":
    unittest.main()
