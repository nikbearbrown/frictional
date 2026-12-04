# Project review template

Use this for proposals, prototypes, and completed work. It is a human-facing synthesis of the available evidence, not an extra scoring rubric. Write the executive summary last, then put it first. For each material claim, trace the supporting or conflicting evidence to a specific authorized artifact. Several pages repeating the same assertion still count as one assertion.

Apply the [Computational Skepticism verification pass](computational-skepticism.md) before writing the Evaluation and Overall assessment sections.

Write `project-review.md` at the root of the private review folder. The underlying CLI evidence files remain unchanged, in `static/` and, only if run, `runtime/`. If a standalone report was requested, append the redacted detailed findings after the synthesis without merging private instructor notes into it.

## Copyable template

```markdown
# Frictional review: [project or anonymous alias]

**Stage:** [Proposal / Prototype / Final]

**Scope:** [Snapshot and authorized materials; static only or static plus named runtime checks]

## 1. Executive summary

[In plain words: what the project delivers or proposes, who needs it, why they care, and what it adds over the nearest known alternative if established. For completed work, state the strongest supported result and the one limitation that changes the takeaway. Include a number only when the denominator, comparison and conditions are known. For a proposal, distinguish what exists today from what is planned.]

**Claimed:** [The submission’s central claim or stated success criterion.]

**Inspected:** [In plain terms, what was reviewed or actually checked and what it showed.]

**Unverified:** [The material uncertainty and why: not provided, inaccessible, or not checked.]

## 2. Related work

[Identify the closest alternatives, what they already do, and what this project adds. Cite the proposal, paper, project or source actually examined. If the submission has no useful comparison, say so. Label reviewer-suggested comparisons and do not claim novelty from their absence.]

## 3. Methods and feasibility

[Trace the approach from input to output. Distinguish planned methods from inspected implementation. State which data, permissions, accounts, credits, compute and other resources are secured, uncertain or blocked. Identify the main feasibility risk and a realistic fallback if supported. If available, identify what dated work logs, revisions, or AI-use disclosures substantiate and what they cannot establish.]

**Decision rationale and self-audit responses:** [For consequential choices, what alternative was considered, why was this approach selected, and where is the rationale or evidence? For a rerun, note which earlier questions were addressed with rationale, independently rechecked, partly addressed, or remain open. Identify new questions separately. See the self-audit response procedure.]

**Revision evidence:** [Inspect one or more material before → observed issue or feedback → actual change → recheck chains. Cite dated versions, linked changelog entries, diffs or outputs. If a link is missing, say which and do not claim improvement without a comparable recheck.]

## 4. Evaluation

[State what was measured or is planned, the comparator, and what would count as success or failure. Separate claimed results from observed static checks and executed receipts. Show sample size, conditions and limits where they affect interpretation.]

[For consequential claims, use the Computational Skepticism verification pass: specify a falsifier, choose an independent check and record the outcome or exact blocker. In coursework, flag any material verification gap against the applicable instructor rubric without assigning a deduction.]

| Claim | Evidence and locator | Reviewer check | Status |
|---|---|---|---|
| [Specific, attributed claim] | [File and section, revision and path, result receipt, or not provided] | [What was actually inspected or run] | [Verified / Partly verified / Unverified / Contradicted] |

## 5. Overall assessment

[Independent judgment of the work, tied to the strongest evidence. State the single most important gap, one concrete next step and how to know it worked, and the confidence limit. Assess the artifact, not an individual's ability or intent.]

## Open questions and responses

**Reviewed revision:** [Commit or dated snapshot.]

**Earlier self-audit:** [Link and revision, or not supplied.]

| ID | Open-ended question and source | What would address it? | Response, evidence and status |
|---|---|---|---|
| D-01 | Why did you choose [A] rather than [B] at [locator]? | A short rationale tied to an actual constraint or trade-off. | Open on first audit. On a rerun, link the answer and record its disposition. |
| V-01 | How can a reviewer check [claim] at [locator]? | A reproducible example or other appropriate independent evidence. | Open on first audit. On a rerun, distinguish an answer from an independently verified result. |

[Retain original IDs and mark new questions separately. If there are no material questions, say so for the reviewed scope. Missing earlier audit: say that prior responses could not be reconciled.]

## Detailed evidence

- [Static audit](static/report.md)
- [Runtime audit](runtime/report.md) [only if present; otherwise state why it was not run]
```

