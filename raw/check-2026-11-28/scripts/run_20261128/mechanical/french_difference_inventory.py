"""Capture exact current French-layer differences, without assigning verdicts.

Page markers partition the comparison. Source strings retain every byte after
UTF-8 decoding, including line endings. Original correction-ID associations
use recorded source lines and exact page-specific difference signatures.
"""
from __future__ import annotations

import argparse
import collections
import csv
import difflib
import hashlib
import io
import json
import re
from datetime import datetime, timezone
from pathlib import Path

MARKER = re.compile(r"^%{5,}.*printed p\. (\d+)")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def split_pages(text):
    lines = text.splitlines(keepends=True)
    starts = [(index, int(match[1])) for index, line in enumerate(lines)
              if (match := MARKER.search(line))]
    result = {}
    if starts and starts[0][0]:
        result[None] = (0, lines[:starts[0][0]])
    for index, (start, page) in enumerate(starts):
        end = starts[index + 1][0] if index + 1 < len(starts) else len(lines)
        if page in result:
            raise ValueError("duplicate printed-page marker")
        result[page] = (start, lines[start:end])
    return result


def atoms(old, new):
    return [[old[a:b], new[c:d]] for tag, a, b, c, d in
            difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes()
            if tag != "equal"]


def differences(old, new):
    left, right = split_pages(old), split_pages(new)
    if set(left) != set(right):
        raise ValueError("French page-marker sets differ")
    result = []
    for page in sorted(left, key=lambda value: -1 if value is None else value):
        offset_a, a = left[page]
        offset_b, b = right[page]
        for tag, start_a, end_a, start_b, end_b in difflib.SequenceMatcher(
                None, a, b, autojunk=False).get_opcodes():
            if tag == "equal":
                continue
            old_block, new_block = "".join(a[start_a:end_a]), "".join(b[start_b:end_b])
            result.append({
                "printed_page": page, "operation": tag,
                "diplomatic_start_line": offset_a + start_a + 1,
                "diplomatic_end_line": offset_a + end_a,
                "diplomatic_line_count": end_a - start_a,
                "corrected_start_line": offset_b + start_b + 1,
                "corrected_end_line": offset_b + end_b,
                "corrected_line_count": end_b - start_b,
                "diplomatic_tex": old_block, "corrected_tex": new_block,
                "atomic_changes": atoms(old_block, new_block),
            })
    return result


def signature(item):
    return (item["printed_page"], json.dumps(item["atomic_changes"], ensure_ascii=False))


