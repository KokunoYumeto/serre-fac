"""Prepare or apply reader-record reports without assigning semantic verdicts.

prepare writes a fresh reviewable proposal in the mechanical subtree. apply
writes only CHECK_RECORD.md and the root README.md after dependency/hash
guards. Original page accounts and the historical root README remain exact;
source files, source READMEs, credits, ledgers and reader JSONL are read-only.
"""
from __future__ import annotations

import argparse
import collections
import csv
import difflib
import hashlib
import importlib.util
import io
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

sys.dont_write_bytecode = True
LAYERS = ("as-printed", "corrected", "English", "build")
PAGE_HEADING = re.compile(r"^### Printed page (\d+)\s*$", re.M)
OWN_BLOCK = re.compile(r"^<!-- FAC-CONTINUATION-(SUMMARY|PAGE-\d+) BEGIN -->\n.*?^<!-- FAC-CONTINUATION-\1 END -->\n\n", re.M | re.S)
VERDICT = re.compile(r"\b(confirmed|amended|withdrawn|pending|unreviewed|not yet)\b", re.I)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def safe_relative(value):
    relative = PurePosixPath(value)
    if relative.is_absolute() or ".." in relative.parts or "\\" in value:
        raise ValueError("unsafe relative dependency path")
    return relative


def capture(root, inputs, decisions):
    required = {"CORRECTIONS.tsv", "CHECK_RECORD.md", "README.md",
                "run_20261128/PAGE_REVIEW.jsonl", "run_20261128/SECOND_READING.jsonl"}
    optional = {"PDF_CHECK.md", "NOTES.md", "RECURRENCE_CHECK.md", "CHECK_EVENTS.tsv",
                "TERMINOLOGY_LOW_CONFIDENCE.md", "build_records/final/summary.json",
                "run_20261128/mechanical/FINAL_BUILD_GATES.json", decisions}
    optional.update(f"build_records/final/{layer}.pass{number}.log"
                    for layer in ("french-diplomatic", "french-corrected", "english") for number in range(1, 4))
    optional.update(f"pdf/{layer}.pdf" for layer in ("french-diplomatic", "french-corrected", "english"))
    source_files = {path.relative_to(root).as_posix() for path in (root / "sources").rglob("*") if path.is_file()}
    input_files = {"FAC_sources/french-diplomatic/fac_body.tex", "FAC_sources/french-corrected/fac_body.tex",
                   "FAC_context/edition_records/working_folder_controls/FRENCH_CORRECTIONS.csv"}
    records, data = [], {}
    for scope, base, names in (("root", root, required | optional | source_files), ("inputs", inputs, input_files)):
        for relative in sorted(names):
            safe_relative(relative)
            path = base / relative
            raw = path.read_bytes() if path.is_file() else None
            if raw is None and (scope == "inputs" or relative in required or relative in source_files):
                raise ValueError("required report input is missing: " + relative)
            records.append({"scope": scope, "file": relative, "present": raw is not None,
                            "bytes": None if raw is None else len(raw),
                            "sha256": None if raw is None else digest(raw)})
            data[(scope, relative)] = raw
    return data, records


def verify_dependencies(records, root, inputs, allowed_report_hashes=None):
    allowed_report_hashes = allowed_report_hashes or {}
    problems = []
    expected_sources = {row["file"] for row in records if row["scope"] == "root"
                        and row["file"].startswith("sources/") and row["present"]}
    current_sources = {path.relative_to(root).as_posix() for path in (root / "sources").rglob("*") if path.is_file()}
    if expected_sources != current_sources:
        problems.append("root:source-file inventory changed")
    for row in records:
        base = root if row["scope"] == "root" else inputs
        path = base / safe_relative(row["file"])
        present = path.is_file()
        if present != row["present"]:
            problems.append(row["scope"] + ":" + row["file"] + " presence changed")
            continue
        if not present:
            continue
        got = digest(path.read_bytes())
        allowed = {row["sha256"]}
        if row["scope"] == "root" and row["file"] in allowed_report_hashes:
            allowed.add(allowed_report_hashes[row["file"]])
        if got not in allowed:
            problems.append(row["scope"] + ":" + row["file"] + " bytes changed")
    if problems:
        raise ValueError("report inputs changed: " + "; ".join(problems[:8]))


