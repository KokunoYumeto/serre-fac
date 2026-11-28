"""Prepare or create the next FAC continuation checkpoint at its due time.

The default action prints a plan. --create is required for a new archive.
This uses the preserved packager's size-limited, non-overwriting ZIP writer,
adding exact historical-input omissions and stricter member verification.
It performs no source replay or editorial audit and changes no source,
ledger, reader record, or existing file. Persistence is managed separately.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import io
import json
import re
import sys
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path, PurePosixPath

sys.dont_write_bytecode = True
RESTORE_UTC = datetime(2026, 11, 28, 3, 59, 57, 890892, tzinfo=timezone.utc)
INTERVAL = timedelta(minutes=45)
MANIFEST_REL = "run_20261128/mechanical/DUPLICATE_SOURCE_REFERENCES.tsv"
RECEIPTS_REL = "run_20261128/mechanical/checkpoints"
ALLOWED_PDFS = {"pdf/french-diplomatic.pdf", "pdf/french-corrected.pdf", "pdf/english.pdf"}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def load_preserved_packager(root):
    path = root / "scripts/integrity_package.py"
    spec = importlib.util.spec_from_file_location("fac_checkpoint_preserved_packager", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def relative_path(value):
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or "\\" in value:
        raise ValueError("unsafe relative member or manifest path")
    return path


def schedule(root, requested):
    prior = []
    directory = root / RECEIPTS_REL
    for path in sorted(directory.glob("checkpoint_*_capture.json")):
        data = json.loads(path.read_text())
        number = data["checkpoint_number"]
        if number >= 7:
            prior.append((number, datetime.fromisoformat(data["capture_utc"])))
    if prior:
        numbers = sorted(number for number, _ in prior)
        if numbers != list(range(7, max(numbers) + 1)):
            raise ValueError("continuation checkpoint records are not consecutive")
        previous_number, anchor = max(prior)
        expected = previous_number + 1
    else:
        expected, anchor = 7, RESTORE_UTC
    if requested != expected:
        raise ValueError(f"next unused continuation checkpoint number is {expected:02d}")
    return anchor + INTERVAL


def selected_state(root, module, report_rel):
    state = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        if rel == report_rel or module.exclusion(rel):
            continue
        if path.is_symlink():
            raise ValueError("selected deliverable is a symlink: " + rel)
        stat = path.stat()
        state[rel] = (stat.st_size, stat.st_mtime_ns)
    return state


def raw_input_hashes(inputs):
    # The prior checkpoint is a deliverable history, so it is deliberately
    # outside this collection of original source/context inputs.
    roots = [inputs / name for name in (
        "FAC_sources", "FAC_scans", "FAC_context", "GLOSSARY_en_20261119",
        "STANDARDS_20261119b.md", "DECISIONS_20261119b.tsv", "DOUBT_DECISIONS_20261119.tsv",
    )]
    result = {}
    for item in roots:
        paths = sorted(item.rglob("*")) if item.is_dir() else [item]
        for path in paths:
            if path.is_file():
                result.setdefault(digest(path.read_bytes()), []).append(path.relative_to(inputs).as_posix())
    return result


def verify_omissions(files, inputs):
    if MANIFEST_REL not in files:
        raise ValueError("historical-input reconstruction manifest is missing")
    rows = list(csv.DictReader(io.StringIO(files[MANIFEST_REL].decode()), delimiter="\t"))
    expected = {"target_path", "supplied_source_path", "bytes", "sha256"}
    if len(rows) != 38 or not rows or set(rows[0]) != expected:
        raise ValueError("expected the exact 38-row reconstruction manifest")
    if len({row["target_path"] for row in rows}) != 38:
        raise ValueError("duplicate historical omission target")
    supplied_manifest = inputs / "FAC_sources/MANIFEST.tsv"
    original_rows = csv.DictReader((line for line in supplied_manifest.read_text().splitlines()
                                   if not line.startswith("#")), delimiter="\t")
    original = {row["path_in_zip"]: row for row in original_rows}
    for row in rows:
        target = row["target_path"]
        relative_path(target)
        relative_path(row["supplied_source_path"])
        if not target.startswith("recovery/working_files/mechanical/"):
            raise ValueError("historical omission is outside its authorized tree")
        source = inputs / "FAC_sources" / row["supplied_source_path"]
        supplied = source.read_bytes()
        if len(supplied) != int(row["bytes"]) or digest(supplied) != row["sha256"]:
            raise ValueError("historical omission fails supplied-input hash check: " + target)
        if row["supplied_source_path"] != "MANIFEST.tsv":
            original_row = original.get(row["supplied_source_path"])
            if original_row is None or original_row["sha256"].lower() != row["sha256"].lower() or int(original_row["bytes"]) != int(row["bytes"]):
                raise ValueError("historical omission differs from original source manifest: " + target)
        if target in files and files[target] != supplied:
            raise ValueError("historical target was changed and cannot be omitted: " + target)
    return rows


def make_file_list(omitted_rows):
    omitted_targets = {row["target_path"] for row in omitted_rows}

    def file_list(files, locations, excluded):
        stream = io.StringIO()
        stream.write("# FILE_LIST.tsv excludes itself. Included hashes cover exact archive-member bytes.\n")
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["path", "bytes", "sha256", "status", "held_in"])
        for name, raw in sorted(files.items()):
            writer.writerow([name, len(raw), digest(raw), "included", locations[name]])
        for row in sorted(omitted_rows, key=lambda value: value["target_path"]):
            reference = ("FAC_CHECK_FINISH_day.zip::FAC_sources/" + row["supplied_source_path"]
                         + "; original manifest FAC_sources/MANIFEST.tsv; reconstruction " + MANIFEST_REL)
            writer.writerow([row["target_path"], row["bytes"], row["sha256"],
                             "omitted supplied-input duplicate", reference])
        for name, reason in excluded:
            if name not in omitted_targets:
                writer.writerow([name, "", "", "excluded: " + reason, "not an archive deliverable"])
        return stream.getvalue().encode()

    return file_list


def verify_archives(archives, output_dir, files, omitted_rows):
    members, inventories = {}, []
    for archive in archives:
        path = output_dir / archive["name"]
        if path.stat().st_size >= 500_000_000:
            raise ValueError("archive reaches the 500 MB limit")
        if path.stat().st_size != archive["bytes"] or digest(path.read_bytes()) != archive["sha256"]:
            raise ValueError("archive size/hash verification failed")
        with zipfile.ZipFile(path) as zipped:
            if zipped.testzip() is not None:
                raise ValueError("archive CRC check failed")
            for info in zipped.infolist():
                name = info.filename
                relative_path(name)
                if name in members:
                    raise ValueError("duplicate archive member: " + name)
                raw = zipped.read(name)
                members[name] = (archive["name"], len(raw), digest(raw))
                if name == "FILE_LIST.tsv":
                    inventories.append(raw)
                elif name not in files or raw != files[name]:
                    raise ValueError("archive member differs from captured bytes: " + name)
    if len(inventories) != 1 or set(members) != set(files) | {"FILE_LIST.tsv"}:
        raise ValueError("archive membership or inventory count differs from capture")
    reader = csv.DictReader((line for line in inventories[0].decode().splitlines()
                             if not line.startswith("#")), delimiter="\t")
    rows = list(reader)
    included = [row for row in rows if row["status"] == "included"]
    if len(included) != len(files):
        raise ValueError("included inventory row count differs from capture")
    for row in included:
        actual = members.get(row["path"])
        if actual != (row["held_in"], int(row["bytes"]), row["sha256"]):
            raise ValueError("inventory member hash/location mismatch")
    recorded = [row for row in rows if row["status"] == "omitted supplied-input duplicate"]
    expected = {row["target_path"]: row for row in omitted_rows}
    if {row["path"] for row in recorded} != set(expected) or len(recorded) != 38:
        raise ValueError("historical omission inventory differs from manifest")
    for row in recorded:
        expected_row = expected[row["path"]]
        if int(row["bytes"]) != int(expected_row["bytes"]) or row["sha256"] != expected_row["sha256"] or MANIFEST_REL not in row["held_in"]:
            raise ValueError("historical omission inventory lacks exact reconstruction data")
    return inventories[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_root = Path(__file__).resolve().parents[3]
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--inputs", type=Path, default=default_root.parent / "input")
    parser.add_argument("--output-dir", type=Path, default=default_root.parent / "export")
    parser.add_argument("--number", type=int, default=7)
    parser.add_argument("--create", action="store_true")
    args = parser.parse_args()
    due = schedule(args.root, args.number)
    filename = f"FAC_CHECK_checkpoint_{args.number:02d}.zip"
    now = datetime.now(timezone.utc)
    plan = {"checkpoint_number": args.number, "archive": filename,
            "not_before_utc": due.isoformat(), "now_utc": now.isoformat(),
            "due": now >= due, "action": "create" if args.create else "plan only"}
    if not args.create:
        print(json.dumps(plan, indent=2))
        return 0
    if now < due:
        print(json.dumps(dict(plan, error="45-minute cadence has not elapsed; no archive created")))
        return 1
    if (args.output_dir / filename).exists() or list(args.output_dir.glob(f"FAC_CHECK_checkpoint_{args.number:02d}_part*.zip")):
        raise ValueError("checkpoint archive or part already exists; no overwrite permitted")
    receipt_dir = args.root / RECEIPTS_REL
    receipt_names = [f"checkpoint_{args.number:02d}_{suffix}" for suffix in
                     ("capture.json", "FILE_LIST.tsv", "archives.json")]
    if any((receipt_dir / name).exists() for name in receipt_names):
        raise ValueError("checkpoint receipt already exists; no overwrite permitted")
    module = load_preserved_packager(args.root)
    if module.MAX_ZIP_BYTES >= 500_000_000:
        raise ValueError("preserved packager cap exceeds the requested size limit")
    capture_rel = f"{RECEIPTS_REL}/checkpoint_{args.number:02d}_capture.json"
    before = selected_state(args.root, module, capture_rel)
    files, excluded = module.snapshot(args.root, capture_rel)
    after = selected_state(args.root, module, capture_rel)
    if before != after or set(before) != set(files):
        raise ValueError("deliverables changed during checkpoint capture; no archive created")
    if "OPEN_DECISIONS.md" not in files:
        raise ValueError("root's packaging decision record OPEN_DECISIONS.md is required")
    omissions = verify_omissions(files, args.inputs)
    for row in omissions:
        files.pop(row["target_path"], None)
    source_names = {"sources/" + path.relative_to(args.inputs / "FAC_sources").as_posix()
                    for path in (args.inputs / "FAC_sources").rglob("*") if path.is_file()}
    if not source_names.issubset(files):
        raise ValueError("complete current source-tree inventory is missing a required member")
    known_inputs = raw_input_hashes(args.inputs)
    for name, raw in files.items():
        if name not in source_names and digest(raw) in known_inputs:
            raise ValueError("unplanned exact original-input copy remains: " + name)
        if name.endswith(".pdf") and name not in ALLOWED_PDFS:
            raise ValueError("PDF outside the three requested edition outputs: " + name)
    privacy = []
    module.privacy_scan(files, lambda severity, message: privacy.append((severity, message)))
    if privacy:
        print(json.dumps({"error": "privacy verification requires resolution; no archive created", "findings": privacy}))
        return 1
    capture_time = datetime.now(timezone.utc)
    capture = {
        "checkpoint_number": args.number, "capture_utc": capture_time.isoformat(),
        "not_before_utc": due.isoformat(), "next_not_before_utc": (capture_time + INTERVAL).isoformat(),
        "scope": "Complete current deliverables and historical documentation, subject to documented input/runtime exclusions.",
        "source_audit": "No source replay, scan adjudication, or editorial verdict performed by this packaging helper.",
        "packaging_decision": "OPEN_DECISIONS.md",
        "complete_current_source_files": sum(name.startswith("sources/") for name in files),
        "required_original_source_members_present": len(source_names),
        "historical_input_omissions": len(omissions),
        "omitted_bytes": sum(int(row["bytes"]) for row in omissions),
        "reconstruction_manifest": MANIFEST_REL,
        "reconstruction_manifest_sha256": digest(files[MANIFEST_REL]),
        "privacy_findings": 0,
        "file_count_before_this_report": len(files),
        "persistence": "This helper creates local ZIP files. Durable saving is performed separately by the main reader.",
    }
    report = (json.dumps(capture, indent=2) + "\n").encode()
    files[capture_rel] = report
    module.file_list = make_file_list(omissions)
    archives = module.package(files, excluded, args.output_dir / filename)
    inventory = verify_archives(archives, args.output_dir, files, omissions)
    # These are new mechanical receipts; existing root ledgers and records
    # remain untouched. The capture report is also a member of this archive.
    receipt_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        f"checkpoint_{args.number:02d}_capture.json": report,
        f"checkpoint_{args.number:02d}_FILE_LIST.tsv": inventory,
        f"checkpoint_{args.number:02d}_archives.json": (json.dumps({"archives": archives,
            "verified_members": len(files) + 1, "crc_and_member_hashes_verified": True}, indent=2) + "\n").encode(),
    }
    for name, raw in outputs.items():
        with (receipt_dir / name).open("xb") as stream:
            stream.write(raw)
    print(json.dumps({"archives": archives, "capture_utc": capture["capture_utc"],
                      "next_not_before_utc": capture["next_not_before_utc"],
                      "included_files": len(files), "historical_input_omissions": len(omissions),
                      "verified": True}))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, zipfile.BadZipFile, RuntimeError) as exc:
        # Exception messages from the local filesystem may contain private
        # paths. Structured diagnostics above contain relative names only.
        reason = re.sub(r"(?<![A-Za-z0-9:])/(?:Users|home|workspace|tmp|mnt|root|private|Volumes|data|var|usr|opt|etc)/[^\s<>\"'`]*", "<local>", str(exc))
        reason = re.sub(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}", "<email>", reason)
        print(json.dumps({"error": type(exc).__name__, "reason": reason,
                          "operation": "checkpoint packaging stopped; no existing file was overwritten"}))
        raise SystemExit(2)
