# Suggested delegation contract

Frictional's audit report proposes a delegation contract for the person running the
audit. It adapts [Gru's AI Build Planner](https://www.bearbrown.co/skills/ai-build-planner)
and [Delegation and Trust](https://www.youtube.com/watch?v=HLXswL7Lbo0). The contract
appears in `report.md`; `delegation.json` is its machine-readable companion to
`report.json`. Rendering a v2 report regenerates both views of the contract. The
original report JSON contract is unchanged.

## Who does what

- **AI executes:** deterministic checks: run local Python assertions, compare expected and actual values, and produce a receipt. A test can say pass, fail, or not run. None of those states grants approval.
- **Human only:** formulate the work, set stakes, exercise domain judgment, take responsibility, and sign off. No AI can accept risk or sign on a human's behalf.
- **Hybrid with human checks:** AI assembles bounded evidence; the human independently verifies what happened, interprets what it means, and owns the decision. Keep the two assignments explicit.

The map gives each step an owner, inputs, outputs and a testable handoff, plus
who checks it, where a failure goes, what to retain in the audit trail, and who
signs off if approval is needed. It also links steps to Frictional's evidence and
carries up to 12 project-specific recommendations from Next steps. A gate is
not met because a row exists or because the agent reports that it passed.

## Use the contract

Replace role placeholders with the accountable people. Use the five Gru questions:
verification cost, stakes, distribution match, reversibility, and audit trail
clarity. Specify who reviews exceptions and checks consequential handoffs before
the next phase. For agentic systems, require a human owner to set the blast-radius
limits and verify consequential actions against independent evidence. Record what
the human actually checked and what changed. Compare reviewer overrides with
independently audited errors on the same cases where possible; a difference calls
for review rather than proving over- or under-trust.

The report doesn't run these tasks, infer the owner, validate approval, or score
anyone's learning. The role recommendations are defaults to confirm, not runtime
permissions. Scope gaps stay open until a person resolves them.

## Popperian falsifiability: make failure possible

Every suggested gate names the condition that would stop the handoff. For a
deterministic check, keep a known-good case and a known-bad case, and confirm
the check accepts one and rejects the other. A Python assertion that passes
even when you deliberately provide an incorrect result is not reliable
evidence. For judgment, name a concrete counterexample or evidence that would
change the human's decision. If no result could change the decision, call it a
policy choice or an opinion, not a test. Record pass, fail, or inconclusive;
missing evidence and untested conditions do not clear a gate.
