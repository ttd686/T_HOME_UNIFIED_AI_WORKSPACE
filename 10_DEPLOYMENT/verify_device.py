import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "07_SYNC_SYSTEM" / "MANIFEST_CHECKSUMS.json"
REQUIRED_CLIS = ["git", "python", "node", "npx", "claude", "gh", "ffmpeg"]

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    print("=== T HOME - UNIFIED AI WORKSPACE | DEVICE VERIFICATION ===")
    print(f"Workspace Root: {ROOT}")

    # 1. Verify Checksums
    ok_hash = True
    if not MANIFEST.exists():
        print("[WARN] MANIFEST_CHECKSUMS.json not found.")
        ok_hash = False
    else:
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
        files = data.get("files", {})
        checked = 0
        mismatches = []
        for rel, expected in files.items():
            fp = ROOT / rel
            if not fp.exists():
                mismatches.append((rel, "MISSING"))
            else:
                actual = sha256_file(fp)
                if actual != expected:
                    mismatches.append((rel, "HASH_MISMATCH"))
            checked += 1
        if mismatches:
            ok_hash = False
            print(f"[FAIL] Checksum verification failed ({len(mismatches)}/{checked}):")
            for rel, reason in mismatches[:20]:
                print(f"  - {rel}: {reason}")
        else:
            print(f"[PASS] Checksums verified: {checked}/{checked} files intact.")

    # 2. Check CLIs
    print("\n--- CLI Availability ---")
    for cli in REQUIRED_CLIS:
        p = shutil.which(cli)
        status = f"OK ({p})" if p else "MISSING"
        print(f"  {cli:10s}: {status}")

    # 3. Check Local Agent Directories
    home = Path(os.path.expanduser("~"))
    print("\n--- Local Agent Skill Folders ---")
    for p in [home / ".claude" / "skills", home / ".agents" / "skills", home / ".gemini" / "config" / "plugins"]:
        print(f"  {str(p):48s}: {'EXISTS' if p.exists() else 'NOT_FOUND'}")

    print("\nResult:", "READY" if ok_hash else "NEEDS_ATTENTION")
    sys.exit(0 if ok_hash else 1)

if __name__ == "__main__":
    main()
