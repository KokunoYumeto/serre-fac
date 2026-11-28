"""Validate FAC deliverables and optionally create a size-limited ZIP.

Validation alone is the default. Supply --output to create an archive. Final
mode requires all 82 page records, completed second readings, reproducible
source changes, required documents and three PDFs. Checkpoint mode accepts an
unfinished page prefix. Its replay gate can be relaxed explicitly. This helper
never edits sources or audit decisions and never uploads or schedules files.
"""
from __future__ import annotations

import argparse
import collections
import csv
import difflib
import hashlib
import io
import json
import os
import re
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

CORRECTION_FIELDS = ["file", "layer", "printed_page", "line", "statement", "old", "new", "evidence", "kind", "confidence"]
EVENT_FIELDS = ["statement_id", "date", "who", "type", "outcome"]
KINDS = {"reading", "misprint of the original", "translation", "typesetting", "structure"}
LAYERS = {"as-printed", "corrected", "English", "build"}
EVENT_TYPES = {"targeted proof check", "independent re-proof", "computation or formal certificate", "used and rechecked in this run", "carried as background without fault found"}
REQUIRED = ["CORRECTIONS.tsv", "CHECK_EVENTS.tsv", "CHECK_RECORD.md", "NOTES.md", "PDF_CHECK.md", "README.md", "progress.log"]
PDFS = [f"pdf/{name}.pdf" for name in ("french-diplomatic", "french-corrected", "english")]
PAGE_MARKER = re.compile(r"^%{5,}.*?scan idx\s+(\d+)\s*\|\s*printed p\. (\d+).*?$", re.M)
PAGE_SCOPE_MARKER = re.compile(r"^%{5,}.*printed p\. (\d+)", re.M)
PAGE_HEADING = re.compile(r"^#{1,6}\s+Printed page\s+(\d+)\s*$", re.M)
EXCLUDED_DIRS = {"input", "inputs", "upload", "uploads", "scan", "scans", "renders", "rendered_pages", "images", "tmp", "temp", "work", ".git", ".venv", ".cache", "__pycache__"}
EXCLUDED_SUFFIXES = {".zip", ".tar", ".tgz", ".gz", ".7z", ".rar", ".pyc", ".pyo", ".aux", ".toc", ".out", ".fls", ".fdb_latexmk", ".synctex", ".dvi", ".bak", ".tmp"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff", ".bmp"}
MAX_ZIP_BYTES = 499_000_000


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def compact_numbers(numbers) -> str:
    values = sorted(set(numbers))
    groups = []
    for value in values:
        if not groups or value != groups[-1][-1] + 1:
            groups.append([value])
        else:
            groups[-1].append(value)
    return ", ".join(str(group[0]) if len(group) == 1 else f"{group[0]}-{group[-1]}" for group in groups) or "none"


def exclusion(rel: str) -> str | None:
    p = PurePosixPath(rel)
    if any(part in {".git", "__pycache__", ".venv", ".cache"} for part in p.parts):
        return "runtime/cache material"
    if p.suffix.lower() in EXCLUDED_SUFFIXES or p.name.startswith(".fac-pack-"):
        return "archive or disposable build material"
    if p.parts[0] != "evidence" and any(part in EXCLUDED_DIRS for part in p.parts[:-1]):
        return "input or disposable working material"
    if p.suffix.lower() in IMAGE_SUFFIXES and p.parts[0] != "evidence":
        return "rendered image outside evidence"
    if p.name == "FAC_Annals_1955_61_197-278.pdf":
        return "supplied scan"
    if p.parts[0] == "sources" and p.suffix.lower() in {".log", ".pdf"}:
        return "source-tree build product"
    if p.name in {".DS_Store", "Thumbs.db", "FILE_LIST.tsv"}:
        return "generated packaging metadata"
    return None


def snapshot(root: Path, report_name: str) -> tuple[dict[str, bytes], list[tuple[str, str]]]:
    files = {}
    omitted = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        if rel == report_name:
            continue
        reason = exclusion(rel)
        if reason:
            omitted.append((rel, reason))
            continue
        before = path.stat()
        data = path.read_bytes()
        after = path.stat()
        if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
            raise RuntimeError(f"file changed during snapshot: {rel}")
        files[rel] = data
    return files, omitted


def text_file(files: dict[str, bytes], name: str) -> str:
    return files.get(name, b"").decode("utf-8-sig")


def parse_tsv(files: dict[str, bytes], name: str, expected: list[str], issue) -> list[dict[str, str]]:
    if name not in files:
        return []
    try:
        reader = csv.DictReader(io.StringIO(text_file(files, name)), delimiter="\t")
        if reader.fieldnames != expected:
            issue("error", f"{name}: column names/order differ from the required schema.")
            return []
        rows = list(reader)
        valid = []
        for number, row in enumerate(rows, 1):
            if None in row or any(value is None for value in row.values()):
                issue("error", f"{name}: row {number} has a missing or extra field.")
            else:
                valid.append(row)
        return valid
    except (UnicodeError, csv.Error) as exc:
        issue("error", f"{name}: parsing failed ({type(exc).__name__}).")
        return []


def validate_rows(corrections, events, final, issue):
    for number, row in enumerate(corrections, 1):
        prefix = f"CORRECTIONS.tsv row {number}"
        if row.get("kind") not in KINDS:
            issue("error", f"{prefix}: unrecognized kind.")
        if row.get("layer") not in LAYERS:
            issue("error", f"{prefix}: unrecognized layer.")
        for key in ("file", "evidence", "confidence"):
            if not row.get(key, "").strip():
                issue("error", f"{prefix}: empty {key}.")
        rel = row.get("file", "")
        if PurePosixPath(rel).is_absolute() or ".." in PurePosixPath(rel).parts or "\\" in rel:
            issue("error", f"{prefix}: unsafe source-file reference.")
        if not re.match(r"^(high|medium|low)(?:\b|;)", row.get("confidence", ""), re.I):
            issue("error", f"{prefix}: confidence does not start with high, medium or low.")
        if final and re.search(r"pending|unreviewed|not yet", row.get("confidence", ""), re.I):
            issue("error", f"{prefix}: second reading remains pending.")
        if row.get("layer") != "build":
            pages = [int(x) for x in re.findall(r"\d+", row.get("printed_page", ""))]
            if not pages or any(page < 197 or page > 278 for page in pages):
                issue("error", f"{prefix}: invalid printed-page locator.")
        if row.get("old") == row.get("new") and not re.search(r"withdraw|revert|no.?op", row.get("confidence", ""), re.I):
            issue("warning", f"{prefix}: old and new are identical.")
    for number, row in enumerate(events, 1):
        prefix = f"CHECK_EVENTS.tsv row {number}"
        event_type = row.get("type", "")
        if event_type not in EVENT_TYPES and not re.match(r"^refuted\s*[,;:]\s*\S", event_type):
            issue("error", f"{prefix}: unrecognized event type or missing refined-statement reference.")
        if any(not row.get(field, "").strip() for field in EVENT_FIELDS):
            issue("error", f"{prefix}: an event field is empty.")


def coverage(files, final, skip, issue):
    if skip:
        return {"progress_pages": [], "record_pages": [], "status": "explicitly skipped for checkpoint"}
    progress = text_file(files, "progress.log")
    record = text_file(files, "CHECK_RECORD.md")
    completed = [int(x) for x in re.findall(r"^page ([0-9]+) done [0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2} UTC$", progress, re.M)]
    sections = list(PAGE_HEADING.finditer(record))
    pages = [int(m[1]) for m in sections]
    expected = list(range(197, 279))
    for label, values in (("progress.log", completed), ("CHECK_RECORD.md", pages)):
        prefix = expected[:len(values)]
        if values != prefix:
            issue("error", f"{label}: page entries are not a unique ordered prefix of 197-278.")
        missing = set(expected) - set(values)
        if final and missing:
            issue("error", f"{label}: missing pages {compact_numbers(missing)}.")
    if completed != pages:
        issue("error" if final else "warning", "Progress and page-record coverage differ.")
    first = progress.splitlines()[0] if progress.splitlines() else ""
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2} UTC", first):
        issue("error", "progress.log: the first line is not a UTC timestamp.")
    for index, match in enumerate(sections):
        section = record[match.end():sections[index + 1].start() if index + 1 < len(sections) else len(record)]
        checks = {
            "as-printed file locator": "french-diplomatic/fac_body.tex" in section,
            "corrected file locator": "french-corrected/fac_body.tex" in section,
            "English file locator": bool(re.search(r"(?:english/|components/).*\.tex", section)),
            "source line locator": bool(re.search(r"\blines?\s+\d+", section)),
            "existing-correction verdict field": "Existing corrected-French" in section,
            "completion time": bool(re.search(r"Completed:.*UTC", section)),
        }
        for label, valid in checks.items():
            if not valid:
                issue("error" if final else "warning", f"Printed page {match[1]}: missing {label}.")
    return {"progress_pages": completed, "record_pages": pages, "status": "complete" if completed == pages == expected else "unfinished ordered page prefix"}


