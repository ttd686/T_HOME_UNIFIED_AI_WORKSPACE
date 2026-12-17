# CROSS-DEVICE SYNC DESIGN — T HOME UNIFIED AI WORKSPACE

- **Project:** T HOME – UNIFIED AI WORKSPACE
- **Phase:** Phase 1E – Synchronization & Device Registration Design
- **Scope:** **ONLY `T_HOME_UNIFIED_AI_WORKSPACE`** (other company/personal projects are intentionally excluded).
- **Target Devices:** ThinkPad L570 (Master), Dell Company (Worker), PC at Home (Standby / Workstation).

---

## 1. Core Security & Isolation Principles

1. **Per-Machine Authentication Only:** Claude Code, Antigravity, GitHub, and Google accounts are signed in **separately** on each machine.
2. **Zero Credential Sync:** Never copy cookies, browser profiles, `.credentials.json`, `.claude.json`, OAuth tokens, API keys, or private keys across devices.
3. **Approval Gate:** Only skills explicitly marked `APPROVED` in `02_SKILL_REGISTRY/MASTER_SKILL_INVENTORY.json` are synced to target devices. `NEEDS_REVIEW`, `BROKEN`, and `UNSAFE` items are never auto-activated.
4. **Non-Destructive Sync:** Before applying any update on a machine, an automatic timestamped backup of local skill/config folders is created.

---

## 2. Distribution Channels (Dual-Ready)

- **Primary (Developer / Instant Anywhere): Private GitHub Repository (`T_HOME_UNIFIED_AI_WORKSPACE`)**
  - Built-in Git version control, commit history, branch protection, diff review, and instant `git pull` / `git checkout <tag>` rollback from any Windows/Linux/macOS device.
- **Secondary (Mirror / Non-Git Hub): Google Drive (`T_HOME_UNIFIED_AI_WORKSPACE/`)**
  - Mirrors approved documentation, Excel catalogs, and release zip bundles once Google Drive Desktop or `rclone` / `gdrive` plugin is connected.

---

## 3. Seven Mandatory Sync Controls

| Control | Implementation |
|---|---|
| **1. Version Control** | Git semantic tags (`v1.0.0-phase1`, `v1.1.0`, ...) + `version` field in `MANIFEST_CHECKSUMS.json`. |
| **2. Checksum Verification** | SHA256 manifest (`07_SYNC_SYSTEM/MANIFEST_CHECKSUMS.json`) verified before activating any skill on a target machine. |
| **3. Conflict Detection** | Compare local file SHA256 against last-synced baseline and incoming hub SHA256. If both changed -> **halt overwrite**, save both copies (`*.local` and `*.incoming`), and require user approval. |
| **4. Backup Before Sync** | Every sync run snapshots affected local skill directories to `~/T_HOME_BACKUPS/<YYYYMMDD_HHMMSS>/` before touching files. |
| **5. Rollback** | One-command restore from timestamped backup or `git checkout <previous-tag>` (see [ROLLBACK_GUIDE.md](ROLLBACK_GUIDE.md)). |
| **6. Sync Log** | Append-only local log (`~/T_HOME_LOGS/sync.log`) recording timestamp, device ID, git commit/tag, files added/updated, conflicts, and exit status. |
| **7. Approval Gate** | Skills must have `approval_status: "APPROVED"` in the registry before `t-home-sync` links/copies them into `~/.claude/skills/` or `~/.agents/skills/`. |

---

## 4. Device Registration Schema (`07_SYNC_SYSTEM/DEVICE_REGISTRY_TEMPLATE.json`)

Each machine registers locally (never storing secrets):
- `device_id` (e.g., `L570-MASTER`, `DELL-WORKER`, `HOME-PC-STANDBY`)
- `role` (`MASTER` | `WORKER` | `STANDBY_WORKSTATION`)
- `os` (`Windows 11` | `Ubuntu`)
- `agents_installed` (`["claude-code", "antigravity", "orca"]`)
- `last_sync_commit` & `last_sync_utc`
- `approved_skill_sets` (`["SHARED", "CLAUDE_ONLY", "ANTIGRAVITY_ONLY"]`)

---

## 5. Switching Workflow (Dell <-> PC at Home)

1. **Before leaving Device A:** Commit & push approved T HOME docs/skills/checkpoints (`git status` -> verify zero secrets -> `git push`).
2. **On Device B (e.g., PC at Home):**
   - Sign in independently to Claude Code and Antigravity.
   - Run `git pull origin main` in `T_HOME_UNIFIED_AI_WORKSPACE`.
   - Run checksum & CLI compatibility check (`10_DEPLOYMENT/verify_device.py`).
   - Resume from the latest checkpoint in `06_SHARED_KNOWLEDGE/` or project handover doc.
