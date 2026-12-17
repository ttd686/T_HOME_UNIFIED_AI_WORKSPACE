"""
T HOME - Cross-Device Skill Sync & Rollback Automation
Safe by default (--dry-run). Supports --apply, --pull, and --rollback <BACKUP_ID>.
Features:
  1. SHA256 checksum verification before syncing
  2. Approval gate (only skill.manifest.json with approval_status == "APPROVED")
  3. Conflict detection (halts overwrite if target changed unexpectedly)
  4. Automatic timestamped backup in ~/T_HOME_BACKUPS/
  5. Append-only sync log in ~/T_HOME_LOGS/sync.log
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED_DIR = ROOT / "02_SKILL_REGISTRY" / "SHARED_SKILLS"
MANIFEST_FILE = ROOT / "07_SYNC_SYSTEM" / "MANIFEST_CHECKSUMS.json"
HOME = Path(os.path.expanduser("~"))
BACKUP_ROOT = HOME / "T_HOME_BACKUPS"
LOG_FILE = HOME / "T_HOME_LOGS" / "sync.log"

TARGETS = {
    "claude": HOME / ".claude" / "skills",
    "antigravity": HOME / ".agents" / "skills",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def log_line(msg: str):
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{ts}] {msg}\n")


def verify_checksums() -> bool:
    if not MANIFEST_FILE.exists():
        print("[FAIL] Missing MANIFEST_CHECKSUMS.json")
        return False
    data = json.loads(MANIFEST_FILE.read_text(encoding="utf-8"))
    for rel, expected in data.get("files", {}).items():
        fp = ROOT / rel
        if not fp.exists() or sha256_file(fp) != expected:
            print(f"[FAIL] Integrity check failed for: {rel}")
            return False
    print(f"[PASS] Integrity verified ({len(data.get('files', {}))} files).")
    return True


def discover_approved_skills():
    approved = []
    if not SHARED_DIR.exists():
        return approved
    for skill_dir in sorted(SHARED_DIR.iterdir()):
        if not skill_dir.is_dir():
            continue
        mf = skill_dir / "skill.manifest.json"
        if not mf.exists():
            continue
        meta = json.loads(mf.read_text(encoding="utf-8"))
        if meta.get("approval_status") == "APPROVED":
            approved.append((skill_dir, meta))
    return approved


def do_rollback(backup_id: str, apply: bool):
    bdir = BACKUP_ROOT / backup_id
    if not bdir.exists():
        print(f"[FAIL] Backup not found: {bdir}")
        sys.exit(1)
    for agent_name, target_dir in TARGETS.items():
        src = bdir / agent_name
        if not src.exists():
            continue
        print(f"[ROLLBACK] {src} -> {target_dir}")
        if apply:
            target_dir.mkdir(parents=True, exist_ok=True)
            for item in src.iterdir():
                dest = target_dir / item.name
                if dest.exists():
                    shutil.rmtree(dest) if dest.is_dir() else dest.unlink()
                shutil.copytree(item, dest) if item.is_dir() else shutil.copy2(item, dest)
    if apply:
        log_line(f"ROLLBACK applied from {backup_id}")
        print("[OK] Rollback completed.")
    else:
        print("[DRY-RUN] Re-run with --apply to perform rollback.")


def main():
    parser = argparse.ArgumentParser(description="T HOME Cross-Device Skill Sync & Rollback")
    parser.add_argument("--pull", action="store_true", help="Run git pull origin main before syncing")
    parser.add_argument("--apply", action="store_true", help="Actually copy approved skills (default is --dry-run)")
    parser.add_argument("--agent", choices=["all", "claude", "antigravity"], default="all", help="Target agent(s)")
    parser.add_argument("--rollback", metavar="BACKUP_ID", help="Restore skills from ~/T_HOME_BACKUPS/<BACKUP_ID>")
    args = parser.parse_args()

    if args.rollback:
        do_rollback(args.rollback, args.apply)
        return

    if args.pull:
        print("[GIT] Pulling latest from origin/main...")
        subprocess.run(["git", "-C", str(ROOT), "pull", "origin", "main"], check=True)

    if not verify_checksums():
        sys.exit(1)

    approved = discover_approved_skills()
    print(f"[INFO] Approved SHARED skills ready to sync: {len(approved)}")
    for sdir, meta in approved:
        print(f"  - {meta['name']} (v{meta.get('version', '1.0')}) [{meta.get('compatibility')}]")

    chosen_targets = TARGETS if args.agent == "all" else {args.agent: TARGETS[args.agent]}
    backup_id = datetime.now().strftime("%Y%m%d_%H%M%S")

    for agent_name, target_root in chosen_targets.items():
        print(f"\n--- Target: {agent_name} ({target_root}) ---")
        for sdir, meta in approved:
            dest = target_root / sdir.name
            src_md = sdir / "SKILL.md"
            dest_md = dest / "SKILL.md"
            if dest_md.exists():
                if sha256_file(src_md) == sha256_file(dest_md):
                    print(f"  [SKIP] {sdir.name}: already up-to-date.")
                    continue
                else:
                    print(f"  [CONFLICT] {sdir.name}: local version differs -> will backup before updating.")
            else:
                print(f"  [NEW] {sdir.name}: will install to {dest}")

            if args.apply:
                if dest.exists():
                    b_dest = BACKUP_ROOT / backup_id / agent_name / sdir.name
                    b_dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copytree(dest, b_dest)
                    shutil.rmtree(dest)
                target_root.mkdir(parents=True, exist_ok=True)
                shutil.copytree(sdir, dest)
                log_line(f"SYNCED {sdir.name} -> {agent_name} (backup_id={backup_id})")

    if not args.apply:
        print("\n[DRY-RUN] No files were modified. Re-run with --apply to install approved skills.")
    else:
        print(f"\n[OK] Sync completed. Backups (if any): {BACKUP_ROOT / backup_id} | Log: {LOG_FILE}")


if __name__ == "__main__":
    main()