def original_sources(archive: Path, issue) -> dict[str, bytes]:
    with zipfile.ZipFile(archive) as z:
        names = [name for name in z.namelist() if not name.endswith("/")]
        if any(PurePosixPath(name).is_absolute() or ".." in PurePosixPath(name).parts for name in names):
            raise ValueError("source archive contains an unsafe member name")
        original = {"sources/" + name: z.read(name) for name in names}
    manifest = original.get("sources/MANIFEST.tsv", b"").decode("utf-8")
    reader = csv.DictReader(io.StringIO("\n".join(line for line in manifest.splitlines() if not line.startswith("#"))), delimiter="\t")
    for row in reader:
        rel = "sources/" + row["path_in_zip"]
        data = original.get(rel)
        if data is None or len(data) != int(row["bytes"]) or digest(data) != row["sha256"].lower():
            issue("error", f"Source-archive manifest validation failed for {rel}.")
    return original


def page_scope(text: str, locator: str) -> tuple[int, int] | None:
    wanted = [int(x) for x in re.findall(r"\d+", locator)]
    if not wanted:
        return None
    first, last = min(wanted), max(wanted)
    markers = list(PAGE_SCOPE_MARKER.finditer(text))
    selected = [index for index, marker in enumerate(markers) if first <= int(marker[1]) <= last]
    if not selected:
        return None
    start = markers[selected[0]].start()
    final_index = selected[-1] + 1
    end = markers[final_index].start() if final_index < len(markers) else len(text)
    return start, end


