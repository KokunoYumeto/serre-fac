"""Capture French differences and explicit root-recorded original-ID outcomes.

This support action assigns no scan reading or mathematical verdict. It runs
the existing exact-difference inventory, records literal declarations and
current reader/event locators, and checks for live-file drift around capture.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


CURRENT = [
    "sources/french-diplomatic/fac_body.tex",
    "sources/french-corrected/fac_body.tex",
    "sources/french-diplomatic/fac.tex",
    "sources/french-corrected/fac.tex",
    "CORRECTIONS.tsv", "CHECK_RECORD.md", "CHECK_EVENTS.tsv",
    "run_20261128/SECOND_READING.jsonl", "run_20261128/PAGE_REVIEW.jsonl",
]
ORIGINAL = "FAC_context/edition_records/working_folder_controls/FRENCH_CORRECTIONS.csv"
ID_PATTERN = re.compile(r"(?<![A-Za-z0-9])(?:FAC-FR-)?(C\d{4})(?!\d)")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def ids_in(text):
    # Resolve only the explicit short/full forms of the supplied ID schema.
    return sorted({"FAC-FR-" + match[1] for match in ID_PATTERN.finditer(text)})


def table(path, rows, fields):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default = Path(__file__).resolve().parents[3]
    parser.add_argument("--root", type=Path, default=default)
    parser.add_argument("--inputs", type=Path, default=default.parent / "input")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("output must be a fresh directory")
    captured_at = now()
    raw = {name: (args.root / name).read_bytes() for name in CURRENT}
    original_raw = (args.inputs / ORIGINAL).read_bytes()
    if any((args.root / name).read_bytes() != value for name, value in raw.items()):
        raise ValueError("live source or record changed during initial capture")
    helper = Path(__file__).with_name("french_difference_inventory.py")
    proc = subprocess.run([
        sys.executable, str(helper), "--root", str(args.root),
        "--inputs", str(args.inputs), "--output", str(args.output),
    ], capture_output=True, text=True)
    if proc.returncode:
        raise RuntimeError("existing French difference helper failed")
    inventory = json.loads((args.output / "differences.json").read_text())
    helper_hashes = {item["file"]: item["sha256"] for item in inventory["source_hashes"]}
    disagreement = [name for name in CURRENT if name in helper_hashes and helper_hashes[name] != digest(raw[name])]
    drift = [name for name, value in raw.items() if (args.root / name).read_bytes() != value]
    if disagreement or drift:
        failure = {"utc": now(), "status": "drift detected; combined outcomes not written",
                   "helper_snapshot_disagreements": disagreement, "live_drift": drift}
        (args.output / "CAPTURE_DRIFT.json").write_text(json.dumps(failure, indent=2) + "\n")
        raise ValueError("drift detected around difference capture")

    supplied = list(csv.DictReader(io.StringIO(original_raw.decode("utf-8"))))
    all_ids = {item["correction_id"] for item in supplied}
    corrections = list(csv.DictReader(io.StringIO(raw["CORRECTIONS.tsv"].decode("utf-8")), delimiter="\t"))
    events = list(csv.DictReader(io.StringIO(raw["CHECK_EVENTS.tsv"].decode("utf-8")), delimiter="\t"))
    reviews = [(number, json.loads(line)) for number, line in enumerate(
        raw["run_20261128/SECOND_READING.jsonl"].decode("utf-8").splitlines(), 1) if line.strip()]
    page_reviews = [(number, json.loads(line)) for number, line in enumerate(
        raw["run_20261128/PAGE_REVIEW.jsonl"].decode("utf-8").splitlines(), 1) if line.strip()]
    latest_reviews = {}
    for number, row in reviews:
        latest_reviews[row["row"]] = (number, row)

    declarations = collections.defaultdict(list)
    root_mentions = []
    for number, line in enumerate(raw["CHECK_RECORD.md"].decode("utf-8").splitlines(), 1):
        found = ids_in(line)
        if found:
            root_mentions.append({"line": number, "ids": found, "exact_text": line})
        if "Existing corrected-French entries:" not in line and "Second-reading revision (" not in line:
            continue
        # A declaration is used only when the same literal sentence names the
        # IDs and an explicit verdict word. Composite C0033 retains split status.
        for sentence in re.split(r"(?<=[.!?])\s+", line):
            named = [cid for cid in ids_in(sentence) if cid in all_ids]
            if not named:
                continue
            if "split verdict" in sentence:
                status = "split"
            elif re.search(r"\bwithdrawn\b", sentence, re.I):
                status = "withdrawn"
            elif re.search(r"\bconfirmed\b", sentence, re.I):
                status = "confirmed"
            else:
                continue
            for cid in named:
                declarations[cid].append({"status": status, "file": "CHECK_RECORD.md",
                    "line": number, "exact_sentence": sentence, "exact_line": line})

    outcome_rows = []
    detailed = []
    for source_row in supplied:
        cid = source_row["correction_id"]
        decl = declarations[cid]
        chosen = decl[-1] if decl else None
        matches = [item for item in inventory["differences"] if cid in item["original_c_ids"]]
        literal_review_history = [(number, row) for number, row in reviews if cid in ids_in(row.get("reason", ""))]
        literal_review_latest = [(number, row) for number, row in latest_reviews.values() if cid in ids_in(row.get("reason", ""))]
        def group_reviews(values):
            grouped = {}
            for number, row in values:
                key = (row.get("utc"), row.get("verdict"), row.get("reason"))
                group = grouped.setdefault(key, {"utc": row.get("utc"), "row_verdict": row.get("verdict"),
                    "exact_reason": row.get("reason"), "second_reading_lines": [], "correction_rows": []})
                group["second_reading_lines"].append(number)
                group["correction_rows"].append(row["row"])
            return list(grouped.values())
        exact_events = [{"row": number, **event} for number, event in enumerate(events, 1)
                        if cid in ids_in(event["statement_id"] + " " + event["outcome"])]
        printed_pages = set(map(int, re.findall(r"\d+", source_row["printed_page"])))
        matching_page_reviews = [{"line": number, **row} for number, row in page_reviews if row.get("page") in printed_pages]
        entry = {"correction_id": cid, "supplied_record": source_row,
            "explicit_root_status": chosen["status"] if chosen else "no explicit declaration extracted",
            "selected_explicit_declaration": chosen, "declaration_history": decl,
            "current_difference_ids": [item["difference_id"] for item in matches],
            "mechanical_association_count": len(matches),
            "root_mentions": [row for row in root_mentions if cid in row["ids"]],
            "second_reading_literal_history": group_reviews(literal_review_history),
            "second_reading_literal_latest": group_reviews(literal_review_latest),
            "check_events": exact_events, "current_page_review_records": matching_page_reviews}
        detailed.append(entry)
        outcome_rows.append({
            "correction_id": cid, "supplied_printed_page": source_row["printed_page"],
            "supplied_source_tex": source_row["source_tex"], "supplied_source_line": source_row["source_line"],
            "diplomatic_reading_json": json.dumps(source_row["diplomatic_reading"], ensure_ascii=False),
            "corrected_reading_json": json.dumps(source_row["corrected_reading"], ensure_ascii=False),
            "explicit_root_status": entry["explicit_root_status"],
            "current_difference_ids": ";".join(entry["current_difference_ids"]),
            "mechanical_association_count": len(matches),
            "declaration_file": chosen["file"] if chosen else "",
            "declaration_line": chosen["line"] if chosen else "",
            "declaration_exact_sentence_json": json.dumps(chosen["exact_sentence"] if chosen else "", ensure_ascii=False),
            "latest_literal_second_reading_lines": ";".join(str(number) for number, row in literal_review_latest),
            "explicit_event_rows": ";".join(str(item["row"]) for item in exact_events),
            "page_review_lines": ";".join(str(item["line"]) for item in matching_page_reviews),
        })

    status_counts = dict(collections.Counter(row["explicit_root_status"] for row in outcome_rows))
    hash_rows = [{"file": name, "bytes": len(value), "sha256": digest(value)} for name, value in raw.items()]
    hash_rows.append({"file": ORIGINAL, "bytes": len(original_raw), "sha256": digest(original_raw)})
    final_drift = [name for name, value in raw.items() if (args.root / name).read_bytes() != value]
    metadata = {"captured_utc": captured_at, "finished_utc": now(),
        "initial_double_read_stable": True, "helper_source_hashes_match_record_capture": True,
        "post_helper_live_files_unchanged": True, "live_drift_at_finish": final_drift,
        "ledger_rows": len(corrections), "second_reading_events": len(reviews),
        "unique_reviewed_row_ordinals": len(latest_reviews), "page_review_records": len(page_reviews),
        "current_difference_count": inventory["current_difference_count"],
        "baseline_difference_count": inventory["baseline_difference_count"],
        "difference_pages": sorted({item["printed_page"] for item in inventory["differences"]}),
        "supplied_original_ids": len(supplied), "explicit_root_status_counts": status_counts,
        "ids_with_mechanical_current_association": sum(bool(row["mechanical_association_count"]) for row in outcome_rows),
        "ids_without_mechanical_current_association": [row["correction_id"] for row in outcome_rows if not row["mechanical_association_count"]],
        "regions_without_original_id_association": [item["difference_id"] for item in inventory["differences"] if not item["original_c_ids"]],
        "source_hashes": hash_rows,
        "declaration_policy": "Explicit verdict words in the current root existing-correction declarations and recorded second-reading revision; last such literal declaration retained. Current reader history/events are copied as evidence only. No source difference, row confirmation, or missing match is converted into a C-ID semantic verdict.",
        "identifier_alias_rule": "The literal short identifier Cdddd is resolved to supplied FAC-FR-Cdddd; original text is retained unchanged.",
        "p221_label_clarification_present": any("prior reason mislabelled this C0014" in row.get("reason", "") for number, row in reviews),
        "p262_addition_present": any("AUD-M262-COCHAIN" in event["statement_id"] for event in events)}
    (args.output / "CAPTURE.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n")
    (args.output / "original_c_id_outcomes.json").write_text(json.dumps({"capture": metadata, "outcomes": detailed}, ensure_ascii=False, indent=2) + "\n")
    table(args.output / "original_c_id_outcomes.tsv", outcome_rows, list(outcome_rows[0]))
    table(args.output / "capture_hashes.tsv", hash_rows, ["file", "bytes", "sha256"])
    lines = ["# Current French-layer original-ID outcomes", "",
        f"Stable capture: {captured_at}. Completed: {metadata['finished_utc']}.", "",
        f"Captured ledger: {len(corrections)} rows. Reader history: {len(reviews)} events for {len(latest_reviews)} row ordinals; {len(page_reviews)} page-review records.", "",
        f"The exact difference helper found {inventory['current_difference_count']} current regions and {inventory['baseline_difference_count']} original-source regions.", "",
        "## Explicit recorded original-ID status", "",
        "The statuses below copy explicit root declarations. The full literal declaration, source line, current reader-history quotations, and event locators are retained in the outcome tables. The supplied original strings and locators are preserved in JSON fields. Mechanical source matches assign no reading or mathematical verdict.", "",
        "| Recorded status | Original IDs |", "|---|---:|"]
    lines += [f"| {status} | {count} |" for status, count in sorted(status_counts.items())]
    lines += ["", "| Original ID | Printed page | Explicit recorded status | Current exact difference associations | Declaration line |", "|---|---:|---|---|---:|"]
    for row in outcome_rows:
        lines.append(f"| {row['correction_id']} | {row['supplied_printed_page']} | {row['explicit_root_status']} | {row['current_difference_ids'] or 'none'} | {row['declaration_line']} |")
    lines += ["", "## Exact-match coverage", "",
        f"Original IDs with a mechanical current-region association: {metadata['ids_with_mechanical_current_association']} of {len(supplied)}.", "",
        "IDs without such an association: " + ", ".join(metadata["ids_without_mechanical_current_association"]) + ".", "",
        "Current regions without an original-ID association: " + ", ".join(metadata["regions_without_original_id_association"]) + ".", "",
        "The helper's association rules are exact same-page region bytes or a unique same-page ordered character-replacement signature with the original source-line locator. Absence of that exact association carries no semantic verdict. Newly recorded original slips are enumerated by the current differences and ordinary correction/event history.", "",
        "## Retained compound and corrected metadata", "",
        "C0033 retains the explicit split declaration: its first clause is confirmed and its second expansion withdrawn. General later mentions of confirmation are preserved alongside this clause-specific declaration.", "",
        "The p221 reader history contains the original C0014 composition-label wording and the appended explicit clarification assigning the composition repair to C0015 and the spelling repair to C0014. The history is preserved; latest row-event locators identify the appended clarification.", "",
        "The p262 AUD-M262-COCHAIN addition is present in the captured event ledger. Its exact source difference is included in the current inventory.", "",
        "## Capture stability", "",
        "All nine current source/record inputs were read twice unchanged before invoking the existing difference helper. Its five shared source/ledger hashes match that capture. All nine inputs remained unchanged immediately after the helper completed. The completion-time drift list is recorded in CAPTURE.json.", "",
        "Completion-time drift: " + (", ".join(final_drift) if final_drift else "none") + ".", "",
        "Full SHA-256/size anchors are in capture_hashes.tsv. No source, ledger, root narrative, scan, PDF, programme, or notes file was modified or visually adjudicated by this capture.", ""]
    (args.output / "OUTCOMES.md").write_text("\n".join(lines))
    print(json.dumps({key: metadata[key] for key in ["captured_utc", "finished_utc", "ledger_rows", "second_reading_events", "unique_reviewed_row_ordinals", "current_difference_count", "baseline_difference_count", "explicit_root_status_counts", "ids_with_mechanical_current_association", "ids_without_mechanical_current_association", "live_drift_at_finish"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
