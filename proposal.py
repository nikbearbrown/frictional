"""Build a formative planning brief from a normalized proposal, without a model."""
from __future__ import annotations

from pathlib import Path
import re

# Prompts, not scores. Field presence does not establish quality or feasibility.
FIELDS = (
    ("problem", "Problem and audience", "Name who has the problem and describe one concrete situation it occurs in."),
    ("minimum_demo", "Minimum demo", "Describe one end-to-end demonstration: the input, what happens, and the observable result."),
    ("alternatives", "Design choice", "Compare a simple approach with one credible alternative. Explain the tradeoff you would test."),
    ("validation", "Validation", "State a baseline, the test case or sample, the measure, and a result that would make you revise the claim."),
    ("feasibility", "Feasibility", "Name the dependency most likely to block the demo and define a fallback that still tests the core idea."),
    ("safety", "Safety, permissions and privacy", "Check whether data, devices, participants, or deployment need approval. Plan a safe test substitute where appropriate."),
    ("human_decisions", "Student decisions and AI help", "Identify one consequential choice you will make and defend, what AI may help with, and who reviews high-stakes decisions."),
    ("portfolio", "Portfolio evidence", "Plan what a reviewer can inspect: a demo or results, your contribution, one tradeoff, validation evidence, and limitations."),
)
MARK = re.compile(r"(?:lines? [1-9][0-9]*(?:[-–][1-9][0-9]*)?|[0-9]{1,3}:[0-5][0-9](?::[0-5][0-9])?(?:\.[0-9]{1,3})?)", re.ASCII)
SOURCE_KINDS = {"written-proposal", "video-transcript", "audio-transcript", "video-notes"}


def review_plan(packet: dict) -> str:
    if set(packet) - {"source_kind", "sections"}:
        raise ValueError("Proposal accepts only source_kind and sections.")
    source, sections = packet.get("source_kind"), packet.get("sections")
    if not isinstance(source, str) or source not in SOURCE_KINDS or not isinstance(sections, dict):
        raise ValueError("Use a supported source_kind and a sections object.")
    if set(sections) - {key for key, _, _ in FIELDS}:
        raise ValueError("Proposal sections contains an unknown field.")
    for item in sections.values():
        if (not isinstance(item, dict) or set(item) != {"summary", "locator"}
                or not isinstance(item["summary"], str) or not item["summary"].strip()
                or len(item["summary"]) > 1200
                or (item["locator"] is not None and (
                    not isinstance(item["locator"], str) or len(item["locator"]) > 48
                    or not MARK.fullmatch(item["locator"])))):
            raise ValueError("Each supplied section needs a brief summary and a line or timestamp locator (or null).")
    out = [
        "# Frictional proposal planning brief", "",
        "**Formative only.** This checks what was supplied. It does not judge quality, grade, approve,",
        "run, or verify the proposed project. A supplied claim is not completed work.", "",
        f"Source type: `{source}`. Summaries are not repeated in this file.", "",
        "## What to resolve before building", "",
    ]
    for key, title, prompt in FIELDS:
        if key not in sections:
            label = "Not supplied"
        elif sections[key]["locator"] is None:
            label = "Supplied without source locator"
        else:
            label = "Supplied at " + sections[key]["locator"]
        out += [f"- **{title}** · {label}. {prompt}"]
    out += [
        "", "## Suggested checkpoints", "",
        "1. **Before building:** agree on the minimum demo, a fallback, and one check that could fail.",
        "2. **First prototype:** run the smallest safe test; record what you expected, what happened, and the next decision.",
        "3. **Portfolio handoff:** show the demo, evidence, and limitations. State which decisions and work were yours.",
        "", "For contextual feedback on the proposal and its tradeoffs, use the companion `proposal` skill.", "",
    ]
    return "\n".join(out)


def write_plan(packet: dict, out: Path) -> None:
    report = review_plan(packet)
    out = out.expanduser()
    out.mkdir(mode=0o700)  # Require a new directory; never overwrite an existing report.
    with (out / "proposal-plan.md").open("x", encoding="utf-8") as handle:
        handle.write(report)
