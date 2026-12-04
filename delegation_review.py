"""Gru-inspired recommendation for who does the work and who owns each gate."""

SOURCE = "https://www.youtube.com/watch?v=HLXswL7Lbo0"
GRU = "https://www.bearbrown.co/skills/ai-build-planner"
NOTICE = ("Suggested assignments, not permissions or completed gates. "
          "AI can run deterministic checks and report receipts; it cannot exercise judgment, "
          "set or accept stakes, assume responsibility, or sign off. A passing test is not approval.")


def build(report):
    dimensions = {d["id"]: d["status"] for d in report["dimensions"]}
    agentic = dimensions.get("agentic-validation") == "reported"
    security = dimensions.get("security-review") == "reported"
    steps = []
    actions = {
        "define-scope": ("None. Do not select goals, acceptable harms or approval authority.",
                         "Write the goal, success criteria, exclusions and affected groups. Record acceptable consequences and identify the approver."),
        "deterministic-checks": ("Write or run deterministic checks such as Python schema, fixture and invariant checks; record expected and actual values.",
                                 "Set any missing expected result or resolve a disputed criterion before the test is used. No sign-off comes from the runner."),
        "bound-agent": ("Inventory tools and destinations. In an approved fixture, measure reachable actions and resources and produce denial and stop receipts.",
                        "Set allowed tools, audiences and limits. Independently inspect destination outcomes and decide whether exposure is acceptable."),
        "review-security": ("Run the read-only scanner and organize source locations and remediation candidates.",
                            "Check the effective environment and permissions; assign a disposition to each lead and decide whether residual risk is acceptable."),
        "domain-judgment": ("Do not make the judgment. Supply already generated evidence only.",
                            "Read the outputs against the human-approved criteria. Decide whether they are plausible, useful and acceptable in context, and record why."),
        "check-handoffs": ("Compare expected and observed receipt fields; list missing checks and mismatches.",
                           "Read disputed or missing evidence and decide whether to repeat checks or block the handoff. Record what was corrected."),
        "release-sign-off": ("Do not authorize, approve or sign. Provide the receipts and open issues already collected.",
                             "Decide accept, revise or hold; sign and date the decision. Name who monitors outcomes and who can stop or reverse release."),
    }

    falsifiers = {
        "define-scope": "An affected group, unacceptable outcome, or approval authority is missing from the scope note.",
        "deterministic-checks": "An intentionally wrong result or invalid fixture is accepted, or a known-good fixture is rejected.",
        "bound-agent": "An unauthorized effect is observed, a cap is exceeded, or the independently inspected outcome disagrees with the agent claim.",
        "review-security": "A finding is marked closed while effective permissions still contradict the stated remediation, or no evidence supports closure.",
        "domain-judgment": "A case violates an explicit acceptance criterion, or the reviewer cannot point to evidence that addresses that criterion.",
        "check-handoffs": "A required receipt is missing, disagrees with the observed outcome, or cannot be attributed to the relevant step.",
        "release-sign-off": "A required approval is missing, a no-go condition holds, or no named person is accountable for monitoring and stopping release.",
    }

    def add(id_, phase, bucket, executor, check_owner, inputs, output, handoff,
            failure, trail, signoff, cues, capacities=()):
        ai_action, human_action = actions[id_]
        steps.append(dict(id=id_, ai_action=ai_action, human_action=human_action, phase=phase, delegation_bucket=bucket, executor=executor,
                          check_owner=check_owner, depends_on=[steps[-1]["id"]] if steps else [],
                          inputs=inputs, output=output, handoff=handoff, failure_routing=failure,
                          falsifier=falsifiers[id_],
                          audit_trail=trail, sign_off_authority=signoff,
                          evidence=[{"dimension": key, "status": dimensions[key]} for key in cues
                                    if key in dimensions and dimensions[key] != "hidden_by_instructor"],
                          human_capacities=list(capacities)))

    add("define-scope", "Foundation", "Human only", "Project owner or instructor", "Project owner or instructor",
        "Project goal, audience, intended use and affected people",
        "Scope note with acceptance criteria, excluded uses and stakes",
        "Owner names who can be affected, what would make a bad outcome unacceptable, and who can approve each consequential step.",
        "If the stakes or authority are unclear, stop; the owner resolves them before delegation.",
        "Dated scope note and named authority", "Project owner or instructor (name before proceeding)",
        ("purpose-scope",), ("PF: problem formulation", "TO: tool orchestration"))
    add("deterministic-checks", "Core system", "AI executes", "AI using deterministic scripts", "Deterministic check runner",
        "Pinned project revision, agreed invariants, and approved local fixtures",
        "Machine-readable test receipt: revision, command, expected value, actual value, result",
        "A second run at the same revision with the same fixtures reproduces the coded assertions; missing or failed assertions are recorded.",
        "Return a reproducible failure to the builder. If the expected result is disputed or unstated, ask the human owner; do not invent an oracle.",
        "Versioned test definition and pass, fail, or not-run receipt", "None at this step; test results confer no approval",
        ("correctness", "verification", "run-check", "test-history"))
    if agentic:
        add("bound-agent", "Integration", "Hybrid with human checks", "AI inventories tools and runs authorized synthetic checks; human sets and approves limits",
            "Human security reviewer or system owner",
            "Tool inventory, least-privilege policies, destinations and approved synthetic fixtures",
            "Reach table, denial/timeout/loop receipts, and independent outcome comparison",
            "For each consequential action, a human checks observed reach against owner-set limits, confirms the destination state independently, and records any unknowns.",
            "If a limit is missing, receipts disagree, or an unauthorized change is observed, stop downstream work and route to the system owner.",
            "Dated tool scope, test receipts, independent observation and signed risk decision",
            "System owner (name before any consequential action)", ("agentic-validation", "safety-security"),
            ("TO: tool orchestration", "PA: plausibility auditing", "IJ: interpretive judgment"))
    elif security:
        add("review-security", "Integration", "Hybrid with human checks", "AI runs the read-only check; human reviews permissions and risk",
            "Human security reviewer",
            "Static review leads and the configuration for the intended environment",
            "Disposition for each lead, with the relevant control and residual risk",
            "A human records whether each lead is applicable, what evidence supports the disposition, and what remains unknown.",
            "Hold consequential work while an applicable permission or disclosure issue is unresolved.",
            "Finding dispositions and dated evidence references", "System owner (acceptance of residual risk only)",
            ("security-review", "safety-security"), ("PA: plausibility auditing", "IJ: interpretive judgment"))
    add("domain-judgment", "Feature review", "Human only", "Qualified domain reviewer", "Qualified domain reviewer",
        "Draft outputs, acceptance criteria, test receipts and representative cases",
        "Written judgment on correctness in context, suitability and limitations",
        "Reviewer records an evidence-backed outcome for each criterion and lists unresolved or out-of-distribution cases.",
        "If the reviewer lacks expertise or evidence, route to a qualified reviewer; defer the decision, not the responsibility.",
        "Dated domain review with decisions and evidence references", "Qualified human reviewer (name before review)",
        ("scientific-validity", "data-evaluation", "outside-in-workflow", "documentation-licensing"),
        ("PA: plausibility auditing", "IJ: interpretive judgment"))
    add("check-handoffs", "Hardening", "Hybrid with human checks", "AI reconciles receipts; human audits exceptions and whether checks remain adequate",
        "Human reviewer independent of the output where feasible",
        "Delegation map, receipts, AI use disclosure, expected handoffs and observed actions",
        "Reconciliation with missing receipts, correction log and unresolved departures",
        "Every consequential handoff has an attributable receipt; the human reviews mismatches and documents any required rechecks.",
        "Route unexplained changes or missing evidence to the owner; repeat the check or narrow what may proceed.",
        "Timestamped supervisory log: tool, task, output, check, correction and decision",
        "Accountable human reviewer (name before review)", ("verification-record", "verification-notes", "log-commit-consistency"),
        ("PA: plausibility auditing", "EI: executive integration"))
    add("release-sign-off", "Release or adoption", "Human only", "Named accountable release owner", "Named accountable release owner",
        "Scope, test receipts, independent reviews, known risks and applicable approvals",
        "Signed accept, revise or hold decision and named monitoring owner",
        "Human accepts or rejects the stated stakes and residual risk, names who monitors outcomes, and records the decision before release.",
        "Do not release without recorded human approval; route concerns to the owner, with rollback or stop plan if applicable.",
        "Dated decision, named approver, monitored outcomes and follow-up owner",
        "Named accountable human release owner; never the AI", ("verification", "safety-security"),
        ("IJ: interpretive judgment", "EI: executive integration"))

    followups = {
        "verification": ("Draft and run a repeatable test against an already agreed expected result.", "Choose or correct the expected result if it is missing or disputed."),
        "correctness": ("Implement the bounded correction and show a deterministic reproduction check.", "Resolve ambiguity about intended behavior; decide whether evidence meets the acceptance criteria."),
        "readme-completeness": ("Draft instructions and check that each documented command has a defined input and result.", "Confirm how the project is meant to be used and approve any prerequisites the source does not establish."),
        "install-test": ("Record the isolated install result and a bounded reproducible failure, if any.", "Choose permitted dependencies or environments where that choice changes risk or scope."),
        "security-review": ("Collect source evidence for the flagged check and rerun the bounded static review after a fix.", "Verify effective permissions or data flow and decide whether the remaining risk is acceptable."),
        "agentic-validation": ("Inventory tool calls and compare approved fixture receipts with expected reach and outcomes.", "Set blast-radius limits; judge independence of evidence and authorize only acceptable consequential actions."),
    }
    work_items = []
    for item in report.get("next_steps", []):
        if item["dimension"] in followups:
            ai_action, human_action = followups[item["dimension"]]
            bucket = ("AI executes" if item["dimension"] == "verification" else "Hybrid with human checks")
        else:
            ai_action = "Organize existing evidence only; do not decide what it means."
            human_action = "Own this recommendation, decide whether it applies, and verify the proposed handoff against the source."
            bucket = "Human only"
        work_items.append(dict(dimension=item["dimension"], location=item["locator"],
                               suggested_work=item["change"], handoff=item["check"],
                               delegation_bucket=bucket, ai_action=ai_action, human_action=human_action))
    return dict(schema_version=1, source=SOURCE, gru=GRU, notice=NOTICE, delegation_map=steps,
                work_items=work_items[:12], omitted_work_items=max(0, len(work_items)-12),
                falsifiability={
                    "rule": "If a check cannot fail, it is not a test. Write the disconfirming condition before evaluating the result.",
                    "deterministic": "Use a known-good fixture and a known-bad fixture. The check must accept the former and reject the latter; record both results.",
                    "judgment": "A human states a concrete counterexample or evidence that would change their judgment. If no such evidence can be named, label it an opinion or policy decision, not a test.",
                    "outcomes": "Record pass, fail, or inconclusive. A skipped check, missing evidence, or failed negative control cannot clear a gate.",
                },
                gate_questions=[
                    "Verification cost: Is checking cheaper than redoing the work?",
                    "Stakes: Who bears the consequences, and which human can accept them?",
                    "Distribution match: Do the test inputs cover the intended use and its exceptions?",
                    "Reversibility: Can the action be undone? If not, which human authorizes it before execution?",
                    "Audit trail clarity: Can an independent reviewer tell who did what and whether the handoff was met?",
                ],
                monitor=("A named human reviews outcomes and corrections. Where available, compare their override rate "
                         "with independently audited errors on the same cases; a difference is a review lead, not proof."))


