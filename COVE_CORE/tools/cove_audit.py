#!/usr/bin/env python3
"""
COVE Audit Agent
Scans the local filesystem for COVE directories and builds a structure map.
"""

import os, json, hashlib
from pathlib import Path
from datetime import datetime

ROOTS = [
    Path("/Users/am/COVE_CORE"),
    Path("/Users/am/Cove"),
    Path("/Users/am/CoveOS"),
    Path("/Volumes/COVE_CORE"),
]

REPORT = Path.home() / "COVE_CORE/logs/cove_audit.json"

def hash_path(p: Path) -> str:
    return hashlib.sha1(str(p).encode()).hexdigest()[:8]

def crawl(root: Path):
    results = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirpath = Path(dirpath)
        for name in filenames:
            f = dirpath / name
            try:
                size = f.stat().st_size
                results.append({
                    "path": str(f),
                    "size": size,
                    "hash": hash_path(f),
                    "modified": datetime.fromtimestamp(f.stat().st_mtime).isoformat(),
                })
            except Exception:
                pass
    return results

def main():
    report = {"scanned": datetime.now().isoformat(), "roots": []}
    for root in ROOTS:
        if root.exists():
            print(f"Scanning {root} ...")
            report["roots"].append({
                "root": str(root),
                "files": crawl(root)
            })
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    with open(REPORT, "w") as f:
        json.dump(report, f, indent=2)
    print(f"\n✅  Audit complete → {REPORT}")

if __name__ == "__main__":
    main()

