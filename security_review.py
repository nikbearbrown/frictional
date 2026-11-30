"""Bounded, read-only security review for local projects and workflow exports."""

import ast
import json
import os
from pathlib import Path
import re
import stat


MAX_ENTRIES = 6000
MAX_FILES = 250
MAX_BYTES = 256 * 1024
MAX_DEPTH = 12
MAX_FINDINGS = 40
SKIP = {".git", ".venv", "node_modules", "vendor", "dist", "build", "__pycache__"}
SAFE_PATH = re.compile(r"[A-Za-z0-9_./@+ -]{1,220}")
WRITE_SCOPE = re.compile(r"\s*(?:contents|actions|packages|deployments|id-token|issues|pull-requests|checks|statuses)\s*:\s*write\s*(?:#.*)?$")
RULES = {
    "SEC-01": ("Verify secret storage", "Keep real secrets outside project snapshots; rotate any exposed value.",
               "Confirm the file is a placeholder, or remove it from tracked artifacts and verify rotation privately."),
    "SEC-02": ("Review broad CI write permissions", "Set least-privilege permissions per job; document each write scope.",
               "Review effective permissions for every job and confirm writes are limited to the intended job."),
    "SEC-03": ("Review active or scheduled workflow settings", "Keep imports inactive until owners approve triggers and destinations.",
               "Confirm trigger exposure, ownership, and approval before enabling the workflow."),
    "SEC-04": ("Review model-to-tool authorization", "Keep tool authorization outside the model; require a human decision before sensitive writes or disclosures.",
               "In an approved synthetic environment, confirm a denied action causes no side effect."),
    "SEC-05": ("Review workflow destinations and data minimization", "Allowlist destinations and send only the fields needed; avoid retaining private inputs in logs.",
               "Review destination and payload mappings; verify approved fixtures contain only expected fields."),
    "SEC-06": ("Review executable workflow nodes", "Restrict code nodes and isolate their execution without unnecessary credentials or network.",
               "Review the code and verify the configured runtime grants only necessary capabilities."),
    "SEC-07": ("Review privileged container settings", "Remove privileged mode or document why a narrower capability cannot work.",
               "Confirm the deployed configuration no longer grants unnecessary privilege."),
    "SEC-08": ("Review Python subprocess shell use", "Prefer an argument list with shell interpretation disabled.",
               "Confirm any target-controlled input is passed as data, not shell syntax."),
    "SEC-09": ("Review disabled TLS verification", "Keep certificate verification on; use an approved trust store for private services.",
               "Confirm the client rejects an untrusted certificate in an approved local fixture."),
}
LIMIT = ("Review leads, not verified vulnerabilities. No project code, workflow, tests, or prompts were executed; "
         "no network calls were made by the security check. No dependency CVE or live authorization checks. "
         "Unrecognized files and controls may be outside coverage; no flags is not a security clearance.")
ALTERNATIVE = "The file may be a template, or an effective control may be configured outside this snapshot."


def is_workflow_candidate(path: str) -> bool:
    parts = path.lower().split("/")
    return parts[-1].endswith(".json") and (
        "workflow" in parts[-1] or any(p in {"workflows", "n8n"} for p in parts[:-1]))


