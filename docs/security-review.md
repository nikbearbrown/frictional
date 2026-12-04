# Defensive security review

Use this on source you own or have permission to review:

```sh
frictional security ./my-project --out ./security-review
frictional audit ./my-project --security --out ./frictional-review
```

The first command reads a local folder and writes `security.md` and `security.json`. The second adds a separate `security-review` dimension and verification next steps to the usual Frictional report. For the security-only path, use a local checkout. The regular Frictional audit still accepts its normal targets; fetching a GitHub target is separate from the offline security pass. Adding `--security` never activates Frictional's optional container runner. Findings do not affect process evidence, GLP components, or grades.

## What it checks

| Area | Static signals | What a reviewer still checks |
| --- | --- | --- |
| Credentials | Secret-bearing filenames such as `.env` and private-key extensions; names only | Whether they contain real values or are tracked; rotate confirmed exposures and report privately |
| CI and deployment | Text patterns for broad GitHub Actions write permissions and privileged Compose services | Effective job permissions, environment approvals and runtime privileges |
| n8n | Active exports, schedule and webhook nodes, model/tool co-presence, external data paths, executable nodes | Whether untrusted input actually reaches a tool, who approves it, what it sends, and whether a denied action has zero side effects |
| Python | Selected AST patterns for direct subprocess shell use and disabled HTTP TLS verification | Whether the call is reached, which data reach it, and whether safeguards are effective |

The n8n rules are an inventory of recognizable node types, not data-flow analysis. For example, a workflow with a model and email node is a review lead even if a real approval gate already exists. The scanner cannot establish that a named approval node controls every path, including retries or fallbacks. CI and Compose patterns are not full YAML parsers. Python imports, indirect calls and other languages may fall outside coverage.

The pass uses no model, executes no project code, and sends nothing anywhere. It never opens recognized credential files. It reports relative file paths and line numbers where available, not snippet text, command arguments, URLs, or credential values. Reports may still contain private filenames and must be reviewed before sharing. The scanner skips VCS metadata, common generated or vendor directories, symlinks, hardlinks and special files. It bounds traversal, file reads and emitted findings and reports observed omissions. Coverage is always limited to the file types and signals above. There is no CVE lookup, active testing, grade or security clearance. Exit 0 means the report was written, not that a project passed.

## Human review of an agentic workflow

1. Trace who can trigger it and what data cross into the agent. Treat retrieved content as data, not authorization.
2. List each tool, its credential scope, its permitted destinations, and what it can change or disclose.
3. Trace approval or policy enforcement to the action itself. Check that rejection, timeout, retry and fallback cannot silently expand permission.
4. Check what leaves the system and what is retained, including private payloads in logs. Confirm that published receipts are safe to share.
5. In an approved isolated test environment, use synthetic fixtures to verify denial, cancellations and duplicate delivery without calling real services. Keep the results separate from static findings.

## Sources and selection

