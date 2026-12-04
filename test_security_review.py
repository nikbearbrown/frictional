import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from security_review import collect, render


CLI = Path(__file__).with_name("frictional_cli.py")


class SecurityTest(unittest.TestCase):
    def setUp(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.base = Path(td.name)
        self.root = self.base / "project"
        self.root.mkdir()

    def put(self, name, content):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")

    def cli(self, *args):
        return subprocess.run([sys.executable, str(CLI), *map(str, args)], capture_output=True, text=True)

    def seed(self):
        self.put(".env", "PRIVATE_TEST_DATA=do-not-emit")
        self.put(".env.example", "PRIVATE_TEST_DATA=placeholder")
        self.put(".github/workflows/build.yml", "permissions: write-all\n")
        self.put("compose.yaml", "services:\n  app:\n    privileged: true\n")
        self.put("review.py", "import subprocess as sp\nimport requests\n"
                 "sp.run(['demo'], shell=True)\nrequests.get('https://example.invalid', verify=False)\n"
                 "raise RuntimeError('Never run target code')\n")
        self.put("workflows/sample.json", json.dumps({"active": False, "connections": {}, "nodes": [
            {"type": "n8n-nodes-base.scheduleTrigger"}, {"type": "@n8n/n8n-nodes-langchain.agent"},
            {"type": "n8n-nodes-base.httpRequest", "parameters": {"url": "https://hidden.invalid"}},
            {"type": "n8n-nodes-base.code", "parameters": {"jsCode": "don't emit this"}},
        ]}))

    def test_rules_locations_and_redaction(self):
        self.seed()
        review = collect(self.root)
        self.assertEqual([f["id"] for f in review["findings"]], [f"SEC-{i:02}" for i in range(1, 10)])
        self.assertEqual(review["findings"][1]["locator"], ".github/workflows/build.yml:1")
        self.assertEqual(review["coverage"]["workflow_exports"], 1)
        combined = render(review) + json.dumps(review)
        for token in ("do-not-emit", "hidden.invalid", "don't emit this", ".env.example"):
            self.assertNotIn(token, combined)

    def test_safe_example_and_disabled_workflow_nodes(self):
        self.put(".env.example", "VARIABLE=sample")
        self.put("workflows/example.json", json.dumps({"active": False, "connections": {}, "nodes": [
            {"type": "n8n-nodes-base.executeCommand", "disabled": True},
        ]}))
        self.put(".github/workflows/test.yml", "permissions: read-all\n")
        self.assertEqual(collect(self.root)["findings"], [])

    def test_coverage_and_skip_symlink_and_hardlink(self):
        outside = self.base / "outside.py"
        outside.write_text("import subprocess\nsubprocess.run('demo', shell=True)\n")
        (self.root / "symlink.py").symlink_to(outside)
        (self.root / "hardlink.py").hardlink_to(outside)
        self.put("workflows/bad.json", "{")
        self.put("oversized.py", " " * 300_000)
        review = collect(self.root)
        self.assertTrue(review["coverage_limited"])
        self.assertEqual(review["coverage"]["unreadable"], 1)
        self.assertEqual(review["coverage"]["skipped"], 3)
        self.assertEqual(review["findings"], [])

    def test_bounds(self):
        for i in range(3):
            self.put(f"review{i}.py", "print(123)")
        with patch("security_review.MAX_FILES", 1):
            result = collect(self.root)
        self.assertTrue(result["coverage_limited"])
        self.assertEqual(result["coverage"]["python_files"], 1)

    def test_standalone_exit_and_output_rules(self):
        self.seed()
        out = self.base / "standalone"
        result = self.cli("security", self.root, "--out", out)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(set(f.name for f in out.iterdir()), {"security.md", "security.json"})
        self.assertEqual(self.cli("security", self.root, "--out", out).returncode, 2)
        self.assertEqual(self.cli("security", self.root, "--out", self.root / "report").returncode, 2)
        link = self.base / "link"
        link.symlink_to(self.root, target_is_directory=True)
        self.assertEqual(self.cli("security", link, "--out", self.base / "report").returncode, 2)

    def test_audit_integration_and_legacy_behavior(self):
        self.seed()
        for enabled in (False, True):
            out = self.base / str(enabled)
            result = self.cli("audit", self.root, "--out", out, *(["--security"] if enabled else []))
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads((out / "report.json").read_text())
            self.assertIsNone(report["run"])
            matches = [d for d in report["dimensions"] if d["id"] == "security-review"]
            self.assertEqual(bool(matches), enabled)
            if enabled:
                self.assertEqual(len(matches[0]["facts"]), 10)
                self.assertNotIn("do-not-emit", json.dumps(matches))
                self.assertTrue(any(s["dimension"] == "security-review" for s in report["next_steps"]))
                self.assertEqual(self.cli("validate", out / "report.json").returncode, 0)