def parse_jsonl(raw, name):
    result = []
    for line_number, line in enumerate(raw.decode().splitlines(), 1):
        if line.strip():
            value = json.loads(line)
            value = dict(value, _record_line=line_number)
            result.append(value)
    return result


def row_pages(value):
    values = set(map(int, re.findall(r"\d+", value)))
    for match in re.finditer(r"(\d+)\s*[-–]+\s*(\d+)", value):
        first, last = map(int, match.groups())
        values.update(range(first, last + 1))
    return sorted(page for page in values if 197 <= page <= 278)


def confidence_verdict(value):
    matches = list(VERDICT.finditer(value))
    if not matches:
        return "unrecorded"
    status = matches[-1][1].lower()
    return "pending" if status in {"pending", "unreviewed", "not yet"} else status


def last_verdicts(corrections, events):
    latest, issues = {}, []
    for event in events:
        number = event.get("row")
        if not isinstance(number, int) or not 1 <= number <= len(corrections):
            raise ValueError("second-reading event has an invalid correction-row ordinal")
        if event.get("verdict") not in {"confirmed", "amended", "withdrawn"}:
            raise ValueError("second-reading event lacks an explicit recognized verdict")
        if event.get("page") not in row_pages(corrections[number - 1]["printed_page"]):
            raise ValueError("second-reading event has a different page from its ledger row")
        latest[number] = event
    result = []
    for number, row in enumerate(corrections, 1):
        ledger_status = confidence_verdict(row["confidence"])
        event = latest.get(number)
        status = event["verdict"] if event else ledger_status
        if event and ledger_status != status:
            issues.append(f"Row {number}: latest reader event and final confidence status differ.")
        result.append({"row": number, "file": row["file"], "layer": row["layer"],
                       "printed_page": row["printed_page"], "kind": row["kind"],
                       "latest_verdict": status, "confidence_exact": row["confidence"],
                       "verdict_source": "SECOND_READING.jsonl" if event else "last explicit status in ledger confidence",
                       "event_id": "" if event is None else event.get("id", ""),
                       "event_line": "" if event is None else event["_record_line"],
                       "reason": "" if event is None else event.get("reason", ""),
                       "event": event})
    return result, issues


def french_data(data, helper):
    get = lambda scope, path: data[(scope, path)].decode()
    current = helper.differences(get("root", "sources/french-diplomatic/fac_body.tex"), get("root", "sources/french-corrected/fac_body.tex"))
    baseline = helper.differences(get("inputs", "FAC_sources/french-diplomatic/fac_body.tex"), get("inputs", "FAC_sources/french-corrected/fac_body.tex"))
    supplied = list(csv.DictReader(io.StringIO(get("inputs", "FAC_context/edition_records/working_folder_controls/FRENCH_CORRECTIONS.csv"))))
    for item in baseline:
        ids = []
        for row in supplied:
            lines = list(map(int, re.findall(r"\d+", row["source_line"])))
            if item["printed_page"] in row_pages(row["printed_page"]) and any(
                    item["diplomatic_start_line"] <= n <= item["diplomatic_end_line"] or
                    item["corrected_start_line"] <= n <= item["corrected_end_line"] for n in lines):
                ids.append(row["correction_id"])
        item["original_c_ids"] = ids
    old_signatures = collections.defaultdict(list)
    new_signatures = collections.Counter(helper.signature(item) for item in current)
    for item in baseline:
        old_signatures[helper.signature(item)].append(item)
    for number, item in enumerate(current, 1):
        exact = [entry for entry in baseline if entry["printed_page"] == item["printed_page"]
                 and entry["diplomatic_tex"] == item["diplomatic_tex"] and entry["corrected_tex"] == item["corrected_tex"]]
        candidates = old_signatures[helper.signature(item)]
        if len(exact) == 1:
            matches, basis = exact, "exact region bytes on the same printed page"
        elif len(candidates) == 1 and new_signatures[helper.signature(item)] == 1:
            matches, basis = candidates, "unique exact ordered character-replacement signature on the same printed page, with original source-line association"
        else:
            matches, basis = [], "no unique exact mechanical association"
        item["difference_id"] = f"FR-DIFF-{number:03d}"
        item["original_c_ids"] = sorted({value for entry in matches for value in entry["original_c_ids"]})
        item["association_basis"] = basis
    return current


