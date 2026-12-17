# SKILL SECURITY & LICENSE AUDIT — T HOME UNIFIED AI WORKSPACE

- **Project:** T HOME – UNIFIED AI WORKSPACE
- **Phase:** Phase 1B – Security, License & Risk Audit
- **Audit Date:** 2026-12-17
- **Policy:** Zero auto-installation of unverified skills; zero secret upload; preserve all originals.

---

## 1. Security Posture Summary

| Risk Tier | Count | Items | Action |
|---|---:|---|---|
| **LOW (Verified Local / Official)** | 150 | Antigravity built-ins, installed plugins (`claude-mem`, `notion`, `vg-noc-studio`), Claude account-synced skills, official MCPs (`context7`, `chrome-devtools`, `supabase`, `vercel`), verified OSS (`CLI-Anything`, `Trivy`, `ComfyUI`, `RAGFlow`, `Firecrawl`, `Huly`), Google Labs tools | Eligible for approval & standardization |
| **MEDIUM (External Open Source — Review Before Install)** | 21 | `replica-skill` (11 skills, MIT, `github.com/Jakeschincariol/replica-skill`), `MXterm`, `Skill Capture (NVIDIA)`, `Orca` orchestration commands, `Claude Artifacts Install as App` (note: Full Access permission grants local file/process execution) | Require code/repo inspection before enabling on work machines; never grant Full Access to unreviewed artifacts |
| **HIGH / QUARANTINED (`NEEDS_REVIEW`)** | 5 | `plugin-free-llm-api`, `plugin-ponytail-code`, `plugin-lemo-opuska`, `plugin-agent-reach` (from TikTok video `5.mp4` without verified GitHub URLs), and `oss-openclaw` | **BLOCKED from auto-install.** Must verify official repository, inspect source for data exfiltration / prompt injection, and scan with Trivy/NVIDIA scanner before any use |

---

## 2. Critical Security Findings & Controls

1. **Unverified TikTok Plugins (Video `5.mp4`):**
   - `Free LLM API`, `Ponytail Code`, `Lemo Opuska`, `Agent Reach` were presented without official repository links or license files.
   - **Risk:** Third-party LLM proxy plugins ("free LLM API") can log prompts, source code, or API keys; social scrapers (`Agent Reach`) may violate platform ToS or require session cookies.
   - **Control:** Kept strictly in `NEEDS_REVIEW` — not installed and not promoted to `SHARED_SKILLS`.
2. **Claude Desktop "Install as App" (`Full access to this computer`):**
   - **Risk:** Installed artifacts with `Full access` can execute commands and modify local files without per-action prompts.
   - **Control:** Only grant `Full access` to self-authored artifacts reviewed locally; deny by default for shared/external artifacts.
3. **`replica-skill` (MIT) Legal & IP Guardrail:**
   - The repo explicitly states clean-room feature/flow recreation, not copying proprietary code or brand assets.
   - **Control:** Allowed only for internal prototyping and original product development; never clone copyrighted assets or internal company proprietary software.
4. **Secret & Credential Hygiene (Verified for T HOME Repo):**
   - Never copy or commit `.credentials.json`, `.claude.json`, `.env`, API keys, OAuth tokens, cookies, SSH private keys, or company password vaults.
   - `.gitignore` in `T_HOME_UNIFIED_AI_WORKSPACE` explicitly blocks `.env*`, `*secret*`, `*credential*`, `*token*`, `*.key`, `*.pem`, `*.sqlite`, and `*.db`.

---

## 3. License Summary

| License Category | Representative Items | Distribution Rule |
|---|---|---|
| **MIT / Apache 2.0** | `replica-skill`, `CLI-Anything`, `Trivy`, `RAGFlow`, `ui-ux-pro-max`, `web-accessibility`, `web-design-reviewer`, `chrome-devtools-mcp` | Safe for private/internal T HOME repo; retain upstream `LICENSE` file in `02_SKILL_REGISTRY/LICENSE_RECORDS/`. |
| **AGPL-3.0 / GPL-3.0 / EPL-2.0** | `claude-mem`, `Firecrawl`, `ComfyUI`, `Huly` | Safe for internal tool usage; do not redistribute modified binaries externally without complying with copyleft terms. |
| **Proprietary / Platform Built-in** | Antigravity built-ins, Claude synced skills, Google Labs tools, Orca, MXterm | Do **not** mirror proprietary binaries in GitHub/Drive; store only install instructions and manifest pointers. |
| **Unknown / Unverified** | 4 plugins from `5.mp4` | Quarantined until license and source are verified. |
