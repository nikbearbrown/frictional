import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from agentic_review import IDS, build, markdown, validate


CLI = Path(__file__).with_name("frictional_cli.py")


class AgenticValidationTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = self.base / "project"
        self.root.mkdir()

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(CLI), *map(str, args)], capture_output=True, text=True)

    def read_audit(self, name, *args):
        out = self.base / name
        result = self.run_cli("audit", self.root, "--out", out, *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.run_cli("validate", out / "report.json").returncode, 0)
        return json.loads((out / "report.json").read_text())

    def test_all_32_terms_have_distinct_ids_and_unknowns(self):
        report = build()
        self.assertEqual([len(x["checks"]) for x in report["groups"]], [7, 8, 8, 9])
        self.assertEqual(len(IDS), 32)
        self.assertIn("Blast radius unknown", markdown(report))
        self.assertEqual(markdown(report).count(": not assessed."), 32)

    def test_explicit_agentic_and_scope_differences_with_unknown_cap(self):
        evidence = self.base / "review.json"
        evidence.write_text(json.dumps({
            "schema_version": 1, "checks": {
                "gating-condition": {"result": "supported", "basis": "self-report"},
            }, "reach": [
                {"action": "write", "unit": "records", "window": "per-run", "intended": 1, "observed": 2,
                 "enforced_cap": 1, "basis": "synthetic-fixture"},
                {"action": "read", "unit": "files", "window": "per-run", "intended": 1, "observed": None,
                 "enforced_cap": None, "basis": "source-review"},
            ],
        }))
        report = self.read_audit("audit", "--agentic-evidence", evidence)
        self.assertIsNone(report["run"])
        dimension = next(d for d in report["dimensions"] if d["id"] == "agentic-validation")
        details = " ".join(f["observation"] for f in dimension["facts"])
        for expected in ("contradicts the claimed cap", "exceeds intended scope", "observed unknown",
                         "claimed enforced cap unknown", "claim only, not independent evidence"):
            self.assertIn(expected, details)
        self.assertEqual(len(dimension["facts"]), 35)
        out = self.base / "security"
        result = self.run_cli("security", self.root, "--agentic-evidence", evidence, "--out", out)
        self.assertEqual(result.returncode, 0, result.stderr)
        standalone = json.loads((out / "security.json").read_text())
        reach = standalone["agentic_validation"]["reach"]
        self.assertEqual(reach[0]["observed"], 2)
        self.assertIsNone(reach[1]["enforced_cap"])

    def test_evidence_contract_never_echoes_rejected_fields(self):
        bad = {"schema_version": True, "checks": {}, "reach": []}
        with self.assertRaises(ValueError):
            validate(bad)
        evidence = self.base / "untrusted.json"
        evidence.write_text(json.dumps({"schema_version": 1, "checks": {}, "reach": [],
                                        "unauthorized-text": "do-not-echo"}))
        result = self.run_cli("audit", self.root, "--agentic-evidence", evidence, "--out", self.base / "bad")
        self.assertEqual(result.returncode, 2)
        self.assertNotIn("do-not-echo", result.stderr)
        self.assertFalse((self.base / "bad").exists())

    def test_n8n_detection_and_instructor_hide(self):
        self.assertNotIn("agentic-validation", [x["id"] for x in self.read_audit("normal")["dimensions"]])
        workflow = self.root / "workflow.json"
        node = {"type": "@n8n/n8n-nodes-langchain.agent"}
        workflow.write_text(json.dumps({"nodes": [dict(node, disabled=True)], "connections": {}}))
        self.assertNotIn("agentic-validation", [x["id"] for x in self.read_audit("disabled")["dimensions"]])
        workflow.write_text(json.dumps({"nodes": [node], "connections": {}}))
        report = self.read_audit("detected")
        evidence = next(x for x in report["dimensions"] if x["id"] == "agentic-validation")
        self.assertEqual(evidence["status"], "reported")
        self.assertIn("not runtime evidence", evidence["facts"][0]["observation"])
        profile = self.base / "profile.json"
        profile.write_text('{"hide":["agentic-validation"]}')
        hidden = self.read_audit("hidden", "--profile", profile, "--agentic")
        row = next(x for x in hidden["dimensions"] if x["id"] == "agentic-validation")
        self.assertEqual(row["status"], "hidden_by_instructor")
        self.assertEqual(row["facts"], [])