def source_locators(data, corrections, pages, decisions, helper):
    locators = []
    for layer in ("french-diplomatic", "french-corrected"):
        name = f"sources/{layer}/fac_body.tex"
        for page, (offset, lines) in helper.split_pages(data[("root", name)].decode()).items():
            if page is not None:
                locators.append({"page": page, "file": name, "first_line": offset + 1,
                                 "last_line": offset + len(lines), "basis": "current printed-page marker block", "row": ""})
    for (scope, name), raw in data.items():
        if scope != "root" or raw is None or not name.startswith("sources/english/components/") or not name.endswith(".tex"):
            continue
        text = raw.decode()
        leading = []
        for line in text.splitlines():
            if not line.strip() or line.lstrip().startswith("%"):
                leading.append(line)
            else:
                break
        match = re.search(r"printed\s+pp?\.\s*(\d+)(?:\s*[-–]+\s*(\d+))?", "\n".join(leading))
        if match:
            first, last = int(match[1]), int(match[2] or match[1])
            for page in range(first, last + 1):
                locators.append({"page": page, "file": name, "first_line": 1, "last_line": len(text.splitlines()),
                                 "basis": f"whole-component context; header locates printed pages {first}-{last}", "row": ""})
    explicit = []
    for page_record in pages:
        explicit.extend(dict(locator, page=page_record["page"]) for locator in page_record.get("english_locators", []))
    for key, values in decisions.get("english_page_locators", {}).items():
        explicit.extend(dict(locator, page=int(key)) for locator in values)
    for locator in explicit:
        name = locator["file"]
        safe_relative(name)
        raw = data.get(("root", name))
        if raw is None or not name.startswith("sources/english/"):
            raise ValueError("explicit English locator has an absent source file")
        first, last = int(locator["first_line"]), int(locator["last_line"])
        if not 1 <= first <= last <= len(raw.decode().splitlines()):
            raise ValueError("explicit English locator exceeds current source lines")
        if locator.get("source_sha256") and locator["source_sha256"] != digest(raw):
            raise ValueError("explicit English locator's source hash is stale")
        locators.append({"page": int(locator["page"]), "file": name, "first_line": first, "last_line": last,
                         "basis": "explicit reader-supplied current page extent", "row": ""})
    for number, row in enumerate(corrections, 1):
        if row["layer"] != "English" or not row["new"]:
            continue
        raw = data.get(("root", row["file"]))
        if raw is None:
            continue
        text, fragment = raw.decode(), row["new"]
        if text.count(fragment) != 1:
            continue
        start = text.index(fragment)
        first = text.count("\n", 0, start) + 1
        last = first + fragment.rstrip("\n").count("\n")
        for page in row_pages(row["printed_page"]):
            locators.append({"page": page, "file": row["file"], "first_line": first, "last_line": last,
                             "basis": "unique exact current match of ledger new-text fragment; editorial activity recorded separately", "row": number})
    return locators


