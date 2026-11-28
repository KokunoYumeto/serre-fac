"""Plan/render final FAC PDF pages for the main reader's visual inspection.

Selection combines every exactly mapped >10 pt source region with nine
deterministic physical-page positions per layer. The helper supplies no visual
verdict. Full-page rasters stay outside the deliverable tree.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import io
import json
import re
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

LAYERS = {"french-diplomatic": "fac", "french-corrected": "fac",
          "english": "Serre_FAC_English_complete_reference_v2"}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def read_table(path):
    raw = path.read_bytes()
    return list(csv.DictReader(io.StringIO(raw.decode()), delimiter="\t")), digest(raw)


def numbers(value):
    return sorted(set(map(int, re.findall(r"\d+", value or ""))))


def public_name(path, workspace):
    resolved = path.resolve()
    return resolved.relative_to(workspace.resolve()).as_posix() if resolved.is_relative_to(workspace.resolve()) else path.name


def source_relative(value):
    value = value.replace("\\", "/")
    if value.startswith("sources/"):
        value = value[len("sources/"):]
    path = PurePosixPath(value)
    if not value or path.is_absolute() or ".." in path.parts:
        raise ValueError("source locator is missing or unsafe")
    return value


def exact_current_lines(before_raw, current_raw, first, last):
    before, current = before_raw.decode(), current_raw.decode()
    lines = before.splitlines(keepends=True)
    if not 1 <= first <= last <= len(lines):
        return None, "recorded source range is outside the supplied before-build source", ""
    fragment = "".join(lines[first - 1:last])
    if before_raw == current_raw:
        return (first, last), "entire source file is byte-identical", fragment
    for extra in (0, 1, 2, 4, 8, 16):
        left, right = max(0, first - 1 - extra), min(len(lines), last + extra)
        context = "".join(lines[left:right])
        if context and current.count(context) == 1:
            start = current.index(context) + len("".join(lines[left:first - 1]))
            current_first = current.count("\n", 0, start) + 1
            current_last = current_first + len(fragment.splitlines()) - 1
            return (current_first, current_last), "unique exact source context; no whitespace or TeX normalization", fragment
    return None, "before-build source region has no unique exact current context", fragment


def synctex_mapping(path):
    tags, locations, page = {}, {}, 0
    with gzip.open(path, "rt", errors="strict") as stream:
        for line in stream:
            match = re.match(r"Input:(\d+):(.+)", line)
            if match:
                tags[int(match[1])] = match[2]
                continue
            match = re.match(r"\{(\d+)", line)
            if match:
                page = int(match[1])
                continue
            match = re.match(r"[\[\(hvkxgr$](\d+),(\d+):", line)
            if match and page:
                locations.setdefault((int(match[1]), int(match[2])), set()).add(page)
    return tags, locations


def current_physical_pages(root, build_work, layer, relative, lines, pdf_hash):
    if build_work is None:
        return [], "current isolated build directory was not supplied"
    copied = build_work / "sources" / relative
    delivered = root / "sources" / relative
    compiled = build_work / "compiled" / layer / (LAYERS[layer] + ".pdf")
    sync = build_work / "compiled" / layer / (LAYERS[layer] + ".synctex.gz")
    if not copied.is_file() or not compiled.is_file() or not sync.is_file():
        return [], "current build source copy, compiled PDF, or SyncTeX is unavailable"
    if copied.read_bytes() != delivered.read_bytes():
        return [], "current source no longer matches the isolated build source"
    if digest(compiled.read_bytes()) != pdf_hash:
        return [], "isolated compiled PDF differs from the delivered PDF"
    tags, locations = synctex_mapping(sync)
    expected = copied.resolve()
    cwd = (build_work / "sources" / layer).resolve()
    matching = []
    for tag, raw_path in tags.items():
        path = Path(raw_path)
        actual = path.resolve() if path.is_absolute() else (cwd / path).resolve()
        if actual == expected:
            matching.append(tag)
    if not matching:
        return [], "no exact matching current-source Input tag in SyncTeX"
    result = sorted({page for (tag, line), pages in locations.items()
                     if tag in matching and lines[0] <= line <= lines[1] for page in pages})
    return result, "exact current source range and matching SyncTeX tags" if result else "no SyncTeX node is assigned to the exact source range"


def write_tsv(path, rows, fields):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_root = Path(__file__).resolve().parents[3]
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--current-build-work", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--render-dir", type=Path)
    parser.add_argument("--render", action="store_true")
    parser.add_argument("--dpi", type=int, default=200)
    parser.add_argument("--detail-bands", action="store_true")
    parser.add_argument("--additional-overflows", nargs=2, action="append", metavar=("TABLE", "BEFORE_SOURCE_TREE"), default=[])
    args = parser.parse_args()
    root, output = args.root.resolve(), args.output.resolve()
    workspace = root.parent
    if output.exists() or not output.is_relative_to(root / "run_20261128/mechanical"):
        parser.error("--output must be a fresh directory in the mechanical subtree")
    if args.dpi < 150:
        parser.error("use at least 150 dpi for visual review")
    render_dir = args.render_dir.resolve() if args.render_dir else workspace / "work" / ("pdf_visual_" + output.name)
    if render_dir.is_relative_to(root):
        parser.error("full-page rasters must be placed outside the deliverable tree")
    if args.render and render_dir.exists():
        parser.error("--render-dir must be fresh when rendering")
    import fitz
    documents, pdfs = {}, {}
    for layer in LAYERS:
        path = root / "pdf" / (layer + ".pdf")
        raw = path.read_bytes()
        doc = fitz.open(stream=raw, filetype="pdf")
        documents[layer] = doc
        pdfs[layer] = {"file": f"pdf/{layer}.pdf", "sha256": digest(raw), "bytes": len(raw), "physical_pages": len(doc)}
    default_table = root / "run_20261128/mechanical/pdf_visual_preparation/baseline_overflows.tsv"
    tables = [(default_table, workspace / "input/FAC_sources")]
    tables.extend((Path(table), Path(sources)) for table, sources in args.additional_overflows)
    selected = {layer: {} for layer in LAYERS}
    for layer, info in pdfs.items():
        count = info["physical_pages"]
        spread = sorted({1 + ((count - 1) * index + 4) // 8 for index in range(9)})
        for page in spread:
            selected[layer].setdefault(page, []).append("deterministic spread")
    mappings, ambiguities, table_records = [], [], []
    for table_index, (table, before_sources) in enumerate(tables, 1):
        rows, table_hash = read_table(table)
        table_records.append({"table": public_name(table, workspace), "sha256": table_hash, "rows": len(rows),
                              "before_source_tree": public_name(before_sources, workspace)})
        for row_index, row in enumerate(rows, 1):
            if float(row.get("excess_pt") or 0) <= 10:
                continue
            identifier = f"OVERFLOW-{table_index:02d}-{row_index:03d}"
            layer = row.get("layer", "")
            entry = {"id": identifier, "layer": layer, "excess_pt": row["excess_pt"],
                     "record": row.get("record", public_name(table, workspace)),
                     "record_line": row.get("record_line", ""), "pass": row.get("pass", "3 (build-driver final-pass table)"),
                     "source": row.get("source", ""),
                     "before_first_line": row.get("source_first_line", row.get("first_line", "")),
                     "before_last_line": row.get("source_last_line", row.get("last_line", "")),
                     "baseline_physical_pages_recorded": numbers(row.get("physical_pdf_pages_synctex", row.get("pdf_pages_synctex", ""))),
                     "next_logged_page_label": row.get("next_logged_page_label", ""),
                     "warning": row.get("warning", ""), "current_physical_pages": [],
                     "source_mapping_basis": "", "page_mapping_basis": "", "source_excerpt": ""}
            try:
                if layer not in LAYERS:
                    raise ValueError("layer is missing or unrecognized")
                relative = source_relative(entry["source"])
                first, last = int(entry["before_first_line"]), int(entry["before_last_line"])
                before_path, current_path = before_sources / relative, root / "sources" / relative
                before_raw, current_raw = before_path.read_bytes(), current_path.read_bytes()
                extent, basis, fragment = exact_current_lines(before_raw, current_raw, first, last)
                entry.update(source=relative, source_mapping_basis=basis, source_excerpt=fragment,
                             before_source_sha256=digest(before_raw), current_source_sha256=digest(current_raw))
                if extent is None:
                    raise ValueError(basis)
                entry["current_first_line"], entry["current_last_line"] = extent
                pages, page_basis = current_physical_pages(root, args.current_build_work, layer, relative, extent, pdfs[layer]["sha256"])
                entry["page_mapping_basis"] = page_basis
                if not pages:
                    raise ValueError(page_basis)
                if any(page < 1 or page > pdfs[layer]["physical_pages"] for page in pages):
                    raise ValueError("SyncTeX supplied a page outside the delivered PDF")
                entry["current_physical_pages"] = pages
                for page in pages:
                    selected[layer].setdefault(page, []).append(identifier)
            except (OSError, ValueError, UnicodeError) as error:
                reason = str(error) if isinstance(error, ValueError) else "required source/build bytes unavailable or unreadable"
                ambiguities.append({"id": identifier, "layer": layer, "reason": reason,
                                    "record": entry["record"], "record_line": entry["record_line"]})
            if not entry["baseline_physical_pages_recorded"]:
                entry["baseline_page_mapping_note"] = "physical baseline page is unrecorded; the next logged label was not treated as a physical page"
            mappings.append(entry)
    output.mkdir(parents=True)
    if args.render:
        render_dir.mkdir(parents=True)
    pages, rendered = [], []
    for layer in LAYERS:
        for page, reasons in sorted(selected[layer].items()):
            row = {"layer": layer, "physical_page": page, "reasons": "; ".join(reasons),
                   "pdf_sha256": pdfs[layer]["sha256"], "render_file": "", "visual_verdict": "not supplied; main reader inspection required"}
            if args.render:
                document_page = documents[layer][page - 1]
                target = render_dir / f"{layer}_p{page:03d}.png"
                pixmap = document_page.get_pixmap(dpi=args.dpi, alpha=False)
                pixmap.save(target)
                row["render_file"] = public_name(target, workspace)
                rendered.append({"file": row["render_file"], "sha256": digest(target.read_bytes()),
                                 "layer": layer, "physical_page": page, "dpi": args.dpi,
                                 "width": pixmap.width, "height": pixmap.height, "view": "full page"})
                if args.detail_bands:
                    rect = document_page.rect
                    for band in range(3):
                        clip = fitz.Rect(rect.x0, max(rect.y0, rect.y0 + rect.height * band / 3 - 8),
                                         rect.x1, min(rect.y1, rect.y0 + rect.height * (band + 1) / 3 + 8))
                        band_target = render_dir / f"{layer}_p{page:03d}_band{band + 1}.png"
                        band_pixmap = document_page.get_pixmap(dpi=args.dpi, clip=clip, alpha=False)
                        band_pixmap.save(band_target)
                        rendered.append({"file": public_name(band_target, workspace), "sha256": digest(band_target.read_bytes()),
                                         "layer": layer, "physical_page": page, "dpi": args.dpi,
                                         "width": band_pixmap.width, "height": band_pixmap.height, "view": f"overlapping PDF band {band + 1}"})
            pages.append(row)
    result = {"utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"), "pdfs": pdfs,
              "overflow_tables": table_records, "overflow_regions_above_10pt": len(mappings),
              "region_mappings": mappings, "ambiguities": ambiguities, "selected_pages": pages, "renders": rendered,
              "spread_rule": "For each current PDF of n physical pages, use the distinct pages 1 + floor(((n-1)*i+4)/8), i=0,...,8.",
              "root_visual_inspection_performed_by_this_helper": False}
    (output / "VISUAL_PLAN.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    write_tsv(output / "PAGE_SELECTION.tsv", pages, ["layer", "physical_page", "reasons", "pdf_sha256", "render_file", "visual_verdict"])
    write_tsv(output / "AMBIGUITIES.tsv", ambiguities, ["id", "layer", "reason", "record", "record_line"])
    lines = ["# Final-PDF visual inspection plan", "", f"Prepared: {result['utc']}.", "",
             f"Selected physical PDF pages: {len(pages)}. Recorded overflow regions above 10 pt: {len(mappings)}. Unresolved current-region mappings: {len(ambiguities)}.", "",
             "Every layer uses its current measured PDF page count. Nine evenly spaced physical-page positions, including the first and last page, supply the deterministic spread. Exactly mapped overflow regions add every current physical page identified by their source ranges and SyncTeX.", "",
             "Baseline physical pages are retained only from explicit recorded SyncTeX fields. Next logged page labels are navigation data and are never promoted to physical page numbers. Exact current-source matching uses unchanged bytes or a unique verbatim context; no TeX or whitespace normalization is used.", "",
             "## Page selection", "", "| Layer | Current physical PDF pages selected |", "|---|---|"]
    for layer in LAYERS:
        lines.append(f"| {layer} | {', '.join(map(str, sorted(selected[layer])))} |")
    lines.extend(["", "## Reader action", "",
                  "Inspect each selected full-page render and the available detail bands. Record the observed outcome in PDF_CHECK.md, naming the layer and physical page. This helper records no visual verdict. Resolve every entry in AMBIGUITIES.tsv before treating the requested overflow-region review as complete.", "",
                  "Full-page rasters remain in disposable working storage outside the deliverable tree. The plan retains their hashes, dimensions, DPI, and relative locators. The compiled edition PDFs remain the deliverables.", ""])
    (output / "VISUAL_PLAN.md").write_text("\n".join(lines))
    for document in documents.values():
        document.close()
    print(json.dumps({"selected_pages": len(pages), "rendered_images": len(rendered),
                      "overflow_regions_above_10pt": len(mappings), "unresolved_mappings": len(ambiguities),
                      "visual_verdicts_assigned": 0}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
