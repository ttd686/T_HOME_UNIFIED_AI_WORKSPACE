# T HOME – UNIFIED AI WORKSPACE ARCHITECTURE

- **Official Project Name:** T HOME – UNIFIED AI WORKSPACE
- **Naming Policy:** No `VG` prefix in any new folder, file, package, module, sync component, or document. Existing legacy tools keep their original names untouched.
- **Version:** 1.0 (Phase 1 Baseline — 2026-12-17)

---

## 1. Multi-Device Control Plane & Topology

| Node | Role | Primary Responsibilities |
|---|---|---|
| **ThinkPad L570** | **MASTER / CENTRAL AI CONTROL PLANE** | Orchestration hub (n8n / job routing / state tracking), central dispatch, checkpoint coordination. **L570 is the orchestrator — not Claude or Antigravity.** |
| **Dell (Company)** | **WORKER** | 24/7 execution & render worker, batch processing, heavy local compute & scheduled tasks. |
| **PC at Home** | **BACKUP / STANDBY / AI WORKSTATION** | Personal AI workstation, failover standby, skill review/testing, interactive creative & coding work. |
| **Synology NAS** | **COMPANY STORAGE** | Internal company data, licensed video archives, SHA256-verified media staging. Never auto-synced to public/personal cloud. |
| **GitHub (Private) / Google Drive** | **DOCUMENTATION & APPROVED SKILL DISTRIBUTION HUB** | Hosts `T_HOME_UNIFIED_AI_WORKSPACE/` (approved skills, manifests, architecture docs, setup scripts, checksums). **Zero secrets, tokens, cookies, or company data.** |

---

## 2. Peer AI Agent Model

- **Claude AI / Claude Code** and **Google Antigravity** operate as **peer specialist agents** (equal rank).
- Both can perform research, coding, analysis, creative design, video pipeline scripting, and cross-verification depending on task strengths and quota.
- **Orca** provides multi-agent worktree isolation (`run-create -> task-create -> worker-start --worktree new-child`) so parallel agents never overwrite each other's code.
- **Shared Compatibility Layer:**
  - Skills are cataloged in `02_SKILL_REGISTRY/MASTER_SKILL_INVENTORY.json` and `MASTER_SKILL_CATALOG.xlsx`.
  - Each skill keeps its native format (`SKILL.md`, scripts, `plugin.json`) while adding a standard `skill.manifest.json` sidecar so both agents know compatibility, CLI/MCP prerequisites, and checksums.

---

## 3. Repository & Distribution Structure (`T_HOME_UNIFIED_AI_WORKSPACE/`)

```text
T_HOME_UNIFIED_AI_WORKSPACE/
├── 00_PROJECT_OVERVIEW/      # Architecture, roadmap, naming rules
├── 01_AI_AGENTS/             # Peer agent profiles & orchestration guides
├── 02_SKILL_REGISTRY/        # Master catalog (JSON/XLSX), SHARED/CLAUDE_ONLY/ANTIGRAVITY_ONLY/ADAPTABLE/NEEDS_REVIEW/DUPLICATES/LICENSE_RECORDS
├── 03_CLAUDE_CODE/           # Claude original inventory, skills, hooks, MCP, config backup templates
├── 04_ANTIGRAVITY/           # Antigravity original inventory, skills, rules, MCP, config backup templates
├── 05_CLI_MCP_TOOLS/         # CLI_INVENTORY.xlsx, MCP_INVENTORY.json, TOOL_COMPATIBILITY.xlsx
├── 06_SHARED_KNOWLEDGE/      # Reusable SOPs, prompts, checklists
├── 07_SYNC_SYSTEM/           # Cross-device sync design, rollback guide, checksums, sync scripts
├── 08_AI_VIDEO_STUDIO/       # Video Studio blueprint, presets, voice profile, QA gates
├── 09_SECURITY_BACKUP/       # Secret hygiene policy, .gitignore rules, backup policy
├── 10_DEPLOYMENT/            # New-device bootstrap & verification scripts
├── 11_AUDIT_REPORTS/         # Phase 1A-1E audit & acceptance reports
└── 12_ARCHIVE/               # Original snapshots & previous versions (read-only)
```

---

## 4. AI Video Studio Integration Summary

Full details live in [AI_VIDEO_STUDIO_BLUEPRINT.md](../08_AI_VIDEO_STUDIO/AI_VIDEO_STUDIO_BLUEPRINT.md), incorporating all 19 agreed capabilities (licensed source library, video analysis, storytelling, storyboard, timeline/editing, dubbing, TTS, subtitle/SRT, translation, audio processing, batch processing, video preview, presets, pre-export quality gate, AI cross-checking, skill management, token/quota guard, checkpoint/handover, backup/recovery), referencing **DG Dubbing Studio v2.1.8** for functional scope and layout inspiration (not UI cloning), and standardizing the preferred voice style: **mature male, warm & deep, resonant, powerful, clear articulation, and inspiring delivery**.