def build_data(data):
    raw = data.get(("root", "build_records/final/summary.json"))
    result = {"available": raw is not None, "utc": None, "compiler": None, "layers": [], "all_pass_gate": "absent"}
    if raw is None:
        return result
    summary = json.loads(raw)
    result.update(utc=summary.get("utc"), compiler=summary.get("compiler"))
    for row in summary.get("layers", []):
        layer = row["layer"]
        runs = row.get("passes", [])
        result["layers"].append({"layer": layer, "passes": [run.get("returncode") for run in runs],
            "pdf_pages": row.get("pdf_pages"), "pdf_present": data.get(("root", f"pdf/{layer}.pdf")) is not None,
            "max_overfull_pt": row.get("max_overfull_pt"), "overfull_above_2pt": row.get("overfull_above_2pt"),
            "warnings": sum(len(run.get("warnings", [])) for run in runs),
            "final_pass_warnings": len(runs[-1].get("warnings", [])) if runs else None,
            "errors": sum(len(run.get("errors", [])) for run in runs)})
    gate_raw = data.get(("root", "run_20261128/mechanical/FINAL_BUILD_GATES.json"))
    if gate_raw is not None:
        gate = json.loads(gate_raw)
        logs = gate.get("logs", [])
        fresh = len(logs) == 9 and all(data.get(("root", "build_records/final/" + row["log"])) is not None
            and digest(data[("root", "build_records/final/" + row["log"])]) == row["sha256"] for row in logs)
        result["all_pass_gate"] = ("passed" if gate.get("passed") and not gate.get("errors") else "failed") if fresh else "stale"
    return result


def marked(kind, lines):
    return f"<!-- FAC-CONTINUATION-{kind} BEGIN -->\n" + "\n".join(lines) + f"\n<!-- FAC-CONTINUATION-{kind} END -->\n\n"


def number_list(values):
    return ", ".join(map(str, values)) or "none"


def render_summary(report, decisions):
    lines = ["## Current continuation totals", "", f"Captured: {report['utc']}.", "",
             f"The retained first-pass account contains {report['original_page_sections']} page sections. "
             f"The continuation reader has supplied {report['page_review_event_count']} page-account entries covering {report['page_review_count']} distinct printed pages: {number_list(report['page_review_pages'])}.", "",
             "### Correction rows by layer and kind", "", "| Layer | Kind | Ledger rows |", "|---|---|---:|"]
    lines.extend(f"| {row['layer']} | {row['kind']} | {row['rows']} |" for row in report["layer_kind_counts"])
    lines.extend(["", f"Total sequential correction rows: **{report['total_rows']}**. Historical and withdrawn operations remain in the ledger.", "",
                  "### Latest recorded verdicts", "", "| Verdict | Rows |", "|---|---:|"])
    lines.extend(f"| {key} | {value} |" for key, value in report["verdict_counts"].items())
    lines.extend(["", "The last SECOND_READING event for each row takes precedence. Rows without a continuation event use the last explicit status in the confidence field. No status is assigned from a source difference or from this report generator.", "",
                  "### Pages with zero recorded changes", "",
                  "| Layer | No ledger row | No non-withdrawn ledger row |", "|---|---:|---:|"])
    for layer in LAYERS[:3]:
        lines.append(f"| {layer} | {len(report['zero_row_pages'][layer])} | {len(report['zero_nonwithdrawn_pages'][layer])} |")
    lines.extend(["", "These counts use printed-page scopes in the ledger. They describe recorded changes; the dated reader accounts retain the visual comparison findings.", "",
                  "### Corrections that change the mathematics", ""])
    changes = decisions.get("mathematical_changes", [])
    if changes:
        for item in changes:
            lines.append(f"- {item.get('id', '')}; printed page {item['printed_page']}; {item.get('statement', '')}; rows {number_list(item.get('rows', []))}: {item['description']}")
    elif decisions.get("mathematical_change_list_explicitly_empty"):
        lines.append("The main reader explicitly supplied an empty mathematical-change list.")
    else:
        lines.append("The main reader has not supplied the structured mathematical-change list to this reporting helper. The existing page accounts, correction evidence, and check events remain preserved.")
    lines.extend(["", "### Source locators and French-layer differences", "",
                  f"The captured current French bodies have {report['french_difference_count']} exact difference regions. Page blocks below give the current French line ranges and mechanical C-ID associations. FR-DIFF ordinals identify this capture's regions. Original historical source locators remain in their original accounts.", "",
                  "English whole-component context is labelled explicitly. Reader-supplied page extents and unique exact current replacement-fragment matches are separately identified in CURRENT_LOCATORS.tsv in the report proposal.", "",
                  "### Dated history", "",
                  "The original account below is retained verbatim outside the marked continuation blocks. Its dates and earlier status statements belong to the earlier run.", ""])
    return marked("SUMMARY", lines)