def replay_file(original: str, rows: list[tuple[int, dict]], skip_withdrawn: bool):
    state = original
    decisions = []
    problems = []
    for number, row in rows:
        if skip_withdrawn and re.search(r"\bwithdrawn\b", row.get("confidence", ""), re.I):
            decisions.append((number, "withdrawn operation omitted", 0))
            continue
        old, new = row["old"], row["new"]
        if old == new:
            decisions.append((number, "identity operation", 0))
            continue
        if not old:
            if not state:
                state = new
                decisions.append((number, "new file", 1))
            else:
                problems.append((number, "empty old text supplies no insertion anchor"))
            continue
        count = state.count(old)
        if count == 1:
            state = state.replace(old, new, 1)
            decisions.append((number, "unique file occurrence", 1))
            continue
        scope = page_scope(state, row["printed_page"])
        scoped_count = state[scope[0]:scope[1]].count(old) if scope else 0
        if scoped_count:
            start, end = scope
            state = state[:start] + state[start:end].replace(old, new) + state[end:]
            decisions.append((number, "all occurrences in inferred printed-page scope", scoped_count))
        elif count:
            state = state.replace(old, new)
            decisions.append((number, "all file occurrences", count))
        else:
            problems.append((number, "old text absent from sequential replay state"))
    return state, decisions, problems


