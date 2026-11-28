"""Build the three FAC layers in an isolated copy and retain sanitized records.

Run from the deliverable root, for example:
    python scripts/build_layers.py --sources sources --work tmp/build-final \
        --records build_records/final --pdf-dir pdf
The source trees are never modified by this script.  Page comparisons are a
separate manual task; successful compilation does not certify their readings.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import csv
import gzip
import json
import os
import re
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from tex_runtime import private_tex_environment

LAYERS = {
    "french-diplomatic": "fac.tex",
    "french-corrected": "fac.tex",
    "english": "Serre_FAC_English_complete_reference_v2.tex",
}
OVERFULL = re.compile(r"Overfull \\([hv]box) \(([0-9.]+)pt too (wide|high)\)([^\n]*)")


def sanitize(text: str, roots: list[Path]) -> str:
    """Remove machine-specific paths and email addresses from delivered logs."""
    for root in sorted(roots, key=lambda p: len(str(p)), reverse=True):
        text = text.replace(str(root.resolve()), "<local>")
    text = re.sub(r"(?<![A-Za-z0-9:])/(?:usr|opt|home|workspace|tmp|root|var|etc)/[^\s()<>]*", "<local>", text)
    text = re.sub(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}", "<email>", text)
    return text


def sync_mapping(path: Path) -> tuple[dict[int, str], dict[tuple[int, int], set[int]]]:
    """Read SyncTeX source tags and physical PDF page locations."""
    tags: dict[int, str] = {}
    pages: dict[tuple[int, int], set[int]] = {}
    if not path.exists():
        return tags, pages
    with gzip.open(path, "rt", errors="replace") as stream:
        page = 0
        for line in stream:
            m = re.match(r"Input:(\d+):(.+)", line)
            if m:
                tags[int(m[1])] = m[2].replace("\\", "/")
                continue
            m = re.match(r"\{(\d+)", line)
            if m:
                page = int(m[1])
                continue
            m = re.match(r"[\[\(hvkxgr$](\d+),(\d+):", line)
            if m and page:
                pages.setdefault((int(m[1]), int(m[2])), set()).add(page)
    return tags, pages


def overfull_rows(log: str, layer: str, tags: dict[int, str], sync: dict[tuple[int, int], set[int]]) -> list[dict]:
    rows = []
    for match in OVERFULL.finditer(log):
        prefix = log[:match.start()]
        components = re.findall(r"\(\./(components/[^\s()]+\.tex)", prefix)
        filename = components[-1] if layer == "english" and components else ("fac_body.tex" if layer.startswith("french") else LAYERS[layer])
        tail = match[4]
        line_match = re.search(r"(?:at lines|at line) (\d+)(?:--(\d+))?", tail)
        first = int(line_match[1]) if line_match else None
        last = int(line_match[2] or first) if line_match else None
        candidates: set[int] = set()
        matching_tags = [tag for tag, name in tags.items() if name.endswith("/" + filename) or name == filename or name == "./" + filename]
        if first is not None:
            for (tag, line), physical_pages in sync.items():
                if tag in matching_tags and first <= line <= last:
                    candidates.update(physical_pages)
        shipout = re.search(r"\[(\d+)(?:\{|\]|\s)", log[match.end():])
        rows.append({
            "layer": layer,
            "source": f"{layer}/{filename}",
            "first_line": first or "",
            "last_line": last or "",
            "box": match[1],
            "excess_pt": match[2],
            "dimension": match[3],
            "pdf_pages_synctex": ",".join(map(str, sorted(candidates))),
            "next_logged_page_label": shipout[1] if shipout else "",
            "warning": match[0],
        })
    return rows


def warning_messages(log: str) -> list[str]:
    messages = []
    lines = log.splitlines()
    for index, line in enumerate(lines):
        if "Warning:" not in line and not line.startswith(("Overfull ", "Underfull ", "Missing character:")):
            continue
        parts = [line]
        if "Warning:" in line:
            following = index + 1
            while following < len(lines) and lines[following].startswith("(") and ") " in lines[following]:
                parts.append(lines[following])
                following += 1
        messages.append(" ".join(part.strip() for part in parts))
    return messages


def build_one(layer: str, entry: str, source_copy: Path, work: Path, records: Path, pdf_dir: Path | None, roots: list[Path], env: dict[str, str]) -> dict:
    cwd = source_copy / layer
    output = work / "compiled" / layer
    output.mkdir(parents=True, exist_ok=True)
    runs = []
    for pass_number in range(1, 4):
        command = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", "-recorder", "-synctex=1", f"-output-directory={output.resolve()}", entry]
        result = subprocess.run(command, cwd=cwd, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        log_path = output / (Path(entry).stem + ".log")
        log = log_path.read_text(errors="replace") if log_path.exists() else result.stdout
        clean_log = sanitize(log, roots)
        (records / f"{layer}.pass{pass_number}.log").write_text(clean_log)
        (records / f"{layer}.pass{pass_number}.console.txt").write_text(sanitize(result.stdout, roots))
        errors = [line for line in clean_log.splitlines() if line.startswith("!") or re.match(r".*\.tex:\d+: ", line) or "I can't find" in line or "Fatal error" in line]
        warnings = warning_messages(clean_log)
        runs.append({"pass": pass_number, "returncode": result.returncode, "errors": errors, "warnings": warnings})
    stem = Path(entry).stem
    tags, sync = sync_mapping(output / (stem + ".synctex.gz"))
    overflow = overfull_rows(log, layer, tags, sync)
    pdf = output / (stem + ".pdf")
    count = None
    if pdf.exists():
        info = subprocess.run(["pdfinfo", str(pdf)], text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        m = re.search(r"^Pages:\s+(\d+)", info.stdout, re.MULTILINE)
        count = int(m[1]) if m else None
        if pdf_dir is not None:
            pdf_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(pdf, pdf_dir / f"{layer}.pdf")
    return {
        "layer": layer,
        "entrypoint": f"sources/{layer}/{entry}",
        "command": f"cd sources/{layer}; pdflatex -interaction=nonstopmode -halt-on-error -file-line-error {entry}  # repeated three times",
        "passes": runs,
        "pdf_pages": count,
        "overfull": overflow,
        "overfull_count": len(overflow),
        "overfull_above_2pt": sum(float(row["excess_pt"]) > 2 for row in overflow),
        "overfull_above_10pt": sum(float(row["excess_pt"]) > 10 for row in overflow),
        "max_overfull_pt": max((float(row["excess_pt"]) for row in overflow), default=0.0),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", type=Path, default=Path("sources"))
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--records", type=Path, required=True)
    parser.add_argument("--pdf-dir", type=Path)
    parser.add_argument("--texmf", type=Path, help="optional repaired private TeX tree")
    args = parser.parse_args()
    for tool in ("pdflatex", "pdfinfo"):
        if shutil.which(tool) is None:
            parser.error(f"required tool is unavailable: {tool}")
    source_copy = args.work / "sources"
    source_copy.mkdir(parents=True, exist_ok=True)
    shutil.copytree(args.sources, source_copy, dirs_exist_ok=True)
    args.records.mkdir(parents=True, exist_ok=True)
    roots = [args.sources, args.work, Path.cwd()]
    env = private_tex_environment(args.texmf)
    if args.texmf is not None:
        roots.append(args.texmf)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        futures = [pool.submit(build_one, layer, entry, source_copy, args.work, args.records, args.pdf_dir, roots, env) for layer, entry in LAYERS.items()]
        results = [future.result() for future in futures]
    version = subprocess.run(["pdflatex", "--version"], text=True, stdout=subprocess.PIPE).stdout.splitlines()[0]
    report = {"utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"), "compiler": version, "layers": results}
    (args.records / "summary.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    columns = ["layer", "source", "first_line", "last_line", "box", "excess_pt", "dimension", "pdf_pages_synctex", "next_logged_page_label", "warning"]
    with (args.records / "overfull.tsv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, delimiter="\t")
        writer.writeheader()
        for result in results:
            writer.writerows(result["overfull"])
    lines = ["# Three-pass build record", "", f"UTC: {report['utc']}", "", f"Compiler: `{version}`", "", "The builds use an isolated source copy. The delivered sources are untouched.", "Source lines come from the log; physical PDF pages come from SyncTeX when available.", "The next logged page label is also retained as a locator, without asserting that it is the physical page.", "", "| Layer | Pass return codes | PDF pages | Overfull boxes | Above 2 pt | Above 10 pt | Maximum (pt) |", "|---|---|---:|---:|---:|---:|---:|"]
    for result in results:
        codes = ", ".join(str(run["returncode"]) for run in result["passes"])
        lines.append(f"| {result['layer']} | {codes} | {result['pdf_pages']} | {result['overfull_count']} | {result['overfull_above_2pt']} | {result['overfull_above_10pt']} | {result['max_overfull_pt']} |")
    for result in results:
        lines += ["", f"## {result['layer']}", "", "```sh", result["command"], "```", "", "Final-pass warnings:", ""]
        lines += ["- `" + warning.replace("`", "'") + "`" for warning in result["passes"][-1]["warnings"]] or ["None."]
        lines += ["", "Final-pass errors:", ""]
        lines += ["- `" + error.replace("`", "'") + "`" for error in result["passes"][-1]["errors"]] or ["None."]
    (args.records / "BUILD_REPORT.md").write_text("\n".join(lines) + "\n")
    for result in results:
        print(json.dumps({key: value for key, value in result.items() if key not in ("passes", "overfull")}, ensure_ascii=False))
    return int(any(run["returncode"] for result in results for run in result["passes"]))


if __name__ == "__main__":
    raise SystemExit(main())