def render_page(page, accounts, verdicts, locators, differences, decisions):
    lines = ["#### Continuation records: FAC-20261128", "",
             "Current source locators:", ""]
    for locator in locators:
        if locator["page"] == page and not locator["row"]:
            lines.append(f"- `{locator['file']}`, lines {locator['first_line']}-{locator['last_line']}: {locator['basis']}.")
    lines.extend(["", "Reader page accounts (wording retained):", ""])
    selected_accounts = [item for item in accounts if item["page"] == page]
    if not selected_accounts:
        lines.append("No continuation page account has yet been supplied for this page.")
    for account in selected_accounts:
        lines.extend([f"- {account.get('utc', '')}; {account.get('reader', '')}; PAGE_REVIEW.jsonl line {account['_record_line']}.", "",
                      account.get("findings", ""), "",
                      "Explicitly listed reviewed rows: " + number_list(account.get("reviewed_rows", [])) + ".", ""])
        extra = {key: value for key, value in account.items() if key not in {"page", "findings", "reader", "utc", "reviewed_rows", "_record_line"}}
        if extra:
            lines.extend(["Additional reader-supplied fields:", "", "```json", json.dumps(extra, ensure_ascii=False, indent=2), "```", ""])
    page_verdicts = [item for item in verdicts if page in row_pages(item["printed_page"])]
    counts = collections.Counter(item["latest_verdict"] for item in page_verdicts)
    lines.extend(["Latest row-verdict counts: " + ("; ".join(f"{key} {value}" for key, value in sorted(counts.items())) or "no ledger rows assigned to this page") + ".", "",
                  "The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.", ""])
    groups = collections.defaultdict(list)
    inherited = []
    for item in page_verdicts:
        event = item["event"]
        if event:
            key = (event["verdict"], event.get("reason", ""), event.get("utc", ""), event.get("reviewer", ""), tuple(event.get("images", [])))
            groups[key].append(item)
        else:
            inherited.append(item)
    for (verdict, reason, utc, reviewer, images), items in groups.items():
        lines.extend([f"- Rows {number_list([item['row'] for item in items])}: **{verdict}**. {utc}; {reviewer}.", "",
                      reason, "",
                      "Exact event references: " + "; ".join(f"{item['event_id']} at SECOND_READING.jsonl line {item['event_line']}" for item in items) + ".", "",
                      "Image locators supplied by the reader: " + "; ".join(f"`{value}`" for value in images) + ".", ""])
    if inherited:
        lines.append("Rows retaining their earlier ledger-confidence verdict without a continuation event: " + "; ".join(f"{item['row']} ({item['latest_verdict']})" for item in inherited) + ".")
        lines.append("")
    current = [item for item in differences if item["printed_page"] == page]
    lines.extend(["Current French-layer difference locators (mechanical association only):", ""])
    if not current:
        lines.append("The captured diplomatic and corrected page blocks are byte-identical.")
        lines.append("")
    for item in current:
        ids = ", ".join(item["original_c_ids"]) or "none uniquely associated"
        lines.extend([f"- {item['difference_id']}: diplomatic lines {item['diplomatic_start_line']}-{item['diplomatic_end_line']}; corrected lines {item['corrected_start_line']}-{item['corrected_end_line']}; original C IDs: {ids}.",
                      f"  Association: {item['association_basis']}.", "", "```json", json.dumps(item["atomic_changes"], ensure_ascii=False), "```", ""])
    explicit = [item for item in decisions.get("existing_c_verdicts", []) if int(item["printed_page"]) == page]
    if explicit:
        lines.extend(["Additional explicit original-correction verdicts supplied by the main reader:", ""])
        for item in explicit:
            lines.extend([f"- {item['id']}: {item['verdict']}. {item.get('reason', '')} Reference: {item.get('record_ref', '')}.", ""])
    return marked(f"PAGE-{page}", lines)


