# Self-audit, respond, recheck

For coursework where Frictional is required, the expected sequence is **self-audit → respond and revise → audit the submitted revision again**. Use the Frictional skill on the intended submission, in student mode, before handing it in. The native CLI inventories evidence; the skill is what reads the code and asks about consequential choices. Neither an audit receipt nor an empty response template earns credit by itself.

## What the auditor should ask

Write an answerable question when the code or report shows a consequential choice but the submitted evidence does not explain it. Name the actual decision, a plausible alternative that would have served the same goal, what the trade-off is, and where the question came from. Use the requirements and available constraints. Do not demand essays about routine formatting, invent alternatives, or prescribe your favorite implementation without a reason.

> **D-01, missing data policy:** At `totaler.py:7`, blank amounts are treated as zero. Why choose zero rather than rejecting the row or flagging its amount as unknown? Which behavior is required when the total will be used for a decision? Record the reason and show one ordinary and one blank-input example if you claim the handling works.

Also ask concrete verification questions when warranted: what exactly could not be opened, built or checked; what command or fixture would let an independent reviewer try; which revision contains it; and what result should they expect? Separate “not run”, “not accessible to this reviewer”, and “ran and failed”. Never infer a failed test from a static audit.

## Where the questions go

Put them in **Open questions and responses** in the project review. Give each material question a stable project-local ID (for example, `D-01` for a design rationale and `V-01` for verification). Record the source, what would answer it, and an initial status of open. The same ID goes in the student's response record and the later review. Keep the original question visible on the rerun, even if answered. If source lines move, link the old locator and the new one; if the later review raises a materially different question, give it a new ID and mark it new. No earlier audit means no inference that a question was ignored.

## What the student submits

1. Run a student-mode Frictional review on the work. Save the review reference, date and reviewed revision. Use the skill to identify material unanswered questions in the evidence and implementation.
2. Fix the artifact, improve documentation, or explain a reasoned decision to keep the design. A rationale can be short: **I chose A over B because of constraint X; the trade-off is Y.** It need not agree with the auditor. Where a claim is testable, a reason is not a substitute for a source, example, test, or run record. If evidence is unavailable, narrow the claim or mark the open limit honestly.
3. In the submission repo, include a short response record named `FRICTIONAL-RESPONSES.md` (or point clearly to an equivalent dated record). Link to the exact file/section, commit, diff, fixture, or result that answers each material question. Link the new revision to the earlier one. Upload the updated project and accessible documentation to the normal course destination; do not publish private audit logs, credentials, or someone else's data. If the course asks for the report, submit only a shareable student-mode copy.
4. Run Frictional again on the final submission revision. Verify the links and document which checks were re-run, which could not be run, and which concerns remain. A differing design opinion can still be addressed; missing evidence or an unresolved result remains visible.

### Copy into the submission

```markdown
# Frictional self-audit responses

- earlier audit: [date and snapshot; link if authorized]
- final submitted revision: [commit or release]
- final self-audit: [date and evidence scope]

| Question and locator | Response | Decision or change and why | Evidence / recheck at final revision |
|---|---|---|---|
| D-01: Why choose A over B? | Reasoned choice | A fits the stated constraint; B would cost X. The limit is Y. | Link the decision note; link a check only if claiming observed behavior. |
| V-01: Can a reviewer reproduce the result? | Fixed and rechecked | Added a public synthetic fixture and documented the exact command. | Link to the fixture, command, expected result and actual result. |
| V-02: How does this behave on another input? | Open, claim narrowed | We did not test that input. The report now limits the claim to the checked case. | Link the revised scope and state what would close the open check. |
```

## Instructor rerun

- Read the earlier audit, responses and submitted revision together where available. Compare material questions by claim and evidence locator, not identical wording or number of findings.
- Mark responses as **addressed with rationale**, **addressed and independently rechecked**, **partly addressed**, **open**, or **newly raised**. Name the exact remaining gap. A written answer can resolve a design-rationale question. It does not prove functional, empirical, or safety claims. A repeated tool question can be stale; check the linked answer before declaring it open.
- If the same material question is still open and the submitted record lacks a traceable response, say it was not addressed in the submitted evidence. Do not infer that the student never thought about it, never ran the tool, or did no work. If the original audit is missing, distinguish lack of a baseline from an unanswered submitted question. Do not count new questions as ignored prior feedback.
- Where the applicable course rubric requires a self-audit response, documented rationale, iteration, or independent verification, flag material omissions and the relevant criterion for the instructor. A substantial deduction may apply. The auditor does not apply points, and reviewer-side access or tooling problems are not student omissions.