Do not leave placeholders in a delivered report. Remove the bracketed runtime link if no receipt exists, and state whether runtime was not requested, unavailable, blocked, or not eligible. Distinguish an observed failure from a test that never ran. Use “contradicted” only for directly conflicting evidence; unavailable evidence is not a failure. The opening should stand alone without file paths, setup steps, or appendix references.

## Worked example (synthetic)

# Frictional review: Course Deadline Extractor

**Stage:** Prototype

**Scope:** Synthetic repository snapshot, 12 held-out examples and one explicitly requested offline container test run.

## 1. Executive summary

The extractor gives course staff a checklist of deadlines to verify before copying dates from syllabi to a calendar. It caught 10 of 12 deadlines in the held-out examples versus 7 for a date-pattern search. Both misses were exceptions stated in prose, so the tool is a useful first pass, not a substitute for checking the syllabus.

**Claimed:** The submission says it finds deadlines in course documents.

**Inspected:** The labeled examples, comparison results and clean-container test receipt support the narrower result above.

**Unverified:** Reliability on scanned PDFs and other document formats was not checked.

## 2. Related work

The submitted comparison uses date-pattern search on the same text as the extractor. That baseline handles ordinary dates; the prototype adds a short label and a quote showing where each deadline came from. No comparison with a full calendar-import tool was provided.

## 3. Methods and feasibility

The documented process takes text from an already extracted syllabus, identifies candidate dates and writes a checklist with supporting quotations. The synthetic text, expected answers and offline test command were available. Scanned-PDF extraction was not part of the run; the fallback is to require extracted text and flag files that need manual review.

## 4. Evaluation

The held-out synthetic set contains 12 labeled deadlines. The stated pass bar was at least 9 correct dates with no invented date; it met that bar on this set. That test addresses extraction, not calendar integration.

| Claim | Evidence and locator | Reviewer check | Status |
|---|---|---|---|
| At least 9 correct deadlines with no invented date | Synthetic evaluation set and runtime test receipt | The receipt records 10 correct, 2 missed and 0 invented dates; the baseline found 7 | Verified on these 12 examples |
| Handles scanned syllabi | Not provided | No scans were checked | Unverified |

## 5. Overall assessment

The prototype is useful for preparing a staff-reviewed checklist, and the shared inputs make the baseline comparison meaningful. Its main gap is exception handling. Add a separate set containing cancellations, substitutions and prose exceptions, then report misses and invented dates separately. Confidence is limited to the synthetic inputs and the recorded container run.

## Open questions and responses

**Earlier self-audit:** Not supplied in this example. Both questions are newly raised.

| ID | Open-ended question and source | What would address it? | Response, evidence and status |
|---|---|---|---|
| D-01 | Why require pre-extracted text instead of accepting scanned PDFs? See the documented input format. | A short explanation of the cost, scope, or accuracy trade-off, and what users should do with a scan. | New; open. |
| V-01 | How should the extractor handle dates superseded by a later exception? The held-out result missed two prose exceptions. | One labeled exception example and a rerun of the baseline and candidate at the same scope. | New; open. |


## Background references

- [Northwestern Engineering Design and Communication: Final Reports](https://www.nuwrite.northwestern.edu/communities/design/docs/engineering-design-and-communication-principles-and-practice/chapter_23.pdf)
- [DARPA Heilmeier Catechism](https://www.darpa.mil/work-with-us/heilmeier-catechism)
- [Journal of Open Source Software review criteria](https://joss.readthedocs.io/en/latest/review_criteria.html)
- [ACM artifact review and badging](https://www.acm.org/publications/policies/artifact-review-badging)