def render_check_record(original, report, accounts, verdicts, locators, differences, decisions):
    historical = OWN_BLOCK.sub("", original)
    matches = list(PAGE_HEADING.finditer(historical))
    numbers = [int(match[1]) for match in matches]
    if numbers != list(range(197, 279)):
        raise ValueError("existing CHECK_RECORD must retain the 82 ordered original page sections")
    pieces = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(historical)
        pieces.append(historical[match.start():end] + render_page(int(match[1]), accounts, verdicts, locators, differences, decisions))
    prefix = historical[:matches[0].start()]
    insertion = prefix.find("## Audit status")
    if insertion < 0:
        insertion = len(prefix)
    result = prefix[:insertion] + render_summary(report, decisions) + prefix[insertion:] + "".join(pieces)
    if OWN_BLOCK.sub("", result) != historical:
        raise ValueError("generated blocks do not preserve the original account exactly")
    return result, historical


def write_tsv(path, rows, columns):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def prepare(args):
    root, inputs = args.root.resolve(), args.inputs.resolve()
    output = args.output.resolve()
    if not output.is_relative_to(root / "run_20261128/mechanical") or output.exists():
        raise ValueError("prepare requires a fresh output directory in the mechanical subtree")
    decisions_path = (args.decisions.resolve() if args.decisions else root / "run_20261128/REPORT_DECISIONS.json")
    if not decisions_path.is_relative_to(root):
        raise ValueError("reader decision metadata must have a relative location inside FAC_CHECK")
    decisions_rel = decisions_path.relative_to(root).as_posix()
    data, dependencies = capture(root, inputs, decisions_rel)
    raw_decisions = data[("root", decisions_rel)]
    decisions = json.loads(raw_decisions) if raw_decisions is not None else {}
    corrections = list(csv.DictReader(io.StringIO(data[("root", "CORRECTIONS.tsv")].decode()), delimiter="\t"))
    accounts = parse_jsonl(data[("root", "run_20261128/PAGE_REVIEW.jsonl")], "PAGE_REVIEW.jsonl")
    events = parse_jsonl(data[("root", "run_20261128/SECOND_READING.jsonl")], "SECOND_READING.jsonl")
    for account in accounts:
        if account.get("page") not in range(197, 279):
            raise ValueError("continuation page record lies outside the printed page range")
        if any(not isinstance(number, int) or not 1 <= number <= len(corrections) for number in account.get("reviewed_rows", [])):
            raise ValueError("page review names an absent ledger row")
    pages = list(dict.fromkeys(account["page"] for account in accounts))
    if pages != list(range(197, 197 + len(pages))):
        raise ValueError("first appearance of continuation page records is not an ordered page prefix")
    verdicts, issues = last_verdicts(corrections, events)
    here = Path(__file__).resolve().parent
    helper = load_module("fac_french_report_inventory", here / "french_difference_inventory.py")
    readme_helper = load_module("fac_readme_report", here / "report_readme.py")
    differences = french_data(data, helper)
    locators = source_locators(data, corrections, accounts, decisions, helper)
    totals = collections.Counter((row["layer"], row["kind"]) for row in corrections)
    by_status = collections.Counter(row["latest_verdict"] for row in verdicts)
    zero_all, zero_active = {}, {}
    for layer in LAYERS[:3]:
        present = {page for row in verdicts if row["layer"] == layer for page in row_pages(row["printed_page"])}
        active = {page for row in verdicts if row["layer"] == layer and row["latest_verdict"] != "withdrawn" for page in row_pages(row["printed_page"])}
        zero_all[layer] = sorted(set(range(197, 279)) - present)
        zero_active[layer] = sorted(set(range(197, 279)) - active)
    build = build_data(data)
    declarations = {key: decisions.get(key, {"status": "not supplied"}) for key in ("notes", "pdf_review", "recurrence")}
    blockers = list(issues)
    if pages != list(range(197, 279)):
        blockers.append("Continuation page records do not yet cover all 82 pages.")
    if by_status["pending"] or by_status["unrecorded"]:
        blockers.append("Some correction rows lack a completed explicit verdict.")
    if not decisions.get("mathematical_changes") and not decisions.get("mathematical_change_list_explicitly_empty"):
        blockers.append("The main reader has not supplied the mathematical-change list.")
    if len(build["layers"]) != 3 or any(row["passes"] != [0, 0, 0] or row["errors"] or not row["pdf_present"] for row in build["layers"]):
        blockers.append("Successful three-pass build records and all three PDFs are not established.")
    if build["all_pass_gate"] != "passed":
        blockers.append("The fresh all-nine-log overflow/error gate has not passed.")
    for key, document in (("notes", "NOTES.md"), ("pdf_review", "PDF_CHECK.md"), ("recurrence", "RECURRENCE_CHECK.md")):
        if declarations[key].get("status") != "complete" or not data.get(("root", document)):
            blockers.append("The main reader has not recorded complete " + key + " status with its document.")
    claimed = decisions.get("completion_status", "in progress")
    status = claimed if claimed != "complete" or not blockers else "completion declaration has unresolved checks"
    report = {
        "utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "total_rows": len(corrections), "layer_kind_counts": [{"layer": layer, "kind": kind, "rows": count} for (layer, kind), count in sorted(totals.items())],
        "verdict_counts": {key: by_status[key] for key in ("confirmed", "amended", "withdrawn", "pending", "unrecorded")},
        "page_review_count": len(pages), "page_review_event_count": len(accounts), "page_review_pages": pages,
        "original_page_sections": len(PAGE_HEADING.findall(OWN_BLOCK.sub("", data[("root", "CHECK_RECORD.md")].decode()))),
        "zero_row_pages": zero_all, "zero_nonwithdrawn_pages": zero_active,
        "french_difference_count": len(differences), "build": build, "declarations": declarations,
        "completion_status": status, "completion_blockers": blockers,
        "reader_decisions_present": raw_decisions is not None,
    }
    check_record, historical_record = render_check_record(data[("root", "CHECK_RECORD.md")].decode(), report, accounts, verdicts, locators, differences, decisions)
    original_readme = data[("root", "README.md")].decode()
    historical_readme = readme_helper.extract_historical_readme(original_readme)
    readme = readme_helper.render_readme(report, historical_readme)
    if readme_helper.extract_historical_readme(readme) != historical_readme:
        raise ValueError("README generation did not preserve its historical bytes")
    verify_dependencies(dependencies, root, inputs)
    proposed = {"CHECK_RECORD.md": check_record.encode(), "README.md": readme.encode()}
    outputs = {name: {"proposal": name.replace(".md", ".proposed.md"), "before_sha256": digest(data[("root", name)]), "proposed_sha256": digest(raw)} for name, raw in proposed.items()}
    plan = {"utc": report["utc"], "scope": "Root CHECK_RECORD.md and README.md only; reader verdicts copied without semantic inference.",
            "dependencies": dependencies, "outputs": outputs,
            "historical_check_record_sha256": digest(historical_record.encode()),
            "historical_readme_sha256": digest(historical_readme.encode()),
            "reader_claimed_complete": claimed == "complete", "completion_blockers": blockers,
            "helper_hashes": {path.name: digest(path.read_bytes()) for path in (Path(__file__), here / "report_readme.py", here / "french_difference_inventory.py")}}
    output.mkdir(parents=True)
    for name, raw in proposed.items():
        (output / outputs[name]["proposal"]).write_bytes(raw)
        (output / name.replace(".md", ".before.md")).write_bytes(data[("root", name)])
    (output / "plan.json").write_text(json.dumps(plan, indent=2) + "\n")
    (output / "REPORT_SUMMARY.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    (output / "CURRENT_FRENCH_DIFFERENCES.json").write_text(json.dumps(differences, ensure_ascii=False, indent=2) + "\n")
    write_tsv(output / "CURRENT_LOCATORS.tsv", locators, ["page", "file", "first_line", "last_line", "basis", "row"])
    write_tsv(output / "LATEST_VERDICTS.tsv", verdicts, ["row", "file", "layer", "printed_page", "kind", "latest_verdict", "confidence_exact", "verdict_source", "event_id", "event_line", "reason"])
    for name, raw in proposed.items():
        diff = difflib.unified_diff(data[("root", name)].decode().splitlines(keepends=True), raw.decode().splitlines(keepends=True), fromfile=name + " (before)", tofile=name + " (proposed)")
        (output / name.replace(".md", ".diff")).write_text("".join(diff))
    lines = ["# Report proposal", "", f"Captured: {report['utc']}.", "",
             f"Rows: {len(corrections)}. Continuation pages: {len(pages)}. French difference regions: {len(differences)}.", "",
             "Only root CHECK_RECORD.md and README.md are proposed for update. All original page-account bytes are preserved outside marked generated blocks. The original README is preserved verbatim in its labelled historical appendix. Source files and source READMEs are read-only.", "",
             "Latest row verdicts are taken from the last explicit continuation event, falling back to the last explicit confidence status. No semantic decision is derived from spelling, mathematics, source differences, or a zero count.", "",
             "## Outstanding completion checks", ""]
    lines.extend("- " + value for value in blockers)
    if not blockers:
        lines.append("No unresolved condition in the implemented reporting checks. The main reader's explicit completion declarations remain the substantive authority.")
    (output / "PLAN.md").write_text("\n".join(lines) + "\n")
    print(json.dumps({"prepared": True, "root_files_changed": 0, "rows": len(corrections), "continuation_pages": len(pages), "completion_status": status, "completion_blockers": blockers}))
    return 0


def apply(args):
    proposal = args.proposal.resolve()
    if (proposal / "APPLIED.json").exists():
        raise ValueError("proposal already has an application receipt")
    plan = json.loads((proposal / "plan.json").read_text())
    if plan["reader_claimed_complete"] and plan["completion_blockers"]:
        raise ValueError("a completion claim remains blocked by the recorded reporting checks")
    here = Path(__file__).resolve().parent
    for name, expected in plan["helper_hashes"].items():
        if digest((here / name).read_bytes()) != expected:
            raise ValueError("a reporting helper changed after preparation")
    permitted = {name: row["proposed_sha256"] for name, row in plan["outputs"].items()}
    if set(permitted) != {"CHECK_RECORD.md", "README.md"}:
        raise ValueError("proposal attempts an unauthorized report target")
    verify_dependencies(plan["dependencies"], args.root, args.inputs, permitted)
    payloads = {}
    for name, row in plan["outputs"].items():
        raw = (proposal / safe_relative(row["proposal"])).read_bytes()
        if digest(raw) != row["proposed_sha256"]:
            raise ValueError("proposed report bytes changed after preparation")
        payloads[name] = raw
    if digest(OWN_BLOCK.sub("", payloads["CHECK_RECORD.md"].decode()).encode()) != plan["historical_check_record_sha256"]:
        raise ValueError("historical page-account preservation check failed")
    readme_helper = load_module("fac_readme_apply", here / "report_readme.py")
    if digest(readme_helper.extract_historical_readme(payloads["README.md"].decode()).encode()) != plan["historical_readme_sha256"]:
        raise ValueError("historical README preservation check failed")
    for name, raw in payloads.items():
        target = args.root / name
        if digest(target.read_bytes()) == digest(raw):
            continue
        temporary = target.with_name(target.name + ".report-update.tmp")
        with temporary.open("xb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, target)
    verify_dependencies(plan["dependencies"], args.root, args.inputs, permitted)
    receipt = {"utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
               "updated_root_files": permitted, "source_and_reader_inputs_unchanged": True,
               "historical_page_accounts_preserved": True, "historical_readme_preserved": True}
    (proposal / "APPLIED.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_root = Path(__file__).resolve().parents[3]
    parser.add_argument("action", choices=("prepare", "apply"))
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--inputs", type=Path, default=default_root.parent / "input")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--proposal", type=Path)
    parser.add_argument("--decisions", type=Path)
    args = parser.parse_args()
    if args.action == "prepare" and args.output is None:
        parser.error("prepare requires --output")
    if args.action == "apply" and args.proposal is None:
        parser.error("apply requires --proposal")
    return prepare(args) if args.action == "prepare" else apply(args)


if __name__ == "__main__":
    raise SystemExit(main())