def replay(original, files, corrections, skip, relaxed, issue):
    if skip:
        return {"status": "explicitly skipped for checkpoint", "matched_files": 0, "row_modes": collections.Counter()}
    grouped = collections.defaultdict(list)
    for number, row in enumerate(corrections, 1):
        grouped[row["file"]].append((number, row))
    all_names = sorted(set(original) | {name for name in files if name.startswith("sources/")} | set(grouped))
    modes = collections.Counter()
    matched = 0
    failed = 0
    severity = "warning" if relaxed else "error"
    for name in all_names:
        if name not in files:
            issue(severity, f"Source replay: missing current file {name}.")
            failed += 1
            continue
        try:
            initial = original.get(name, b"").decode("utf-8")
            current = files[name].decode("utf-8")
        except UnicodeError:
            if original.get(name) != files[name]:
                issue(severity, f"Source replay: changed binary file {name} has no text replay.")
                failed += 1
            else:
                matched += 1
            continue
        alternatives = [replay_file(initial, grouped[name], False)]
        if any(re.search(r"\bwithdrawn\b", row.get("confidence", ""), re.I) for _, row in grouped[name]):
            alternatives.append(replay_file(initial, grouped[name], True))
        valid = next((item for item in alternatives if item[0] == current and not item[2]), None)
        if valid:
            matched += 1
            modes.update(mode for _, mode, _ in valid[1])
        else:
            failed += 1
            state, decisions, problems = alternatives[0]
            for number, reason in problems:
                issue(severity, f"Source replay: row {number} in {name}: {reason}.")
            differences = [op for op in difflib.SequenceMatcher(None, state.splitlines(), current.splitlines(), autojunk=False).get_opcodes() if op[0] != "equal"]
            spans = ", ".join(f"{op[3]+1}-{max(op[4], op[3]+1)}" for op in differences[:6]) or "byte/line-ending difference"
            issue(severity, f"Source replay differs for {name}; current source line spans {spans}; expected SHA-256 {digest(state.encode())}; current SHA-256 {digest(files[name])}.")
    return {"status": "exact match" if failed == 0 else "discrepancies reported", "matched_files": matched, "failed_files": failed, "row_modes": modes}


def leading_comments(text: str) -> str:
    collected = []
    for line in text.splitlines(keepends=True):
        if not line.strip() or line.lstrip().startswith("%"):
            collected.append(line)
        else:
            break
    return "".join(collected)


def protected_header(text: str) -> str:
    header = leading_comments(text)
    if not re.search(r"^%\s*FAC-EN-U[0-9]+", header, re.M):
        return header
    # English component headers combine immutable locator/identity fields with
    # editorial repair classifications. The latter may be revised by the reader;
    # every byte change remains subject to correction-ledger replay. Credits and
    # rights lines are independently preserved below, wherever they occur.
    protected = re.compile(r"^%\s*(?:FAC-EN-U[0-9]+|FAC-SEM-|Semantic entities:|French source:|Source:|Authority:|Controlling authority:|Terminal unit:|\(Chapter|\(no\.|and no\.)")
    result = [line for line in header.splitlines() if protected.match(line)]
    for line in header.splitlines():
        prefix = "% English source-first translation;"
        if line.startswith(prefix):
            result.append(prefix)
    return "\n".join(result)


