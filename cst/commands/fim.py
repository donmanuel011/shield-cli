import json
import os
import time
import hashlib

BASELINE_FILE = ".cst_fim_baseline.json"

def _sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def _iter_files(folder: str):
    for root, _, files in os.walk(folder):
        for name in files:
            if name == BASELINE_FILE:
                continue
            yield os.path.join(root, name)

def fim_init(args):
    folder = os.path.abspath(args.path)
    if not os.path.isdir(folder):
        print("Invalid folder path.")
        return

    print(f"\nFIM Init: {folder}\n")

    baseline = {"created_at": int(time.time()), "files": {}}

    for fpath in _iter_files(folder):
        rel = os.path.relpath(fpath, folder)
        try:
            baseline["files"][rel] = _sha256_file(fpath)
        except Exception:
            baseline["files"][rel] = None

    out_path = os.path.join(folder, BASELINE_FILE)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(baseline, f, indent=2)

    print(f"Baseline saved: {out_path}")
    print(f"Files tracked: {len(baseline['files'])}\n")

def fim_check(args):
    folder = os.path.abspath(args.path)
    bpath = os.path.join(folder, BASELINE_FILE)

    if not os.path.exists(bpath):
        print("No baseline found. Run: python -m cst fim init --path <folder>")
        return

    print(f"\nFIM Check: {folder}\n")

    with open(bpath, "r", encoding="utf-8") as f:
        baseline = json.load(f)

    old = baseline.get("files", {})
    current = {}

    for fpath in _iter_files(folder):
        rel = os.path.relpath(fpath, folder)
        try:
            current[rel] = _sha256_file(fpath)
        except Exception:
            current[rel] = None

    old_set = set(old.keys())
    cur_set = set(current.keys())

    added = sorted(cur_set - old_set)
    deleted = sorted(old_set - cur_set)
    modified = sorted([k for k in (cur_set & old_set) if old.get(k) != current.get(k)])

    if not added and not deleted and not modified:
        print("✅ No changes detected (matches baseline).\n")
        return

    if added:
        print("Added files:")
        for x in added:
            print("  +", x)
        print()

    if deleted:
        print("Deleted files:")
        for x in deleted:
            print("  -", x)
        print()

    if modified:
        print("Modified files:")
        for x in modified:
            print("  *", x)
        print()

    print("Done.\n")