def write_tsv(path, rows, columns):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def compact_lines(item):
    ids = ", ".join(item["original_c_ids"]) or "none mechanically associated"
    return [
        f"## {item['difference_id']} | printed page {item['printed_page']}", "",
        f"Diplomatic lines {item['diplomatic_start_line']}-{item['diplomatic_end_line']}; "
        f"corrected lines {item['corrected_start_line']}-{item['corrected_end_line']}.",
        f"Original C IDs: {ids}. Association: {item['association_basis']}.", "",
        "Exact character replacements (JSON old/new pairs):", "", "```json",
        json.dumps(item["atomic_changes"], ensure_ascii=False), "```", "",
        "Diplomatic region:", "", "```tex", item["diplomatic_tex"].rstrip("\n"), "```", "",
        "Corrected region:", "", "```tex", item["corrected_tex"].rstrip("\n"), "```", "",
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    root_default = Path(__file__).resolve().parents[3]
    parser.add_argument("--root", type=Path, default=root_default)
    parser.add_argument("--inputs", type=Path, default=root_default.parent / "input")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--inventory", type=Path)
    parser.add_argument("--page", type=int)
    args = parser.parse_args()
    if args.inventory:
        data = json.loads(args.inventory.read_text())
        selected = [item for item in data["differences"] if args.page is None or item["printed_page"] == args.page]
        print("\n".join(line for item in selected for line in compact_lines(item)) or "No current French-layer difference in this captured page.")
        return 0
    if args.output is None or args.output.exists():
        parser.error("capture requires a fresh --output directory")
    current_paths = {
        "sources/french-diplomatic/fac_body.tex": args.root / "sources/french-diplomatic/fac_body.tex",
        "sources/french-corrected/fac_body.tex": args.root / "sources/french-corrected/fac_body.tex",
        "sources/french-diplomatic/fac.tex": args.root / "sources/french-diplomatic/fac.tex",
        "sources/french-corrected/fac.tex": args.root / "sources/french-corrected/fac.tex",
        "CORRECTIONS.tsv": args.root / "CORRECTIONS.tsv",
    }
    input_paths = {
        "FAC_sources/french-diplomatic/fac_body.tex": args.inputs / "FAC_sources/french-diplomatic/fac_body.tex",
        "FAC_sources/french-corrected/fac_body.tex": args.inputs / "FAC_sources/french-corrected/fac_body.tex",
        "FAC_context/edition_records/working_folder_controls/FRENCH_CORRECTIONS.csv": args.inputs / "FAC_context/edition_records/working_folder_controls/FRENCH_CORRECTIONS.csv",
    }
    all_paths = dict(current_paths, **input_paths)
    raw = {name: path.read_bytes() for name, path in all_paths.items()}
    if any(path.read_bytes() != raw[name] for name, path in all_paths.items()):
        raise ValueError("an input changed during capture; choose a fresh capture")
    text = {name: value.decode("utf-8") for name, value in raw.items()}
    baseline = differences(text["FAC_sources/french-diplomatic/fac_body.tex"], text["FAC_sources/french-corrected/fac_body.tex"])
    current = differences(text["sources/french-diplomatic/fac_body.tex"], text["sources/french-corrected/fac_body.tex"])
    supplied_name = "FAC_context/edition_records/working_folder_controls/FRENCH_CORRECTIONS.csv"
    supplied = list(csv.DictReader(io.StringIO(text[supplied_name])))
    for number, item in enumerate(baseline, 1):
        item["baseline_region"] = number
        item["original_c_ids"] = []
        for row in supplied:
            pages = list(map(int, re.findall(r"\d+", row["printed_page"])))
            locations = list(map(int, re.findall(r"\d+", row["source_line"])))
            page_matches = item["printed_page"] in pages or (len(pages) == 2 and min(pages) <= item["printed_page"] <= max(pages))
            line_matches = any(item["diplomatic_start_line"] <= line <= item["diplomatic_end_line"]
                               or item["corrected_start_line"] <= line <= item["corrected_end_line"]
                               for line in locations)
            if page_matches and line_matches:
                item["original_c_ids"].append(row["correction_id"])
    baseline_by_signature = collections.defaultdict(list)
    current_by_signature = collections.defaultdict(list)
    for item in baseline:
        baseline_by_signature[signature(item)].append(item)
    for item in current:
        current_by_signature[signature(item)].append(item)
    for number, item in enumerate(current, 1):
        item["difference_id"] = f"FR-DIFF-{number:03d}"
        exact_regions = [entry for entry in baseline
                         if item["printed_page"] == entry["printed_page"]
                         and item["diplomatic_tex"] == entry["diplomatic_tex"]
                         and item["corrected_tex"] == entry["corrected_tex"]]
        candidates = baseline_by_signature[signature(item)]
        item["candidate_original_c_ids"] = sorted({cid for entry in candidates for cid in entry["original_c_ids"]})
        if len(exact_regions) == 1:
            associated = exact_regions
            basis = "exact diplomatic and corrected region bytes, same printed page"
        elif len(candidates) == 1 and len(current_by_signature[signature(item)]) == 1:
            associated = candidates
            basis = "unique exact ordered character-replacement signature on the same printed page; supplied source-line locator identifies original region"
        else:
            associated = []
            basis = "no unique exact mechanical association"
        item["original_c_ids"] = sorted({cid for entry in associated for cid in entry["original_c_ids"]})
        item["baseline_regions"] = [entry["baseline_region"] for entry in associated]
        item["association_basis"] = basis
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    source_hashes = [{"file": name, "bytes": len(value), "sha256": digest(value)} for name, value in raw.items()]
    result = {
        "utc": timestamp,
        "scope": "Exact current French-layer source differences and mechanical original-ID associations; no scan or mathematical verdict.",
        "source_hashes": source_hashes,
        "entrypoints_byte_identical": raw["sources/french-diplomatic/fac.tex"] == raw["sources/french-corrected/fac.tex"],
        "current_difference_count": len(current),
        "baseline_difference_count": len(baseline),
        "differences": current,
    }
    args.output.mkdir(parents=True)
    (args.output / "differences.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    fields = ["difference_id", "printed_page", "diplomatic_start_line", "diplomatic_end_line", "corrected_start_line", "corrected_end_line", "original_c_ids", "association_basis", "atomic_changes_json", "diplomatic_tex_json", "corrected_tex_json"]
    table = []
    for item in current:
        row = {field: item[field] for field in fields if field in item}
        row["original_c_ids"] = ";".join(item["original_c_ids"])
        for key in ("atomic_changes", "diplomatic_tex", "corrected_tex"):
            row[key + "_json"] = json.dumps(item[key], ensure_ascii=False)
        table.append(row)
    write_tsv(args.output / "differences.tsv", table, fields)
    pages = [{"printed_page": page, "difference_count": sum(item["printed_page"] == page for item in current),
              "difference_ids": ";".join(item["difference_id"] for item in current if item["printed_page"] == page)}
             for page in range(197, 279)]
    write_tsv(args.output / "pages.tsv", pages, ["printed_page", "difference_count", "difference_ids"])
    id_rows = []
    for row in supplied:
        matches = [item for item in current if row["correction_id"] in item["original_c_ids"]]
        id_rows.append({"correction_id": row["correction_id"], "supplied_printed_page": row["printed_page"],
                        "supplied_source_line": row["source_line"],
                        "current_difference_ids": ";".join(item["difference_id"] for item in matches),
                        "association_count": len(matches)})
    write_tsv(args.output / "original_c_id_locations.tsv", id_rows, list(id_rows[0]))
    lines = ["# Current French-layer difference inventory", "", f"Captured: {timestamp}.", "",
             f"{len(current)} current difference regions; {len(baseline)} original-source difference regions.", "",
             "All quoted strings come from the captured current source pair. JSON preserves exact line endings; the readable blocks omit their final newline for display only.",
             "Original IDs are mechanically associated through recorded source lines and the explicitly named exact comparison. No association assigns a reading or mathematical verdict.", ""]
    for item in current:
        lines.extend(compact_lines(item))
    (args.output / "DIFFERENCES.md").write_text("\n".join(lines) + "\n")
    print(json.dumps({"regions": len(current), "pages_with_differences": sum(row["difference_count"] > 0 for row in pages),
                      "regions_with_original_c_ids": sum(bool(item["original_c_ids"]) for item in current),
                      "supplied_ids_associated": sum(row["association_count"] > 0 for row in id_rows),
                      "entrypoints_byte_identical": result["entrypoints_byte_identical"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