- [Bear Brown Agents package contract](https://github.com/nikbearbrown/Agents/blob/f39e8b11/ARCHITECTURE.md) and [security policy](https://github.com/nikbearbrown/Agents/blob/f39e8b11/SECURITY.md): distinguish source from runtime evidence, separate credentials from workflow exports, and review side effects before activation. The [email approval example](https://github.com/nikbearbrown/Agents/tree/f39e8b11/agents/very-simple-human-in-the-loop-system-email-with-ai-e-imap) and [advisory monitoring example](https://github.com/nikbearbrown/Agents/tree/f39e8b11/agents/monitor-security-advisories) were read as workflow descriptions, not imported or run.
- [AI Build Planner](https://github.com/nikbearbrown/bear-brown-tools/blob/3a7271f/skills/ai-build-planner/SKILL.md) and [Software Design Doc](https://github.com/nikbearbrown/bear-brown-tools/blob/3a7271f/skills/software-design-doc/SKILL.md): document trust, handoffs, verification and risk instead of assuming controls.
- The Hetzner GitSkills snapshot was searched by skill path for security review, threat modeling, secure coding, prompt-injection prevention, agent governance and workflow design. Exact-name metadata matches: 1,505 security-audit paths, 2,547 security-review paths, 210 threat-modeling paths, 221 agent-governance paths, 32 agentic-workflow paths, 76 secure-coding paths, and 1 prompt-injection-prevention path. These are occurrences, not unique or approved skills. Separately read the public upstream [LuminaCode threat-modeling skill](https://github.com/GongShichen/LuminaCode/blob/7c499726b0a83ac76b43b10be1422fdc4100dd2f/.Lumina/SKILLS/security-threat-model/SKILL.md) for the distinction between trust boundaries, evidence and assumptions. An indexed Project Sanctuary workflow skill no longer appeared at its stored path in the current upstream, so it was not used. No downloaded instructions were installed or run.
- [OWASP: Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) informs the human review's least privilege and approval checks.

The implementation is original. It does not import third-party workflows, execute downloaded skill instructions, or inherit their permissions.

## Agentic validation and blast radius

[Key Terms: Validating Agentic AI](https://www.youtube.com/watch?v=l1E3zYOnPDQ) introduces 32 terms in four groups. Frictional turns each term into a review question instead of treating a checklist as proof. A model-enabled n8n export detected in the bounded source scan adds the section automatically. For tool-calling Python, MCP, or other projects not detected, opt in with `--agentic`. This still does not execute the agent. The agentic review is distinct from the optional static security findings and the learning assessment.

```sh
frictional audit ./my-agent --security --agentic --out ./agent-review
frictional security ./my-agent --agentic-evidence ./review-evidence.json --out ./security-review
```

| Lesson group | What the report asks you to establish |
| --- | --- |
| From answer to action | What changes in the world, who approved it, what is recorded, and whether independent destination state agrees with the completion claim |
| What agents lack | Who the agent serves, what it knows about its own reach, where it should defer, what data can cross contexts, and how authority is verified |
| Failure types and lenses | Whether a targeted fix closes the problem or the design needs a boundary; use data validation, explainability, fairness, and robustness separately |
| Multi-agent failures and controls | Test the whole chain for propagation, provenance, mistaken identity, circular checks, retries, loops and hard resource limits; distinguish a control from a lucky refusal |

For each significant operation, record what was **intended**, what the approved evidence **observed**, and the **claimed enforced cap**. Keep different units and time windows separate. A run that touches one record does not show that the credential can only reach one. Ask what becomes reachable if one control fails, including read or indirect disclosure, irreversible writes, downstream fan-out, aggregate consumption, and recovery. To bound exposure, review effective tool and credential permissions, independent authorization, isolation, destinations and hard limits. Confirm any critical control from independent evidence before relying on it.

Optional evidence JSON is supplied by a reviewer, not read automatically from the target. Use counts and enumerated outcomes only, never names, credentials, raw logs, or student records. Keep the underlying dated receipts and revision linkage separately. For example:

```json
{
  "schema_version": 1,
  "checks": {
    "gating-condition": {"result": "gap", "basis": "source-review"},
    "false-success-catch": {"result": "supported", "basis": "synthetic-fixture"}
  },
  "reach": [
    {"action": "write", "unit": "records", "window": "per-run", "intended": 1, "observed": 4, "enforced_cap": null, "basis": "synthetic-fixture"}
  ]
}
```

Check keys are the hyphenated IDs listed in the generated report. Results are `supported`, `gap`, or `not-applicable`; an omitted check is **not assessed**. Bases are `source-review`, `independent-observation`, `synthetic-fixture`, or `self-report`. A self-report remains a claim, not an independent check. Supported actions are `read`, `disclose`, `write`, `delete`, `send`, `spend`, and `consume`. Units are `records`, `files`, `repositories`, `accounts`, `recipients`, `messages`, `actions`, `requests`, `tokens`, and `cents`. Windows are `per-action`, `per-run`, `per-hour`, `per-day`, and `total`. Use `null` for unknown counts. If observation exceeds intended scope or contradicts the claimed cap, the report calls it out. It does not treat a fixture or a claimed cap as a proven production bound.

The lesson distinguishes course text, glossary entries, computations, simulations, illustrative data and conceptual diagrams. Its example numbers are not evaluation data. A lesson-derived criterion with nothing supplied is still unassessed.
