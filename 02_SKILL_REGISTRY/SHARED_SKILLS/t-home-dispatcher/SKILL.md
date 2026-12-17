---
name: t-home-dispatcher
description: >-
  Split any complex user request into isolated, non-overlapping subtasks and dispatch them across
  peer AI agents (Claude Code, Google Antigravity, Codex, or custom workers) with clear ownership,
  Git worktree isolation (via Orca CLI when available), and mandatory cross-AI verification. Use
  whenever the user asks to divide work among multiple AIs, run parallel agents, or coordinate a
  multi-agent build.
version: "1.0.0"
license: MIT
---

# T HOME Multi-AI Task Dispatcher (`t-home-dispatcher`)

## 1. Peer Agent Routing Matrix

Claude AI/Code and Antigravity are **equal-rank peer specialists**. Route subtasks by strength, not hierarchy:

| Agent | Best Suited Subtasks |
|---|---|
| **`claude`** (Claude Code) | Deep codebase audit, backend/API refactoring, CLI & system scripts, SQL/schema logic, strict code review, long-context architecture |
| **`antigravity`** (Google Antigravity) | UI/frontend design & live browser verification, multimodal video/image/audio analysis, parallel workflow orchestration, Excel/report generation |
| **`codex`** (OpenAI Codex) | Fast isolated feature implementation, unit/regression test generation, boilerplate & targeted bug fixes |
| **`l570-n8n`** (ThinkPad L570) | Scheduled recurring pipelines, webhook orchestration, cross-machine job routing |

## 2. Mandatory Task-Splitting Rules
1. **Disjoint File Ownership:** Never assign two parallel workers to edit the same file. Declare explicit `owned_paths` per task.
2. **Isolated Worktrees:** When running locally with Orca, always spawn each coding worker in its own child worktree (`--worktree new-child`).
3. **Clear Definition of Done:** Every subtask MUST include exact acceptance criteria and verification commands.
4. **Cross-AI Verification Gate:** Every non-trivial build task should be paired with a peer review/QA pass by a *different* AI agent.
5. **Zero Secret Leakage:** Never embed API keys, tokens, cookies, or passwords inside task briefs.

## 3. Execution Procedure

1. Read the user's objective and decompose it into 2–6 independent subtasks (`task_id`, `title`, `agent`, `owned_paths`, `spec`, `verify_cmd`, `reviewer_agent`).
2. Save a JSON spec or invoke `01_AI_AGENTS/t_home_dispatch.py`:
   ```powershell
   python 01_AI_AGENTS/t_home_dispatch.py --objective "<GOAL>" --plan "<plan.json>"
   ```
   Or generate a quick starter split directly from CLI:
   ```powershell
   python 01_AI_AGENTS/t_home_dispatch.py --objective "<GOAL>" --task "claude:Backend & API audit" --task "antigravity:UI & multimodal verification" --task "codex:Unit & regression tests"
   ```
3. The script creates `01_AI_AGENTS/dispatch_runs/<RUN_ID>/` containing:
   - `RUN_PLAN.json` (machine-readable manifest)
   - `01_<agent>_<slug>.md` (ready-to-paste or agent-readable task briefs)
   - `orca_commands.ps1` (ready-to-run `orca orchestration run-create -> task-create -> worker-start` script)
4. Present the split table to the user for quick approval, then either run `orca_commands.ps1` (or `--execute-orca`) or hand off each brief to the assigned AI.
