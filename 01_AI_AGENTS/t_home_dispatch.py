"""
T HOME - Multi-AI Task Splitter & Dispatcher
Splits an objective into isolated subtasks for Claude Code, Antigravity, Codex, etc.
Generates per-agent markdown briefs, RUN_PLAN.json, and Orca Orchestration CLI commands.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNS_DIR = ROOT / "01_AI_AGENTS" / "dispatch_runs"

AGENT_PROFILES = {
    "claude": {
        "display": "Claude Code",
        "orca_agent": "claude",
        "strengths": "Architecture, backend/API, deep code audit, CLI scripts, strict review",
    },
    "antigravity": {
        "display": "Google Antigravity",
        "orca_agent": "antigravity",
        "strengths": "UI/Frontend, live browser verification, multimodal video/image, Excel/reports",
    },
    "codex": {
        "display": "OpenAI Codex",
        "orca_agent": "codex",
        "strengths": "Fast isolated implementation, unit/regression tests, targeted bug fixes",
    },
    "grok": {
        "display": "Grok Worker",
        "orca_agent": "grok",
        "strengths": "Rapid prototyping, test generation, parallel research",
    },
    "l570": {
        "display": "ThinkPad L570 Master (n8n)",
        "orca_agent": None,
        "strengths": "24/7 orchestration, webhook/cron scheduling, cross-device routing",
    },
}

ROUTING_RULES = [
    ("antigravity", ["ui", "frontend", "css", "html", "browser", "video", "image", "anh", "excel", "xlsx", "dashboard", "design", "giao dien", "chart"]),
    ("codex", ["test", "unit", "pytest", "regression", "benchmark", "mock", "spec", "fix bug"]),
    ("l570", ["n8n", "cron", "schedule", "webhook", "24/7", "orchestrat", "l570"]),
    ("claude", ["backend", "api", "database", "sql", "auth", "security", "audit", "refactor", "cli", "script", "architecture", "server", "python"]),
]


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return (s[:36] or "task")


def auto_route_agent(text: str) -> str:
    low = text.lower()
    for agent, keywords in ROUTING_RULES:
        if any(k in low for k in keywords):
            return agent
    return "claude"


def parse_task_arg(raw_task: str, idx: int) -> dict:
    # Format: "agent:Title|Spec|OwnedPaths" OR "Title" (auto-routed)
    parts = [p.strip() for p in raw_task.split("|")]
    first = parts[0]
    agent = None
    title = first
    if ":" in first:
        cand, rest = first.split(":", 1)
        if cand.strip().lower() in AGENT_PROFILES:
            agent = cand.strip().lower()
            title = rest.strip()
    if not agent:
        agent = auto_route_agent(raw_task)
    spec = parts[1] if len(parts) > 1 and parts[1] else title
    owned = parts[2] if len(parts) > 2 and parts[2] else "(Specify disjoint paths before coding)"
    reviewer = "antigravity" if agent == "claude" else "claude"
    return {
        "task_num": idx,
        "task_id": f"T{idx:02d}",
        "agent": agent,
        "title": title,
        "spec": spec,
        "owned_paths": owned,
        "reviewer": reviewer,
        "worktree": f"wt-{idx:02d}-{slugify(title)}",
    }


def ps_quote(s: str) -> str:
    return '"' + s.replace('"', '`"') + '"'


def build_brief_md(run_id: str, objective: str, task: dict) -> str:
    prof = AGENT_PROFILES.get(task["agent"], {"display": task["agent"], "strengths": "General"})
    return "\n".join([
        f"# TASK BRIEF — {task['task_id']}: {task['title']}",
        "",
        f"- **Run ID:** `{run_id}`",
        f"- **Overall Objective:** {objective}",
        f"- **Assigned Agent:** `{task['agent']}` ({prof['display']})",
        f"- **Cross-Check Reviewer:** `{task['reviewer']}`",
        f"- **Isolated Worktree:** `{task['worktree']}`",
        f"- **Owned Paths (DO NOT edit files outside this scope):** `{task['owned_paths']}`",
        "",
        "## Specification",
        task["spec"],
        "",
        "## Rules & Definition of Done",
        "1. Work ONLY inside your assigned worktree / owned paths so parallel agents never conflict.",
        "2. Do not hardcode secrets, tokens, or credentials.",
        "3. Run relevant verification / tests and record exact command outputs.",
        "4. Write a concise summary of changed files and hand off to reviewer `" + task["reviewer"] + "`.",
        "",
    ])


def main():
    parser = argparse.ArgumentParser(description="T HOME Multi-AI Task Splitter & Dispatcher")
    parser.add_argument("--objective", required=True, help="High-level goal to split across AIs")
    parser.add_argument(
        "--task",
        action="append",
        default=[],
        help='Subtask spec: "agent:Title|Detailed spec|owned/paths" (agent optional; auto-routed if omitted). Repeat for multiple tasks.',
    )
    parser.add_argument("--plan", help="Optional JSON file containing {objective, tasks:[...]}")
    parser.add_argument("--execute-orca", action="store_true", help="Execute Orca orchestration commands immediately (only if orca CLI is installed)")
    parser.add_argument("--dry-run", action="store_true", help="Print plan without writing files")
    args = parser.parse_args()

    tasks = []
    if args.plan:
        pdata = json.loads(Path(args.plan).read_text(encoding="utf-8"))
        for i, t in enumerate(pdata.get("tasks", []), start=1):
            ag = (t.get("agent") or auto_route_agent(t.get("title", "") + " " + t.get("spec", ""))).lower()
            tasks.append({
                "task_num": i,
                "task_id": f"T{i:02d}",
                "agent": ag,
                "title": t.get("title", f"Task {i}"),
                "spec": t.get("spec", t.get("title", "")),
                "owned_paths": t.get("owned_paths", "(Specify disjoint paths)"),
                "reviewer": t.get("reviewer") or ("antigravity" if ag == "claude" else "claude"),
                "worktree": f"wt-{i:02d}-{slugify(t.get('title', f'task-{i}'))}",
            })
    elif args.task:
        for i, raw_t in enumerate(args.task, start=1):
            tasks.append(parse_task_arg(raw_t, i))
    else:
        # Smart default 3-way peer split if user only gave --objective
        tasks = [
            parse_task_arg(f"claude:Architecture, Backend & Core Logic|Design and implement core backend/logic for: {args.objective}|src/core, api/", 1),
            parse_task_arg(f"antigravity:UI, Preview & Verification|Build/verify UI, visual layout, or media outputs for: {args.objective}|ui/, reports/", 2),
            parse_task_arg(f"codex:Automated Tests & Edge Cases|Write and run unit/regression tests covering: {args.objective}|tests/", 3),
        ]

    run_id = datetime.now().strftime("RUN_%Y%m%d_%H%M%S")
    plan_obj = {
        "run_id": run_id,
        "created_at": datetime.now().isoformat(),
        "objective": args.objective,
        "task_count": len(tasks),
        "tasks": tasks,
    }

    if args.dry_run:
        print(json.dumps(plan_obj, indent=2, ensure_ascii=False))
        return

    out_dir = RUNS_DIR / run_id
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "RUN_PLAN.json").write_text(json.dumps(plan_obj, indent=2, ensure_ascii=False), encoding="utf-8")

    orca_lines = [
        f"# T HOME Multi-AI Orca Orchestration Script — {run_id}",
        f"# Objective: {args.objective}",
        '$ErrorActionPreference = "Stop"',
        f"orca orchestration run-create --objective {ps_quote(args.objective)}",
        "",
    ]

    for t in tasks:
        brief_name = f"{t['task_id']}_{t['agent']}_{slugify(t['title'])}.md"
        (out_dir / brief_name).write_text(build_brief_md(run_id, args.objective, t), encoding="utf-8")
        orca_agent = AGENT_PROFILES.get(t["agent"], {}).get("orca_agent")
        orca_lines.append(f"# --- {t['task_id']}: {t['title']} ({t['agent']}) ---")
        orca_lines.append(
            f"orca orchestration task-create --task-title {ps_quote(t['title'])} --spec {ps_quote(t['spec'])}"
        )
        if orca_agent:
            orca_lines.append(
                f"# Replace <TASK_ID_{t['task_id']}> with the ID returned above:"
            )
            orca_lines.append(
                f"orca orchestration worker-start --task <TASK_ID_{t['task_id']}> --worktree new-child --agent {orca_agent}"
            )
        else:
            orca_lines.append(f"# Manual/n8n dispatch required for agent '{t['agent']}' (see {brief_name})")
        orca_lines.append("")

    orca_ps1 = out_dir / "orca_commands.ps1"
    orca_ps1.write_text("\n".join(orca_lines), encoding="utf-8")

    print(f"=== T HOME DISPATCH CREATED: {run_id} ===")
    print(f"Folder: {out_dir}")
    for t in tasks:
        print(f"  [{t['task_id']}] {t['agent']:11s} -> {t['title']} (reviewer: {t['reviewer']})")
    print(f"Orca script: {orca_ps1}")

    if args.execute_orca:
        orca_bin = shutil.which("orca")
        if not orca_bin:
            print("[WARN] 'orca' CLI is not on PATH. Open Orca Desktop or add Orca CLI to PATH, then run orca_commands.ps1.")
            sys.exit(2)
        print("[INFO] Creating Orca orchestration run...")
        subprocess.run([orca_bin, "orchestration", "run-create", "--objective", args.objective], check=True)


if __name__ == "__main__":
    main()
