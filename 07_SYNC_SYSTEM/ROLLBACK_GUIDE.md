# ROLLBACK GUIDE — T HOME UNIFIED AI WORKSPACE

- **Project:** T HOME – UNIFIED AI WORKSPACE
- **Last Updated:** 2026-12-17

---

## 1. Golden Rule
Never delete original skill directories or active agent configurations (`~/.claude/settings.json`, `~/.gemini/antigravity/mcp_config.json`) without first capturing a timestamped backup in `~/T_HOME_BACKUPS/`.

---

## 2. Scenario A — Roll Back the T HOME Hub Repository (Git)

```powershell
cd <path-to>\T_HOME_UNIFIED_AI_WORKSPACE
git log --oneline -n 10
# Inspect previous good commit or tag, e.g. v1.0.0-phase1
git checkout v1.0.0-phase1 -- 02_SKILL_REGISTRY/
```

To revert a bad commit cleanly on `main` without rewriting history:
```powershell
git revert <bad-commit-hash>
git push origin main
```

---

## 3. Scenario B — Restore Local Agent Skills After a Failed Sync

1. Locate the latest pre-sync backup folder:
   ```powershell
   Get-ChildItem "$env:USERPROFILE\T_HOME_BACKUPS" | Sort-Object Name -Descending | Select-Object -First 5
   ```
2. Restore the affected skill directory (example for `~/.agents/skills`):
   ```powershell
   Copy-Item -Recurse -Force "$env:USERPROFILE\T_HOME_BACKUPS\<TIMESTAMP>\agents_skills\*" "$env:USERPROFILE\.agents\skills\"
   ```
3. Verify `claude --version` and restart Antigravity / Claude Code to confirm clean loading.

---

## 4. Scenario C — Resolve a Sync Conflict

When `t-home-sync` detects both local and remote changes to the same skill:
1. Sync automatically halts for that skill and preserves both files (`SKILL.md.local` and `SKILL.md.incoming`).
2. Compare using `git diff --no-index SKILL.md.local SKILL.md.incoming`.
3. Choose the canonical version, update its SHA256 in `07_SYNC_SYSTEM/MANIFEST_CHECKSUMS.json`, commit with a note, and archive the superseded copy under `12_ARCHIVE/PREVIOUS_VERSIONS/`.
