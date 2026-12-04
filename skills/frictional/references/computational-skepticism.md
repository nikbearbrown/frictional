# Computational Skepticism verification pass

Frictional already inventories versioned evidence, traces the stated workflow, checks evaluation design, distinguishes test designs from results, and can preserve runtime receipts. These are necessary, not sufficient. A test path, a green badge, a chart, or a long process log does not establish that the central claim is independently checkable. Use this pass to connect the scholarship and the software to a decision a different reviewer could reproduce or challenge.

Use the course's sequence: **Predict → Build → Use → Ship → Verify**. Review each material claim in proportion to the cost of being wrong; do not create a score for a person. For broad AI assurance questions, use the [Computational Skepticism audit skill and crosswalk](https://github.com/nikbearbrown/computational-skepticism-skill/blob/main/book-crosswalk.md) as optional deeper lenses, within the authorized scope.

## Verify the claim, not the artifact's appearance

1. **State the testable claim.** Separate existence from functional correctness, empirical performance, mechanism or causation, and authorization or safety. Name the affected user, the conditions, and the consequence if the claim is wrong. Start with the consequential claims, not the easiest artifacts to count.
2. **Fix the expectation before the check.** Record the input, expected result, baseline, and a result that would refute the claim. For new audits, choose one ordinary case and one benign edge case, negative control, or known counterexample where applicable. Compare like with like. If outcomes were already seen, label a rule chosen afterward as exploratory.
3. **Choose an independent check that fits the claim.** Prefer deterministic recomputation for arithmetic, units, identifiers, schemas, and exact behavior; use static code inspection for bounded source claims; use authorized version-matched receipts and independently chosen fixtures for runtime claims. Use an AI reviewer to locate evidence and propose cases, not as an oracle merely because it agrees with the generator. For intent, accessibility, interpretation or high-consequence decisions, identify the qualified human reviewer and what they must inspect. Do not use two prompts to the same model as independent replication.
4. **Trace the result to primary evidence.** Give an exact locator, version, inputs and conditions. Recompute a reported number when the authorized inputs permit it: numerator, denominator, units, baseline, exclusions and missing values. Check held-out coverage, leakage, false positives and false negatives when relevant; report subgroup limitations without guessing identities. Inspect a chart's encoding and underlying data, not only its caption. For agent workflows, distinguish plan, authorization, attempted action, receipt, resulting state and recovery; flag an absent receipt rather than treating the agent's self-report as confirmation.
5. **Give a bounded verdict and a handoff.** Mark a claim verified under named conditions, partly verified, contradicted by observed evidence, or unverified. For unverified claims, distinguish not supplied, inaccessible and not checked. Separate verification of one example from validity in the target population, a reproduction from a replication, and calibration from a model's confidence number. Preserve the original failure and the retest when evidence changes. Name who must decide, what evidence would change the decision, and one check that would close the main gap.

## Verification record for each material claim

| Claim and scope | Expectation or falsifier | Independent check and exact locator | Observed result and conditions | Disposition, limitation and next check |
|---|---|---|---|---|
| [One consequential claim] | [Expected outcome, baseline and what would disagree] | [Deterministic check, source inspection, run receipt, or human review; mark proposed versus performed] | [Actual outcome, or state why absent] | [Status, remaining uncertainty, next check and reviewer] |

Do not expand access, run code, exercise attack paths, or make deployment decisions to fill the table. Runtime remains a separately authorized offline pass. Clinical, legal, security, or other consequential assurances are not established by this workflow alone.

### Course review: independent verifiability matters

When the supplied rubric requires independent verification, an instructor or authorized assistant should be able to locate the exact work, see the claim and expected result, and check the evidence without trusting the student's narration. If a material result cannot be independently checked because the required evidence was not provided or the submission does not give reviewers usable access, flag it prominently. **That is a substantive submission deficiency and may warrant a substantial deduction under the applicable rubric.** Cite the relevant criterion, identify the specific check that was blocked, and say what would make it verifiable. Do not grade automatically, invent penalties, infer misconduct, or mark unverified functionality as failed. If the blockage is in the reviewer's tooling, permissions unrelated to the submission, or the intentionally limited audit scope, say so and do not attribute it to the student. The instructor applies any deduction and decides whether to accept corrected evidence.

## Revision evidence: show what changed and why

A polished first pass is not evidence of iteration. For consequential changes, have the reviewer reconstruct at least one real **before → observation → change → recheck** sequence:

- **Before:** A pinned revision, dated draft, initial output, or first prediction. State the original behavior or assumption.
- **Trigger:** An observed test failure, reviewer feedback, usability finding, unexpected result, or deliberate comparison. Name the evidence and why it mattered.
- **Change:** A focused diff, dated changelog entry linked to the work, PR, or before/after artifact. Say what the team actually changed and, where relevant, what it rejected or rolled back. Distinguish tool assistance from the recorded human decision without trying to infer either from style.
- **Recheck:** The same or comparable check at the new revision. Record what improved, what stayed unresolved, and any changed inputs or conditions that make the results non-comparable. A failed iteration can still be strong evidence if it is traceable and honestly reported.

A changelog entry is an index to evidence, not proof by itself. Use an inspectable receipt, diff, dated draft, or reviewer record. A single final commit or missing Git history does not prove there were no revisions; alternative dated records can support the same chain. Do not grade by commit count, apparent hours, churn, or claimed AI use. If a course rubric requires documented iteration and the submitted record omits it or makes the changes unverifiable, flag the specific criterion and missing link: the instructor may apply a substantial deduction. Do not deduct automatically or treat limits introduced by the auditor's copy as student omissions.

**Synthetic example:** A first build silently treated a blank amount as zero. An edge-case test showed the resulting total was wrong for the requirement. The next candidate rejects blank values with a clear error. Report the exact diff and the output of rerunning both the blank and normal cases. If the second check has not been run, label the fix proposed or inspected but unverified, not successful.

### Synthetic example

**Claim:** The CSV totaler correctly handles a missing amount. **Expectation:** Unknown amounts should be rejected, not coerced to zero. **Check:** A standard-library test used one normal two-row fixture and a second fixture with a blank amount. **Observed:** The normal input totaled 15.50; the blank-input case returned 10.00 and failed the assertion. **Disposition:** The scoped normal-path claim is verified; the missing-value claim is contradicted for that fixture. This does not establish how all file formats or failures behave. **Next check:** Reject the blank with a clear error, then rerun both fixtures against the same revision.

Sources: [course chapters](https://github.com/nikbearbrown/computational-skepticism-for-ai/blob/main/chapters/README.md) and [companion auditing procedure](https://github.com/nikbearbrown/computational-skepticism-skill/blob/main/SKILL.md).
