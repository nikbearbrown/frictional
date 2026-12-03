import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from proposal import review_plan


class ProposalTests(unittest.TestCase):
    def test_source_and_missing_fields_are_distinct_and_text_is_not_echoed(self):
        report = review_plan({"source_kind": "video-transcript", "sections": {
            "problem": {"summary": "synthetic-private text", "locator": "0:21"},
            "portfolio": {"summary": "demo", "locator": None},
        }})
        self.assertIn("Supplied at 0:21", report)
        self.assertIn("Portfolio evidence** · Supplied without source locator", report)
        self.assertIn("Validation** · Not supplied", report)
        self.assertNotIn("synthetic-private text", report)
        self.assertIn("one check that could fail", report)

    def test_rejects_unknown_fields_bad_locators_and_invalid_shape(self):
        for packet in (
            {"source_kind": "video-transcript", "sections": {"raw": "text"}},
            {"source_kind": "video-notes", "sections": {"problem": {"summary": "demo", "locator": "[bad](http://example.org)"}}},
            {"source_kind": [], "sections": {}},
        ):
            with self.subTest(packet=packet), self.assertRaises(ValueError):
                review_plan(packet)

    def test_cli_writes_new_plan_and_will_not_overwrite(self):
        root = Path(__file__).resolve().parent
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "plan"
            run = [str(root / "frictional"), "proposal", str(
                root / "examples/proposal/campus-route.json"), "--out", str(out)]
            first = subprocess.run(run, capture_output=True, text=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            result = out / "proposal-plan.md"
            self.assertIn("Formative only", result.read_text())
            result.write_text("keep")
            second = subprocess.run(run, capture_output=True, text=True)
            self.assertEqual(second.returncode, 2)
            self.assertEqual(result.read_text(), "keep")

    def test_cli_does_not_follow_an_input_symlink(self):
        root = Path(__file__).resolve().parent
        with TemporaryDirectory() as tmp:
            base = Path(tmp)
            source = base / "source.json"
            source.write_text(json.dumps({"source_kind": "written-proposal", "sections": {}}))
            link = base / "link.json"
            link.symlink_to(source)
            out = base / "result"
            p = subprocess.run([sys.executable, str(root / "frictional_cli.py"), "proposal",
                                str(link), "--out", str(out)], capture_output=True)
            self.assertEqual(p.returncode, 2)
            self.assertFalse(out.exists())