def preservation(original, files, issue):
    for name, raw in original.items():
        if name not in files:
            issue("error", f"Original source member missing: {name}.")
            continue
        if PurePosixPath(name).name in {"README.md", "README.fr.md"} and raw != files[name]:
            issue("error", f"Protected original README changed: {name}.")
        if not name.endswith(".tex"):
            continue
        old, new = raw.decode("utf-8"), files[name].decode("utf-8")
        if protected_header(old) != protected_header(new):
            issue("error", f"Leading provenance/front-matter comments changed: {name}.")
        for macro in ("label", "hypertarget", "bibitem"):
            pattern = re.compile(r"\\" + macro + r"(?:\[[^\]]*\])?\s*\{([^{}]*)\}")
            if collections.Counter(pattern.findall(old)) != collections.Counter(pattern.findall(new)):
                issue("error", f"Protected {macro} identifier multiset changed: {name}.")
        for pattern, description in ((r"\\author\s*\{[^{}]*\}", "author field"), (r"\\hypersetup\s*\{[\s\S]*?\n\}", "PDF identity metadata")):
            if re.findall(pattern, old) != re.findall(pattern, new):
                issue("error", f"Protected {description} changed: {name}.")
        notice = re.compile(r"^.*(?:Copyright|copyright|RIGHTS_AND_PROVENANCE|Piotr Achinger|Łukasz Krupa|Claude Opus|OpenAI Codex|translated by|translation by|rights reserved|public domain|license|licence).*$", re.M)
        for line, count in collections.Counter(notice.findall(old)).items():
            if new.count(line) < count:
                issue("error", f"A protected credit or rights line changed: {name}.")
        if name.endswith("/fac_body.tex"):
            previous = [(int(m[1]), int(m[2])) for m in PAGE_MARKER.finditer(old)]
            current = [(int(m[1]), int(m[2])) for m in PAGE_MARKER.finditer(new)]
            if current != previous:
                issue("error", f"Scan/page-marker sequence changed: {name}.")


def windows_tsv_views(name, content):
    """Decode string-valued *_json TSV cells for the Windows check only.

    A malformed table or JSON field returns None, selecting the original raw
    text scan. Other fields retain their literal cell contents. Cell locators
    are used because decoded newlines do not have raw text-line coordinates.
    """
    if PurePosixPath(name).suffix.lower() != ".tsv":
        return None
    try:
        reader = csv.reader(io.StringIO(content, newline=""), delimiter="\t", strict=True)
        header = next(reader, None)
        if not header or len(header) != len(set(header)):
            return None
        json_fields = {index for index, field in enumerate(header) if field.endswith("_json")}
        if not json_fields:
            return None
        views = [(f"TSV header field {index + 1}", field)
                 for index, field in enumerate(header) if ":" in field]
        for row_number, row in enumerate(reader, 1):
            if len(row) != len(header):
                return None
            for index, value in enumerate(row):
                if index in json_fields:
                    decoded = json.loads(value)
                    if isinstance(decoded, str):
                        value = decoded
                # Every Windows candidate contains a colon; skip empty views.
                if ":" in value:
                    views.append((f"TSV data row {row_number}, field {index + 1}", value))
        return views
    except (csv.Error, ValueError):
        return None


def windows_json_views(name, content):
    """Return decoded JSON string views for the Windows check only.

    Object pairs stay ordered so duplicate keys cannot hide an earlier value.
    Diagnostics use string ordinals, never potentially private object keys.
    Invalid JSON or any invalid JSONL record selects the literal-file fallback.
    """
    suffix = PurePosixPath(name).suffix.lower()
    if suffix not in {".json", ".jsonl", ".ndjson"}:
        return None

    def invalid_constant(value):
        raise ValueError("non-JSON numeric constant")

    def decode(value):
        return json.loads(value, object_pairs_hook=tuple, parse_constant=invalid_constant)

    try:
        documents = [decode(content)] if suffix == ".json" else [decode(line) for line in content.splitlines() if line.strip()]
        views = []
        ordinal = 0

        def visit(value):
            nonlocal ordinal
            if isinstance(value, str):
                ordinal += 1
                if ":" in value:
                    kind = "JSON" if suffix == ".json" else "JSONL"
                    views.append((f"{kind} string ordinal {ordinal}", value))
            elif isinstance(value, tuple):
                for key, child in value:
                    visit(key)
                    visit(child)
            elif isinstance(value, list):
                for child in value:
                    visit(child)

        for document in documents:
            visit(document)
        return views
    except (ValueError, RecursionError):
        return None