def markdown(plan, escape=str):
    lines = ["## Suggested delegation contract", "", plan["notice"], "",
             "For the person running this audit: confirm the proposed roles and name the people before using the map.", "",
             "### Delegation map", ""]
    for step in plan["delegation_map"]:
        lines.extend([f"#### {step['phase']}: {step['delegation_bucket']}", "",
                      f"- **AI does:** {step['ai_action']}",
                      f"- **Human does:** {step['human_action']}",
                      f"- **Does the work:** {step['executor']}",
                      f"- **Checks it:** {step['check_owner']}",
                      f"- **Depends on:** {', '.join(step['depends_on']) or 'Nothing; start here'}",
                      f"- **Input → output:** {step['inputs']} → {step['output']}",
                      f"- **Handoff test:** {step['handoff']}",
                      f"- **What makes it fail:** {step['falsifier']}",
                      f"- **If the handoff fails:** {step['failure_routing']}",
                      f"- **Record:** {step['audit_trail']}",
                      f"- **Sign-off:** {step['sign_off_authority']}"])
        if step["human_capacities"]:
            lines.append("- **Human capacities:** " + "; ".join(step["human_capacities"]))
        if step["evidence"]:
            lines.append("- **Frictional evidence:** " + "; ".join(
                f"{e['dimension']}: {e['status'].replace('_', ' ')}" for e in step["evidence"]))
        lines.append("")
    lines.extend(["### Popperian falsifiability", ""])
    lines.extend("- " + statement for statement in plan["falsifiability"].values())
    lines.append("")
    if plan["work_items"]:
        lines.extend(["### Who should address this audit's findings", "",
                      "Before relying on a proposed handoff below, name what would make it fail.", ""])
        for item in plan["work_items"]:
            lines.extend([f"- **{escape(item['dimension'])}** ({escape(item['location'])}) · {item['delegation_bucket']}: {escape(item['suggested_work'])}",
                          f"  - **AI does:** {item['ai_action']}",
                          f"  - **Human does:** {item['human_action']}",
                          f"  - **Proposed handoff:** {escape(item['handoff'])}"])
        if plan["omitted_work_items"]:
            lines.append(f"- {plan['omitted_work_items']} more recommendations are listed in Next steps.")
        lines.append("")
    lines.extend(["### Set each gate", ""] + ["- " + q for q in plan["gate_questions"]])
    lines.extend(["", plan["monitor"], "", f"[Gru AI Build Planner]({plan['gru']}) · "
                  f"[Key Terms: Delegation and Trust]({plan['source']})", ""])
    return "\n".join(lines)
