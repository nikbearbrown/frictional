import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from delegation_review import build


CLI = Path(__file__).with_name("frictional_cli.py")


class DelegationTest(unittest.TestCase):
    def test_assignments_never_give_ai_stakes_or_signoff(self):
        d = build({"dimensions": [{"id": "agentic-validation", "status": "reported"},
                                  {"id": "scientific-validity", "status": "hidden_by_instructor"}]})
        by_id = {step["id"]: step for step in d["delegation_map"]}
        self.assertEqual(by_id["define-scope"]["delegation_bucket"], "Human only")
        self.assertEqual(by_id["deterministic-checks"]["delegation_bucket"], "AI executes")
        self.assertIn("Python", by_id["deterministic-checks"]["ai_action"])
        self.assertIn("None", by_id["deterministic-checks"]["sign_off_authority"])
        self.assertEqual(by_id["domain-judgment"]["delegation_bucket"], "Human only")
        self.assertNotIn("scientific-validity", json.dumps(d))
        self.assertIn("stop downstream", by_id["bound-agent"]["failure_routing"])
        self.assertEqual(by_id["release-sign-off"]["delegation_bucket"], "Human only")
        for step in by_id.values():
            for field in ("inputs", "output", "handoff", "failure_routing", "audit_trail",
                          "sign_off_authority", "ai_action", "human_action", "check_owner", "falsifier"):
                self.assertTrue(step[field], (step["id"], field))
        self.assertIn("A passing test is not approval", d["notice"])
        self.assertIn("invalid fixture is accepted", by_id["deterministic-checks"]["falsifier"])
        self.assertIn("known-bad fixture", d["falsifiability"]["deterministic"])
        self.assertIn("inconclusive", d["falsifiability"]["outcomes"])

    def test_report_contract_and_regeneration(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            project = root / "sample"
            project.mkdir()
            (project / "example.py").write_text("print(42)\n", encoding="utf-8")
            def run(*args):
                result = subprocess.run([sys.executable, str(CLI), *map(str, args)], capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
            out = root / "out"
            run("audit", project, "--agentic", "--out", out)
            contract = json.loads((out / "delegation.json").read_text())
            self.assertEqual(len(contract["gate_questions"]), 5)
            self.assertIn("bound-agent", [step["id"] for step in contract["delegation_map"]])
            self.assertTrue(any(item["dimension"] == "verification" for item in contract["work_items"]))
            md = (out / "report.md").read_text()
            for label in ("Suggested delegation contract", "Delegation map", "AI does:", "Human does:",
                          "If the handoff fails:", "Sign-off:", "Who should address this audit's findings",
                          "Popperian falsifiability", "What makes it fail:"):
                self.assertIn(label, md)
            rerender = root / "rendered"
            run("render", out / "report.json", "--out", rerender)
            self.assertEqual((rerender / "delegation.json").read_bytes(), (out / "delegation.json").read_bytes())
            self.assertEqual((rerender / "report.md").read_bytes(), (out / "report.md").read_bytes())
