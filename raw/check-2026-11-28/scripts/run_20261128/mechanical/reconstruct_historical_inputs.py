"""Verify or reconstruct omitted exact historical copies of supplied inputs.

Default operation is read-only. --apply restores only missing targets after
complete preflight; differing existing files stop the operation. No file is
removed, overwritten, renamed, or interpreted by this helper.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path, PurePosixPath


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def safe_child(root, relative):
    rel = PurePosixPath(relative)
    if rel.is_absolute() or ".." in rel.parts or "\\" in relative:
        raise ValueError("unsafe relative manifest path")
    target = root.joinpath(*rel.parts)
    if not target.resolve().is_relative_to(root.resolve()):
        raise ValueError("manifest path escapes its selected root")
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_root = Path(__file__).resolve().parents[3]
    parser.add_argument("--package-root", type=Path, default=default_root)
    parser.add_argument("--supplied-source-root", type=Path, default=default_root.parent / "input/FAC_sources")
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    manifest = args.manifest or args.package_root / "run_20261128/mechanical/DUPLICATE_SOURCE_REFERENCES.tsv"
    rows = list(csv.DictReader(manifest.open(), delimiter="\t"))
    required = {"target_path", "supplied_source_path", "bytes", "sha256"}
    if not rows or set(rows[0]) != required:
        raise ValueError("unexpected or empty reconstruction manifest")
    if len({row["target_path"] for row in rows}) != len(rows):
        raise ValueError("duplicate reconstruction target")
    pending, statuses, problems = [], [], []
    for row in rows:
        target_name = row["target_path"]
        # The current complete source tree is never a reconstruction target.
        if not target_name.startswith("recovery/working_files/mechanical/"):
            raise ValueError("target is outside the historical mechanical snapshots")
        target = safe_child(args.package_root, target_name)
        source = safe_child(args.supplied_source_root, row["supplied_source_path"])
        if not source.is_file():
            problems.append({"target": target_name, "problem": "supplied source is missing"})
            continue
        raw = source.read_bytes()
        expected_size = int(row["bytes"])
        expected_hash = row["sha256"]
        if len(raw) != expected_size or sha256(raw) != expected_hash:
            problems.append({"target": target_name, "problem": "supplied source fails byte/hash check"})
            continue
        if target.exists():
            if not target.is_file() or target.is_symlink() or target.read_bytes() != raw:
                problems.append({"target": target_name, "problem": "existing target differs or is a symlink"})
                continue
            statuses.append({"target": target_name, "status": "already exact"})
        else:
            pending.append((target, raw, row))
            statuses.append({"target": target_name, "status": "missing; exact supplied bytes available"})
    result = {"mode": "apply" if args.apply else "read-only plan", "manifest_rows": len(rows),
              "already_exact": sum(row["status"] == "already exact" for row in statuses),
              "restorable_missing": len(pending), "restored": 0,
              "problems": problems, "targets": statuses}
    if args.apply and not problems:
        for target, raw, row in pending:
            target.parent.mkdir(parents=True, exist_ok=True)
            # Exclusive creation preserves an independently appearing target.
            with target.open("xb") as stream:
                stream.write(raw)
                stream.flush()
                os.fsync(stream.fileno())
            if target.stat().st_size != int(row["bytes"]) or sha256(target.read_bytes()) != row["sha256"]:
                raise ValueError("restored target failed verification")
            result["restored"] += 1
    print(json.dumps(result, indent=2))
    return int(bool(problems))


if __name__ == "__main__":
    raise SystemExit(main())
