"""Retain continuation page-review programs as exact byte copies.

Programs are copied without execution. Paths beneath work retain their
relative layout beneath scripts/run_20261128/page_reviews. Earlier differing
retained bytes are preserved in a hash-named version directory before the
current copy is updated. No source edition or correction ledger is changed.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_root = Path(__file__).resolve().parents[3]
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--work", type=Path, default=default_root.parent / "work")
    parser.add_argument("--completed-only", action="store_true", help="retain named page programs only after their explicit PAGE_REVIEW completion account exists")
    parser.add_argument("--through", type=int, help="retain named page programs only through this printed page")
    args = parser.parse_args()
    destination_root = args.root / "scripts/run_20261128/page_reviews"
    report_root = args.root / "run_20261128/mechanical"
    completed = set()
    if args.completed_only:
        page_records = (args.root / "run_20261128/PAGE_REVIEW.jsonl").read_bytes()
        complete_lines = page_records.splitlines()
        if page_records and not page_records.endswith(b"\n"):
            complete_lines = complete_lines[:-1]
        completed = {json.loads(line)["page"] for line in complete_lines if line.strip()}
    candidates, scanned, deferred = [], [], []
    for path in sorted(args.work.rglob("*.py")):
        relative = path.relative_to(args.work)
        if relative.parts[0] == "mechanical":
            continue
        named = re.fullmatch(r"p(\d+)_review\.py", path.name)
        if named and args.through is not None and int(named[1]) > args.through:
            deferred.append("work/" + relative.as_posix())
            continue
        raw = path.read_bytes()
        text = raw.decode("utf-8")
        scanned.append(relative.as_posix())
        current_reader = "scripts/run_20261128" in text or bool(re.search(r"\breader\.(?:review|done|change)\(", text))
        if named or current_reader:
            if args.through is not None and named is None:
                deferred.append("work/" + relative.as_posix())
                continue
            if args.completed_only and (named is None or int(named[1]) not in completed):
                deferred.append("work/" + relative.as_posix())
                continue
            candidates.append({"path": path, "relative": relative, "raw": raw,
                               "filename_page": "" if named is None else int(named[1])})
    spec = importlib.util.spec_from_file_location("fac_retained_script_privacy", args.root / "scripts/integrity_package.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    privacy = []
    module.privacy_scan({"scripts/run_20261128/page_reviews/" + item["relative"].as_posix(): item["raw"]
                         for item in candidates}, lambda severity, message: privacy.append((severity, message)))
    if privacy:
        print(json.dumps({"copied": 0, "privacy_findings": privacy}))
        return 1
    if any(item["path"].read_bytes() != item["raw"] for item in candidates):
        raise ValueError("a page-review program changed during capture; rerun retention")
    rows, changed = [], 0
    for item in candidates:
        target = destination_root / item["relative"]
        current_hash = digest(item["raw"])
        previous_copy = ""
        if target.exists() and target.read_bytes() != item["raw"]:
            previous = target.read_bytes()
            previous_hash = digest(previous)
            version = destination_root / "versions" / previous_hash / item["relative"]
            version.parent.mkdir(parents=True, exist_ok=True)
            if version.exists() and version.read_bytes() != previous:
                raise ValueError("retained version hash/path conflict")
            if not version.exists():
                version.write_bytes(previous)
            previous_copy = version.relative_to(args.root).as_posix()
        if not target.exists() or target.read_bytes() != item["raw"]:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(item["raw"])
            changed += 1
        if target.read_bytes() != item["raw"]:
            raise ValueError("retained page-review bytes differ from capture")
        rows.append({"source_relative": "work/" + item["relative"].as_posix(),
                     "retained_relative": target.relative_to(args.root).as_posix(),
                     "filename_page": item["filename_page"], "bytes": len(item["raw"]),
                     "sha256": current_hash, "previous_version_retained": previous_copy})
    report_root.mkdir(parents=True, exist_ok=True)
    with (report_root / "PAGE_REVIEW_SCRIPT_MANIFEST.tsv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=["source_relative", "retained_relative", "filename_page", "bytes", "sha256", "previous_version_retained"], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    earlier = [row for row in rows if isinstance(row["filename_page"], int) and 197 <= row["filename_page"] <= 228]
    receipt = {"utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
               "python_files_scanned_outside_historical_mechanical_helpers": len(scanned),
               "retained_programs": len(rows), "new_or_updated_copies": changed,
               "retained_bytes": sum(row["bytes"] for row in rows), "privacy_findings": [],
               "filename_pages": [row["filename_page"] for row in rows if isinstance(row["filename_page"], int)],
               "earlier_197_228_current_named_programs_found": len(earlier),
               "source_or_ledger_writes": 0, "programs_executed": 0,
               "completed_only": args.completed_only, "through_printed_page": args.through, "deferred_programs": deferred,
               "scope": "Python programs beneath work, excluding restored mechanical helpers; current continuation reader markers or pNNN_review names."}
    with (report_root / "PAGE_REVIEW_SCRIPT_RETENTION.jsonl").open("a") as stream:
        stream.write(json.dumps(receipt) + "\n")
    lines = ["# Continued page-review program retention", "", f"Capture: {receipt['utc']}.", "",
             f"Retained **{len(rows)} programs**, totaling **{receipt['retained_bytes']} bytes**, as exact byte copies. Relative paths beneath work are preserved beneath scripts/run_20261128/page_reviews. Every copy was compared with its captured source bytes.", "",
             "The retained-program privacy scan found zero absolute-path, file-URI, or literal-email candidates. Programs were copied without execution. Edition sources and correction ledgers were not modified.", "",
             f"The scan examined {len(scanned)} Python programs outside the restored mechanical helper tree. Current continuation markers and pNNN_review names selected the retained programs. Named current programs for pages 197-228 found: {len(earlier)}.", "",
             "The manifest records exact source/destination relative paths, sizes and hashes. A file's presence records retained program text; page and row execution outcomes remain in PAGE_REVIEW.jsonl, SECOND_READING.jsonl, CORRECTIONS.tsv and the progress record.", "",
             "Completed-page gate used: " + str(args.completed_only) + ". Deferred programs: " + (", ".join(deferred) or "none") + ".", "",
             "Maximum printed page requested: " + (str(args.through) if args.through is not None else "none") + ".", "",
             "Rerun this helper before the next checkpoint capture to retain programs created since this capture. A changed retained program's previous bytes are preserved under a hash-named versions directory before its current copy is updated.", ""]
    (report_root / "PAGE_REVIEW_SCRIPT_RETENTION.md").write_text("\n".join(lines))
    print(json.dumps(receipt))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
