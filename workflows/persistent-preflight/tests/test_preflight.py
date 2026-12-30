"""Offline regression tests; no real network or external mutation."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1]
GIT = shutil.which("git")

@unittest.skipUnless(GIT and shutil.which("bash"), "Git and Bash required")
class BashPreflight(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.marker = self.root / "network-called"
        self.env = dict(os.environ, PATH=str(self.bin) + os.pathsep + os.environ["PATH"],
                        MARKER=str(self.marker), REAL_GIT=GIT)
        self.env.pop("GIT_DIR", None)
        self.env.pop("GIT_WORK_TREE", None)
        subprocess.run([GIT, "init", "-q", str(self.repo)], check=True)
        subprocess.run([GIT, "-C", str(self.repo), "remote", "add", "origin",
                        "https://github.com/example/project.git"], check=True)
        for name, body in {
            "codex": "exit 0",
            "id": "echo 1000",
            "ssh": 'echo ssh >> "$MARKER"; exit 0',
            "git": 'for arg in "$@"; do if [ "$arg" = ls-remote ]; then echo git >> "$MARKER"; exit 0; fi; done; exec "$REAL_GIT" "$@"',
        }.items():
            f = self.bin / name
            f.write_text("#!/bin/sh\n" + body + "\n")
            f.chmod(0o755)
    def run_probe(self, *args):
        return subprocess.run(["bash", str(BASE / "preflight.sh"), "--workspace", str(self.repo), *args],
                              env=self.env, text=True, capture_output=True, timeout=30)
    def test_offline(self):
        before = subprocess.check_output([GIT, "-C", str(self.repo), "status", "--porcelain"])
        r = self.run_probe()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("readiness\tUNVERIFIED", r.stdout)
        self.assertFalse(self.marker.exists())
        self.assertEqual(before, subprocess.check_output([GIT, "-C", str(self.repo), "status", "--porcelain"]))
    def test_missing_tool(self):
        r = self.run_probe("--tool", "definitely-missing-tool-987")
        self.assertEqual(r.returncode, 1)
        self.assertIn("tool:definitely-missing-tool-987\tFAIL", r.stdout)
    def test_origin_mismatch_refuses_network(self):
        r = self.run_probe("--network", "--remote", "https://github.com/example/other.git")
        self.assertEqual(r.returncode, 1)
        self.assertFalse(self.marker.exists())
    def test_opt_in_mocked_network(self):
        r = self.run_probe("--network", "--remote", "https://github.com/example/project.git", "--ssh", "agent@dev.example.org")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("git-read\tPASS", r.stdout)
        self.assertIn("ssh\tPASS", r.stdout)
        self.assertEqual(self.marker.read_text().splitlines(), ["git", "ssh"])
    def test_bad_arguments(self):
        for args in [("--ssh", "-oProxyCommand=bad"), ("--remote", "https://secret@example.org/x"), ("--network",), ("--tool",)]:
            with self.subTest(args=args):
                self.assertEqual(self.run_probe(*args).returncode, 2)
        self.assertFalse(self.marker.exists())
    def test_bad_workspace(self):
        r = self.run_probe("--workspace", str(self.root / "missing"))
        self.assertEqual(r.returncode, 1)
    def test_network_failure(self):
        (self.bin / "ssh").write_text("#!/bin/sh\nexit 1\n")
        r = self.run_probe("--network", "--ssh", "agent@dev.example.org")
        self.assertEqual(r.returncode, 1)
        self.assertIn("ssh\tFAIL", r.stdout)

@unittest.skipUnless(shutil.which("pwsh"), "PowerShell 7 not installed")
class PowerShellPreflight(unittest.TestCase):
    def test_parse(self):
        script = str(BASE / "preflight.ps1").replace("'", "''")
        result = subprocess.run(["pwsh", "-NoProfile", "-Command",
            f"$t=$null; $e=$null; [void][System.Management.Automation.Language.Parser]::ParseFile('{script}', [ref]$t, [ref]$e); if($e.Count) {{ $e; exit 1 }}"],
            capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
    def test_invalid_args(self):
        result = subprocess.run(["pwsh", "-NoProfile", "-File", str(BASE / "preflight.ps1"), "-Network"],
                                capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
    def test_offline_missing_workspace(self):
        with tempfile.TemporaryDirectory() as d:
            result = subprocess.run(["pwsh", "-NoProfile", "-File", str(BASE / "preflight.ps1"), "-Workspace", str(Path(d) / "missing")],
                                    capture_output=True, text=True, timeout=30)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("workspace-read\tFAIL", result.stdout)

if __name__ == "__main__":
    unittest.main(verbosity=2)