def collect(root: Path) -> dict:
    counts = dict(entries=0, files=0, unreadable=0, skipped=0, workflow_exports=0, ci_files=0, container_files=0, python_files=0, agentic_exports=0)
    issues = set()
    limited = False

    def add(rule, path, line=None):
        nonlocal limited
        locator = (path if SAFE_PATH.fullmatch(path) and not any(len(part) > 80 for part in path.split("/"))
                   else "[path omitted]")
        key = (rule, locator, line or 0)
        if len(issues) < MAX_FINDINGS or key in issues:
            issues.add(key)
        else:
            limited = True

    def inspect(fd, name, path):
        nonlocal limited
        low = name.lower()
        if (low == ".env" or low.startswith(".env.") or low.endswith((".pem", ".key", ".p12", ".pfx"))
                or low in {"id_rsa", "id_ed25519", "credentials.json"}):
            if not any(part in {"example", "sample", "template", "dist"} for part in low.split(".")):
                add("SEC-01", path)
            return  # Presence only. Do not open secret candidates.
        ci = path.startswith(".github/workflows/") and low.endswith((".yml", ".yaml"))
        container = low in {"compose.yml", "compose.yaml", "docker-compose.yml", "docker-compose.yaml"}
        # Read candidate workflow JSON only, not arbitrary JSON or credential dumps.
        flow = is_workflow_candidate(path)
        python = low.endswith(".py")
        if not (ci or container or flow or python):
            return
        if counts["files"] >= MAX_FILES:
            limited = True
            return
        counts["files"] += 1
        try:
            flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
            with os.fdopen(os.open(name, flags, dir_fd=fd), "rb") as handle:
                inf = os.fstat(handle.fileno())
                if not stat.S_ISREG(inf.st_mode) or inf.st_nlink != 1 or inf.st_size > MAX_BYTES:
                    counts["skipped"] += 1
                    return
                data = handle.read(MAX_BYTES + 1)
            if len(data) > MAX_BYTES:
                counts["skipped"] += 1
                return
            src = data.decode("utf-8-sig")
        except (OSError, UnicodeError):
            counts["unreadable"] += 1
            return
        if ci or container:
            counts["ci_files" if ci else "container_files"] += 1
            for line_no, line in enumerate(src.splitlines(), 1):
                if ci and (re.fullmatch(r"\s*permissions\s*:\s*write-all\s*(?:#.*)?", line) or WRITE_SCOPE.fullmatch(line)):
                    add("SEC-02", path, line_no)
                if container and re.fullmatch(r"\s*privileged\s*:\s*true\s*(?:#.*)?", line, re.I):
                    add("SEC-07", path, line_no)
            return
        if python:
            try:
                tree = ast.parse(src)
            except (ValueError, SyntaxError, RecursionError):
                counts["unreadable"] += 1
                return
            counts["python_files"] += 1
            modules = {"subprocess": set(), "requests": set(), "httpx": set()}
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        if alias.name in modules:
                            modules[alias.name].add(alias.asname or alias.name)
            for node in ast.walk(tree):
                if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                        and isinstance(node.func.value, ast.Name)):
                    continue
                name, method = node.func.value.id, node.func.attr
                kw = {k.arg: k.value.value for k in node.keywords if isinstance(k.value, ast.Constant)}
                if name in modules["subprocess"] and method in {"run", "Popen", "call", "check_call", "check_output"} and kw.get("shell") is True:
                    add("SEC-08", path, node.lineno)
                if (name in modules["requests"] | modules["httpx"] and
                    method in {"get", "put", "post", "patch", "delete", "request", "head", "Client", "AsyncClient"}
                    and kw.get("verify") is False):
                    add("SEC-09", path, node.lineno)
            return
        try:
            obj = json.loads(src)
        except (ValueError, RecursionError):
            counts["unreadable"] += 1
            return
        if not isinstance(obj, dict) or not isinstance(obj.get("nodes"), list) or not isinstance(obj.get("connections"), dict):
            return
        counts["workflow_exports"] += 1
        nodes = [n for n in obj["nodes"] if isinstance(n, dict) and n.get("disabled") is not True]
        types = {n["type"].casefold().rsplit(".", 1)[-1] for n in nodes if isinstance(n.get("type"), str)}
        agent = bool(types & {"agent", "toolagent", "openai", "anthropic", "chainllm"})
        external = bool(types & {
            "httprequest", "httprequesttool", "emailsend", "gmail", "gmailtool", "slack", "slacktool",
            "telegram", "telegramtool", "jira", "jiratool", "googlesheets", "googlesheetstool",
            "webhook", "respondtowebhook", "postgres", "postgrestool", "executeworkflow",
            "toolworkflow", "mysql", "discord", "s3", "notion", "mcpclienttool",
        })
        code = bool(types & {"code", "function", "functionitem", "executecommand", "toolcode"})
        counts["agentic_exports"] += int(bool(types & {"agent", "toolagent"}) or (agent and (external or code)))
        if obj.get("active") is True or types & {"scheduletrigger", "cron", "webhook"}:
            add("SEC-03", path)
        if agent and (external or code):
            add("SEC-04", path)
        if external:
            add("SEC-05", path)
        if code:
            add("SEC-06", path)

    def walk(fd, prefix, depth):
        nonlocal limited
        try:
            with os.scandir(fd) as entries:
                names = []
                for item in entries:
                    if counts["entries"] >= MAX_ENTRIES:
                        limited = True
                        break
                    counts["entries"] += 1
                    names.append(item.name)
            for name in sorted(names):
                path = f"{prefix}/{name}" if prefix else name
                try:
                    st = os.stat(name, dir_fd=fd, follow_symlinks=False)
                except OSError:
                    counts["unreadable"] += 1
                    continue
                if stat.S_ISDIR(st.st_mode):
                    if name in SKIP:
                        continue
                    if depth >= MAX_DEPTH or counts["entries"] >= MAX_ENTRIES:
                        limited = True
                        continue
                    try:
                        child = os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                        try:
                            walk(child, path, depth + 1)
                        finally:
                            os.close(child)
                    except OSError:
                        counts["unreadable"] += 1
                elif stat.S_ISREG(st.st_mode) and st.st_nlink == 1:
                    inspect(fd, name, path)
                else:
                    counts["skipped"] += 1
        except OSError:
            counts["unreadable"] += 1

    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        walk(fd, "", 0)
    finally:
        os.close(fd)
    findings = [
        dict(id=rule, title=RULES[rule][0], locator=f"{path}:{line}" if line else path,
             remediation=RULES[rule][1], check=RULES[rule][2])
        for rule, path, line in sorted(issues)
    ]
    return {"schema_version": 1, "coverage": counts,
            "coverage_limited": bool(limited or counts["unreadable"] or counts["skipped"]),
            "findings": findings, "limitations": LIMIT}


def coverage_summary(review):
    data = review["coverage"]
    return (f"Looked at {data['entries']} directory entries; parsed {data['workflow_exports']} n8n exports, "
            f"{data['ci_files']} CI files, {data['container_files']} Compose files, and {data['python_files']} Python files. "
            f"{len(review['findings'])} review leads. "
            f"Unreadable: {data['unreadable']}; skipped special or oversized files: {data['skipped']}. "
            f"Coverage limited: {'yes' if review['coverage_limited'] else 'no additional omissions detected beyond stated scope'}.")


def render(review):
    lines = ["# Security review", "", coverage_summary(review), "", review["limitations"], ""]
    for item in review["findings"]:
        # Use plain text in an indented code block for untrusted path characters.
        lines.extend([f"## {item['id']}: {item['title']}", "", f"    {item['locator']}", "",
                      item["remediation"], "", "Verify: " + item["check"], ""])
    if "agentic_validation" in review:
        from agentic_review import markdown
        lines.append(markdown(review["agentic_validation"]))
    return "\n".join(lines) + "\n"