def privacy_scan(files, issue):
    patterns = {
        "absolute local Unix path": re.compile(r"(?<![A-Za-z0-9:])/(?:Users|home|workspace|tmp|mnt|root|private|Volumes|data)/[^\s<>\"'`]*"),
        "absolute system path": re.compile(r"(?<![A-Za-z0-9:])/(?:var|usr|opt|etc)/[^\s<>\"'`]*"),
        "absolute Windows path": re.compile(r"\b[A-Za-z]:[\\/](?:[A-Za-z0-9_. -]+[\\/])+[A-Za-z0-9_.-]+|\b[A-Za-z]:[\\/][A-Za-z0-9_. -]+\.[A-Za-z0-9]{1,12}\b"),
        "file URI": re.compile("file:" + "/" + r"/[^\s<>\"'`]+", re.I),
        "literal email address": re.compile(r"(?<![A-Za-z0-9._%+\-])[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b"),
    }
    findings = 0
    for name, raw in files.items():
        if PurePosixPath(name).suffix.lower() in IMAGE_SUFFIXES:
            continue
        if name.endswith(".pdf"):
            try:
                import fitz
                with fitz.open(stream=raw, filetype="pdf") as document:
                    content = "\n".join(str(value) for value in document.metadata.values()) + "\n" + "\n".join(page.get_text() for page in document)
            except ImportError:
                issue("warning", f"PDF text privacy scan unavailable: {name}.")
                continue
            except Exception as exc:
                issue("error", f"PDF text privacy scan failed for {name} ({type(exc).__name__}).")
                continue
        else:
            if b"\0" in raw:
                continue
            try:
                content = raw.decode("utf-8-sig")
            except UnicodeError:
                issue("warning", f"Non-UTF-8 text requires privacy review: {name}.")
                continue
        urls = [(m.start(), m.end()) for m in re.finditer(r"https?://[^\s<>\"'`]+", content)]
        windows_views = windows_tsv_views(name, content)
        if windows_views is None:
            windows_views = windows_json_views(name, content)
        for kind, pattern in patterns.items():
            views = windows_views if kind == "absolute Windows path" and windows_views is not None else [(None, content)]
            for locator, view in views:
                view_urls = urls if locator is None else [(m.start(), m.end()) for m in re.finditer(r"https?://[^\s<>\"'`]+", view)]
                for match in pattern.finditer(view):
                    # Exact, reader-reviewed TeX functor expression in the
                    # supplied programme search receipt. Retain its bytes.
                    bs = chr(92)
                    functor = bs + "D:" + bs + "Cat_" + bs + "U^{" + bs + "mathrm{coop}}" + bs + "to" + bs + "mathrm{CAT}_" + bs + "V"
                    beginning = match.start() - 1
                    if (kind == "absolute Windows path"
                            and name == "run_20261128/notes_support/programme_search_hits.tsv"
                            and beginning >= 1
                            and view[beginning-1:beginning] == "$"
                            and view[beginning:beginning+len(functor)] == functor
                            and view[beginning+len(functor):beginning+len(functor)+1] == "$"):
                        continue
                    if kind != "literal email address" and any(start <= match.start() < end for start, end in view_urls):
                        continue
                    line = view.count("\n", 0, match.start()) + 1
                    location = f"text line {line}" if locator is None else f"{locator}, value line {line}"
                    findings += 1
                    severity = "warning" if kind == "absolute system path" else "error"
                    issue(severity, f"Privacy candidate: {name}, {location}, {kind}, match hash {digest(match.group().encode())[:12]}.")
    return findings


