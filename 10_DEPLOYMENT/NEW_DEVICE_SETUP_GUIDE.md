# NEW DEVICE SETUP GUIDE — T HOME UNIFIED AI WORKSPACE

Use this guide to deploy **T HOME – UNIFIED AI WORKSPACE** on any new machine (PC at Home, Dell Worker, or ThinkPad L570) in under 10 minutes.

---

## Step 1 — Prerequisites (Install Separately on Each Machine)
- **Git** (`git --version`)
- **Python 3.11+** (`python --version`)
- **Node.js 20+** (`node -v`, `npx -v`)
- **AI Agents (sign in independently — never copy cookies/credentials):**
  - **Claude Code:** `winget install Anthropic.ClaudeCode` -> run `claude` and complete `/login`
  - **Google Antigravity:** Install from `antigravity.google` -> sign in with Google account
  - **Orca (optional multi-agent worktree UI):** Install Orca Desktop if running parallel worktrees

---

## Step 2 — Pull `T_HOME_UNIFIED_AI_WORKSPACE`
- **From GitHub (Recommended):**
  ```powershell
  git clone <YOUR_PRIVATE_GITHUB_REPO_URL> T_HOME_UNIFIED_AI_WORKSPACE
  cd T_HOME_UNIFIED_AI_WORKSPACE
  ```
- **Or from Google Drive:** Download/sync the `T_HOME_UNIFIED_AI_WORKSPACE/` folder locally.

---

## Step 3 — Verify Integrity & Local Compatibility (Read-Only)
Run the bundled verification script before activating any skill:
```powershell
python 10_DEPLOYMENT/verify_device.py
```
This checks:
1. SHA256 checksums of all files in `07_SYNC_SYSTEM/MANIFEST_CHECKSUMS.json`.
2. Required CLIs (`git`, `python`, `node`, `npx`, `claude`, `ffmpeg`, `gh`).
3. Whether local `~/.claude/skills` and `~/.agents/skills` exist.

---

## Step 4 — Activate Approved Skills & MCPs (Opt-In)
1. Review `02_SKILL_REGISTRY/MASTER_SKILL_CATALOG.xlsx` and install only `APPROVED` items.
2. **Recommended MCPs (cross-agent):**
   - `claude-mem` (persistent cross-session memory)
   - `context7` (up-to-date library docs)
   - `chrome-devtools-mcp` (`npx -y chrome-devtools-mcp@latest`)
   - `supabase` / `vercel` (only on machines working with those stacks)
3. **Never auto-install items in `02_SKILL_REGISTRY/NEEDS_REVIEW/`.**
