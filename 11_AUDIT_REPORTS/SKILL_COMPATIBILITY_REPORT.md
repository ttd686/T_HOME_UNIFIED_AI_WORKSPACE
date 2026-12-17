# SKILL COMPATIBILITY REPORT — T HOME UNIFIED AI WORKSPACE

- **Project:** T HOME – UNIFIED AI WORKSPACE
- **Phase:** Phase 1B – Compatibility Audit
- **Audit Date:** 2026-12-17
- **Scope:** 176 inventory records across 4 sources (`USER_PROVIDED`, `ANTIGRAVITY`, `CLAUDE_CODE`, `OTHER`) -> 123 unique skill names.

---

## 1. Compatibility Distribution Summary

| Compatibility Class | Records | Strategy in T HOME |
|---|---:|---|
| `SHARED` | 45 | Store one canonical copy in `02_SKILL_REGISTRY/SHARED_SKILLS/` and expose to both Claude Code and Antigravity via thin adapters. |
| `ADAPTABLE` | 98 | Keep original format intact; wrap with thin adapter metadata in `02_SKILL_REGISTRY/ADAPTABLE/` without stripping native features. |
| `ANTIGRAVITY_ONLY` | 20 | Keep native under `04_ANTIGRAVITY/` and `02_SKILL_REGISTRY/ANTIGRAVITY_ONLY/` (e.g., built-in swarm, `agy-customizations`, `generative_ui`, `run-workflow`). |
| `CLAUDE_ONLY` | 6 | Keep native under `03_CLAUDE_CODE/` and `02_SKILL_REGISTRY/CLAUDE_ONLY/` (`claude-artifacts-app`, `android-widget-builder`, `iphone-widget-builder`, `built-in-browser`, `computer-use`, `import-memory`). |
| `PROJECT_SPECIFIC` | 2 | Keep bound to its repository only (`vg-noc-data-viz`); do not promote to global shared registry. |
| `NEEDS_REVIEW` | 5 | Quarantine in `02_SKILL_REGISTRY/NEEDS_REVIEW/` until official repository URL, license, and code review are completed. |
| `BROKEN` / `UNSAFE` | 0 / 0 | None confirmed broken/unsafe locally; 5 unverified external items remain quarantined under `NEEDS_REVIEW`. |

---

## 2. Duplicate Comparison & Canonical Selection (No Originals Deleted)

A total of **51 duplicate groups (104 records)** were detected across sources. Same name is **never** assumed to mean identical content:

1. **`xlsx` (3 copies — DIFFERENT VERSIONS):**
   - `CLAUDE_CODE`: `~/.claude/skills/synced/.../xlsx/SKILL.md` (**106 lines**, includes full `scripts/office/validators/*`).
   - `ANTIGRAVITY` (plugin) & `ANTIGRAVITY` (scratch): **104 lines** (`sha256: f32b1c2b5d5d31e0`).
   - **Recommendation:** Adopt the **106-line Claude synced copy** as canonical in `SHARED_SKILLS/xlsx/` after review; preserve existing copies untouched.
2. **`orca-cli` (2 copies — IDENTICAL CONTENT, 64 lines):**
   - `~/.agents/skills/orca-cli/SKILL.md` and `~/.claude/skills/orca-cli/SKILL.md`.
   - **Recommendation:** Manage as a single canonical `SHARED` skill in `02_SKILL_REGISTRY/SHARED_SKILLS/orca-cli/`. Also overlaps semantically with `orca-orchestration` from User Media — extend usage notes with `run-create / task-create / worker-start` commands without altering the original file.
3. **`mem-search` & `claude-mem` v17.11.0 skills (34 plugin skills + TLAB-PORTABLE mirrors):**
   - Active in both Antigravity (`~/.gemini/config/plugins/claude-mem`) and Claude Code (`~/.claude/plugins/cache/thedotmack/claude-mem/17.11.0`).
   - **Recommendation:** Keep managed by each platform's native plugin manager at pinned version `17.11.0`; archive `TLAB-PORTABLE` mirror in `12_ARCHIVE/` (read-only reference).
4. **7 UI/Web skills (`frontend-design`, `ui-ux-pro-max`, `vg-noc-data-viz`, `web-accessibility`, `web-design-reviewer`, `webapp-testing`, `xlsx`):**
   - Identical SHA256 between `~/.gemini/config/plugins/vg-noc-studio/skills/` and `~/.gemini/antigravity/scratch/vg-noc-dashboard/.agents/skills/`.
   - **Recommendation:** Treat the 6 general-purpose skills as `SHARED` candidates in T HOME; keep `vg-noc-data-viz` as `PROJECT_SPECIFIC`.
5. **`document_deliverables` (2 copies — IDENTICAL SHA256 `60b64caf64cb6541`):**
   - Built-in Antigravity duplicate between `builtin/skills/` and `builtin/contrib/skills/`. Managed by Antigravity updates; do not edit.

---

## 3. Cross-Agent Compatibility Layer Design

To avoid losing native capabilities while sharing skills cleanly between **Claude Code** and **Antigravity**:

- **Canonical Manifest (`skill.manifest.json`):** Each approved skill gets a lightweight sidecar manifest declaring `skill_id`, `name`, `version`, `sha256`, `compatibility`, `entrypoint` (`SKILL.md`), `required_cli`, `required_mcp`, and `license`.
- **Native Format Preservation:** Original `SKILL.md`, helper scripts, and `plugin.json` stay untouched in their native directory structure.
- **Per-Agent Installers:**
  - **Claude Code:** Copies or links approved `SHARED` + `CLAUDE_ONLY` skills into `~/.claude/skills/` and registers approved MCPs in Claude config.
  - **Antigravity:** Copies or links approved `SHARED` + `ANTIGRAVITY_ONLY` skills into `~/.agents/skills/` (or a dedicated `t-home-workspace` plugin) without touching existing active plugins.
- **Capability Guard:** Before activating a skill on any machine, the sync script checks `required_cli`, `required_mcp`, OS compatibility, and checksum integrity.