def render_report(mode, files, corrections, events, coverage_result, replay_result, issues) -> bytes:
    counts = collections.Counter((row.get("layer"), row.get("kind")) for row in corrections)
    errors = sum(level == "error" for level, _ in issues)
    warnings = sum(level == "warning" for level, _ in issues)
    lines = ["# FAC mechanical integrity check", "", f"UTC: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}", "", f"Mode: {mode}. Errors: {errors}. Warnings: {warnings}.", "", "This report validates file inventories, ledger replay, protected identifiers, privacy candidates and coverage markers. Scan decisions and mathematical check events retain their own records.", "", f"- Current selected files: {len(files)}.", f"- Correction rows: {len(corrections)}. Check-event rows: {len(events)}.", f"- Progress pages: {compact_numbers(coverage_result['progress_pages'])}.", f"- Check-record pages: {compact_numbers(coverage_result['record_pages'])}.", f"- Coverage status: {coverage_result['status']}.", f"- Source replay: {replay_result['status']}; {replay_result['matched_files']} files matched.", "", "## Correction counts", "", "| Layer | Kind | Rows |", "|---|---|---:|"]
    lines += [f"| {layer} | {kind} | {number} |" for (layer, kind), number in sorted(counts.items())]
    lines += ["", "## Sequential replay methods", ""]
    lines += [f"- {mode}: {number} rows." for mode, number in sorted(replay_result["row_modes"].items())] or ["No replay operations recorded."]
    lines += ["", "## Findings", ""]
    if issues:
        lines += [f"- **{level.upper()}**: {message}" for level, message in issues]
    else:
        lines += ["All implemented mechanical gates passed."]
    lines += ["", "## Archive policy", "", "Every selected current deliverable is included. No unchanged current deliverable is omitted. Inputs, supplied scans, full rendered page images, earlier archives, bytecode and disposable build products are excluded. Evidence crops remain included. FILE_LIST.tsv identifies the members, their hashes and their archive part. The helper creates archives only when explicitly given an output filename and never overwrites an existing archive."]
    return ("\n".join(lines) + "\n").encode()


def file_list(files, locations, omitted) -> bytes:
    stream = io.StringIO()
    stream.write("# Inventory excludes this self-referential FILE_LIST.tsv; no unchanged current deliverable is omitted.\n")
    writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
    writer.writerow(["path", "bytes", "sha256", "status", "held_in"])
    for name, data in sorted(files.items()):
        writer.writerow([name, len(data), digest(data), "included", locations[name]])
    for name, reason in omitted:
        writer.writerow([name, "", "", "excluded: " + reason, "not a current deliverable"])
    return stream.getvalue().encode()


def temporary_zip(parent, members):
    handle, filename = tempfile.mkstemp(prefix=".fac-pack-", suffix=".tmp", dir=parent)
    os.close(handle)
    path = Path(filename)
    try:
        with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for name, data in members:
                z.writestr(name, data)
        with zipfile.ZipFile(path) as z:
            broken = z.testzip()
            if broken:
                raise ValueError("archive CRC validation failed")
            sizes = {item.filename: item.compress_size + 256 + 2 * len(item.filename.encode()) for item in z.infolist()}
        return path, sizes
    except Exception:
        path.unlink(missing_ok=True)
        raise


def package(files, omitted, output):
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        raise FileExistsError("requested archive already exists; no overwrite performed")
    locations = {name: output.name for name in files}
    members = [("FILE_LIST.tsv", file_list(files, locations, omitted))] + sorted(files.items())
    temporary, sizes = temporary_zip(output.parent, members)
    prepared = []
    try:
        if temporary.stat().st_size < MAX_ZIP_BYTES:
            prepared.append((temporary, output))
        else:
            temporary.unlink()
            groups = [[]]
            used = sizes["FILE_LIST.tsv"] + 65536
            for name in sorted(files):
                size = sizes[name]
                if size + 65536 >= MAX_ZIP_BYTES:
                    raise ValueError("one compressed member exceeds the archive size limit")
                if used + size >= MAX_ZIP_BYTES:
                    groups.append([])
                    used = 65536
                groups[-1].append(name)
                used += size
            destinations = [output.with_name(f"{output.stem}_part{index}.zip") for index in range(1, len(groups) + 1)]
            if any(path.exists() for path in destinations):
                raise FileExistsError("an archive part already exists; no overwrite performed")
            locations = {name: destinations[index].name for index, group in enumerate(groups) for name in group}
            for index, group in enumerate(groups):
                members = [(name, files[name]) for name in group]
                if index == 0:
                    members.insert(0, ("FILE_LIST.tsv", file_list(files, locations, omitted)))
                part, _ = temporary_zip(output.parent, members)
                prepared.append((part, destinations[index]))
                if part.stat().st_size >= MAX_ZIP_BYTES:
                    raise ValueError("archive part failed the size gate")
        for temporary, destination in prepared:
            os.link(temporary, destination)
        return [{"name": destination.name, "bytes": destination.stat().st_size, "sha256": digest(destination.read_bytes())} for _, destination in prepared]
    finally:
        temporary.unlink(missing_ok=True)
        for temporary, _ in prepared:
            temporary.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--source-archive", type=Path, required=True)
    parser.add_argument("--mode", choices=("final", "checkpoint"), default="final")
    parser.add_argument("--output", type=Path, help="omit for validation only")
    parser.add_argument("--report", default="INTEGRITY_CHECK.md", help="relative report filename inside the deliverable root")
    parser.add_argument("--skip-coverage", action="store_true", help="checkpoint only")
    parser.add_argument("--skip-replay", action="store_true", help="checkpoint only")
    parser.add_argument("--allow-replay-discrepancies", action="store_true", help="checkpoint only; report source replay discrepancies as warnings")
    args = parser.parse_args()
    final = args.mode == "final"
    if final and (args.skip_coverage or args.skip_replay or args.allow_replay_discrepancies):
        parser.error("coverage/replay relaxations are available only in checkpoint mode")
    if PurePosixPath(args.report).is_absolute() or ".." in PurePosixPath(args.report).parts:
        parser.error("report must be a safe relative filename")
    root = args.root.resolve()
    issues = []
    issue = lambda level, message: issues.append((level, message))
    files, omitted = snapshot(root, args.report)
    for name in REQUIRED + (PDFS if final else []):
        if name not in files:
            issue("error" if final or name != "README.md" else "warning", f"Required deliverable is absent: {name}.")
    corrections = parse_tsv(files, "CORRECTIONS.tsv", CORRECTION_FIELDS, issue)
    events = parse_tsv(files, "CHECK_EVENTS.tsv", EVENT_FIELDS, issue)
    validate_rows(corrections, events, final, issue)
    coverage_result = coverage(files, final, args.skip_coverage, issue)
    original = original_sources(args.source_archive, issue)
    replay_result = replay(original, files, corrections, args.skip_replay, args.allow_replay_discrepancies, issue)
    preservation(original, files, issue)
    privacy_scan(files, issue)
    report = render_report(args.mode, files, corrections, events, coverage_result, replay_result, issues)
    report_path = root / args.report
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_bytes(report)
    files[args.report] = report
    errors = sum(level == "error" for level, _ in issues)
    archives = []
    if args.output and not errors:
        archives = package(files, omitted, args.output.resolve())
    result = {"mode": args.mode, "errors": errors, "warnings": sum(level == "warning" for level, _ in issues), "completed_pages": len(coverage_result["progress_pages"]), "corrections": len(corrections), "replay": replay_result["status"], "report": args.report, "archives": archives}
    print(json.dumps(result, ensure_ascii=False))
    return int(errors > 0)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, zipfile.BadZipFile, RuntimeError) as exc:
        print(json.dumps({"error": type(exc).__name__, "message": "Integrity or archive operation failed; no source or audit decision was modified."}))
        raise SystemExit(2)
