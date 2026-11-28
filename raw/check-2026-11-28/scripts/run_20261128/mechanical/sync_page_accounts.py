"""Synchronize explicitly completed reader pages into CHECK_RECORD.md.

Only marked continuation page blocks are added/replaced. The remaining bytes
are preserved exactly. Source files, ledgers and reader events are read-only.
The page marker format is shared with the final reporting helper.
"""
from __future__ import annotations

import argparse
import collections
import csv
import fcntl
import hashlib
import io
import json
import os
import re
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

PAGE_HEADING = re.compile(r"^### Printed page (\d+)\s*$", re.M)
PAGE_BLOCK = re.compile(r"^<!-- FAC-CONTINUATION-PAGE-(\d+) BEGIN -->\n.*?^<!-- FAC-CONTINUATION-PAGE-\1 END -->\n\n", re.M | re.S)
SOURCE_MARKER = re.compile(r"^%{5,}[^\n]*printed p\. (\d+)[^\n]*", re.M)
VERDICT = re.compile(r"\b(confirmed|amended|withdrawn|pending|unreviewed|not yet)\b", re.I)
CORE = ("CORRECTIONS.tsv", "run_20261128/PAGE_REVIEW.jsonl", "run_20261128/SECOND_READING.jsonl")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def scopes(value):
    pages = set(map(int, re.findall(r"\d+", value)))
    for match in re.finditer(r"(\d+)\s*[-–]+\s*(\d+)", value):
        first, last = map(int, match.groups())
        pages.update(range(first, last + 1))
    return {page for page in pages if 197 <= page <= 278}


def records(raw):
    if raw and not raw.endswith(b"\n"):
        raise ValueError("reader event file ends in an incomplete line")
    return [dict(json.loads(line), _record_line=number) for number, line in
            enumerate(raw.decode().splitlines(), 1) if line.strip()]


def snapshot(root):
    # Readers may finish a page while an all-completed synchronization begins.
    # Capture a stable set of explicit events, ledger bytes and source context.
    for attempt in range(40):
        names = list(CORE) + ["sources/french-diplomatic/fac_body.tex", "sources/french-corrected/fac_body.tex"]
        names += [path.relative_to(root).as_posix() for path in sorted((root / "sources/english/components").glob("*.tex"))]
        try:
            before = {name: ((root / name).stat().st_size, (root / name).stat().st_mtime_ns) for name in names}
            raw = {name: (root / name).read_bytes() for name in names}
            after = {name: ((root / name).stat().st_size, (root / name).stat().st_mtime_ns) for name in names}
            if before != after or any(len(raw[name]) != before[name][0] for name in names):
                raise ValueError("report inputs changed during capture")
            accounts = records(raw["run_20261128/PAGE_REVIEW.jsonl"])
            events = records(raw["run_20261128/SECOND_READING.jsonl"])
            reader = csv.DictReader(io.StringIO(raw["CORRECTIONS.tsv"].decode()), delimiter="\t", strict=True)
            rows = list(reader)
            if any(None in row or any(value is None for value in row.values()) for row in rows):
                raise ValueError("correction ledger capture has an incomplete row")
            if any(not isinstance(event.get("row"), int) or not 1 <= event["row"] <= len(rows) for event in events):
                raise ValueError("reader event names a row outside the captured ledger")
            if any(account.get("page") not in range(197, 279) for account in accounts):
                raise ValueError("reader account page is outside the edition")
            latest = {}
            for event in events:
                if event.get("verdict") not in {"confirmed", "amended", "withdrawn"}:
                    raise ValueError("reader event has no recognized explicit verdict")
                latest[event["row"]] = event
            return raw, rows, accounts, latest
        except (OSError, ValueError, csv.Error, json.JSONDecodeError):
            if attempt == 39:
                raise
            time.sleep(0.025)


def locators(raw, page):
    result = []
    for layer in ("french-diplomatic", "french-corrected"):
        name = f"sources/{layer}/fac_body.tex"
        text = raw[name].decode()
        markers = list(SOURCE_MARKER.finditer(text))
        selected = next(index for index, match in enumerate(markers) if int(match[1]) == page)
        start = markers[selected].start()
        end = markers[selected + 1].start() if selected + 1 < len(markers) else len(text)
        first = text.count("\n", 0, start) + 1
        last = first + len(text[start:end].splitlines()) - 1
        result.append((name, first, last, "current printed-page marker block"))
    for name in sorted(raw):
        if not name.startswith("sources/english/components/"):
            continue
        text = raw[name].decode()
        header = []
        for line in text.splitlines():
            if not line.strip() or line.lstrip().startswith("%"):
                header.append(line)
            else:
                break
        match = re.search(r"printed\s+pp?\.\s*(\d+)(?:\s*[-–]+\s*(\d+))?", "\n".join(header))
        if match:
            first, last = int(match[1]), int(match[2] or match[1])
            if first <= page <= last:
                result.append((name, 1, len(text.splitlines()), f"whole-component context; header locates printed pages {first}-{last}"))
    return result


def latest_status(row, event):
    if event is not None:
        return event["verdict"]
    matches = list(VERDICT.finditer(row["confidence"]))
    if not matches:
        return "unrecorded"
    value = matches[-1][1].lower()
    return "pending" if value in {"pending", "unreviewed", "not yet"} else value


def render(page, raw, rows, accounts, latest, timestamp):
    selected = [account for account in accounts if account["page"] == page]
    if not selected:
        raise ValueError("no explicit completed-page account was supplied")
    page_rows = [(number, row) for number, row in enumerate(rows, 1) if page in scopes(row["printed_page"])]
    counts = collections.Counter((row["layer"], row["kind"]) for _, row in page_rows)
    lines = [f"<!-- FAC-CONTINUATION-PAGE-{page} BEGIN -->", "#### Continuation records: FAC-20261128", "",
             f"Mechanical record synchronization: {timestamp}. Reader times are retained below.", "",
             "Current source locators:", ""]
    for name, first, last, basis in locators(raw, page):
        lines.append(f"- `{name}`, lines {first}-{last}: {basis}.")
    lines.extend(["", "The English ranges identify component context. Explicit reader findings below retain the page's stated comparison extent.", "",
                  "Current correction rows assigned to this printed page:", "",
                  "| Layer | Kind | Rows |", "|---|---|---:|"])
    if counts:
        lines.extend(f"| {layer} | {kind} | {count} |" for (layer, kind), count in sorted(counts.items()))
    else:
        lines.append("| No assigned ledger rows | | 0 |")
    lines.extend(["", "Counts include retained historical and withdrawn operations. They reproduce the current ledger's declared page scopes.", "",
                  "Reader page accounts (supplied wording and times):", ""])
    for account in selected:
        lines.extend([f"- {account.get('utc', '')}; {account.get('reader', '')}; PAGE_REVIEW.jsonl line {account['_record_line']}.", "",
                      account.get("findings", ""), "",
                      "Explicitly listed reviewed rows: " + (", ".join(map(str, account.get("reviewed_rows", []))) or "none") + ".", ""])
        extra = {key: value for key, value in account.items() if key not in {"page", "findings", "utc", "reader", "reviewed_rows", "_record_line"}}
        if extra:
            lines.extend(["Additional reader-supplied fields:", "", "```json", json.dumps(extra, ensure_ascii=False, indent=2), "```", ""])
    lines.extend(["Latest explicit row-verdict references:", "",
                  "| Row | Layer | Verdict | Explicit event ID | SECOND_READING line | Event UTC |", "|---:|---|---|---|---:|---|"])
    for number, row in page_rows:
        event = latest.get(number)
        status = latest_status(row, event)
        if event is None:
            lines.append(f"| {number} | {row['layer']} | {status} | earlier confidence record | | |")
        else:
            lines.append(f"| {number} | {row['layer']} | {status} | {event.get('id', '')} | {event['_record_line']} | {event.get('utc', '')} |")
    if not page_rows:
        lines.append("| | | No assigned ledger row | | | |")
    lines.extend(["", "The last explicit continuation event is used for each row. Earlier events remain in SECOND_READING.jsonl; rows without a continuation event retain their last explicit confidence status. This synchronization assigns no reading or mathematical verdict.", "",
                  f"<!-- FAC-CONTINUATION-PAGE-{page} END -->", "", ""])
    return "\n".join(lines)


def rebuild(original, blocks):
    existing = {int(match[1]): match[0] for match in PAGE_BLOCK.finditer(original)}
    existing.update(blocks)
    historical = PAGE_BLOCK.sub("", original)
    matches = list(PAGE_HEADING.finditer(historical))
    pages = [int(match[1]) for match in matches]
    if pages != list(range(197, 279)):
        raise ValueError("CHECK_RECORD lacks the 82 ordered original page sections")
    if any(page not in pages for page in existing):
        raise ValueError("continuation block names an absent page section")
    parts = [historical[:matches[0].start()]]
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(historical)
        parts.append(historical[match.start():end])
        parts.append(existing.get(int(match[1]), ""))
    updated = "".join(parts)
    if PAGE_BLOCK.sub("", updated) != historical:
        raise ValueError("historical page-account bytes were not preserved")
    return updated, historical


def synchronize(root, page=None):
    root = Path(root).resolve()
    lock_path = root.parent / "work/fac_page_record.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+b") as lock:
        deadline = time.monotonic() + 30
        while True:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise RuntimeError("page-record synchronization lock timed out")
                time.sleep(0.05)
        raw, rows, accounts, latest = snapshot(root)
        completed = sorted({account["page"] for account in accounts})
        targets = completed if page is None else [int(page)]
        if any(target not in completed for target in targets):
            raise ValueError("requested page has no completed reader account")
        record = root / "CHECK_RECORD.md"
        before = record.read_bytes()
        timestamp = utc()
        blocks = {target: render(target, raw, rows, accounts, latest, timestamp) for target in targets}
        updated, historical = rebuild(before.decode(), blocks)
        after = updated.encode()
        if record.read_bytes() != before:
            raise RuntimeError("CHECK_RECORD changed outside the synchronization lock")
        if after != before:
            descriptor, temporary_name = tempfile.mkstemp(prefix="CHECK_RECORD.sync.", suffix=".tmp", dir=root)
            temporary = Path(temporary_name)
            try:
                with os.fdopen(descriptor, "wb") as stream:
                    stream.write(after)
                    stream.flush()
                    os.fsync(stream.fileno())
                if record.read_bytes() != before:
                    raise RuntimeError("CHECK_RECORD changed before atomic replacement")
                os.replace(temporary, record)
            finally:
                temporary.unlink(missing_ok=True)
        if PAGE_BLOCK.sub("", record.read_bytes().decode()).encode() != historical.encode():
            raise ValueError("post-write historical byte verification failed")
        receipt = {"utc": timestamp, "pages_synchronized": targets, "completed_pages_in_capture": completed,
                   "before_sha256": digest(before), "after_sha256": digest(after),
                   "historical_bytes_sha256": digest(historical.encode()), "historical_bytes_preserved": True,
                   "correction_rows_captured": len(rows), "page_account_entries_captured": len(accounts),
                   "input_hashes": {name: digest(value) for name, value in raw.items()}}
        receipt_path = root / "run_20261128/mechanical/PAGE_SYNC_EVENTS.jsonl"
        receipt_path.parent.mkdir(parents=True, exist_ok=True)
        with receipt_path.open("a") as stream:
            stream.write(json.dumps(receipt, ensure_ascii=False) + "\n")
        fcntl.flock(lock, fcntl.LOCK_UN)
    return {"pages_synchronized": targets, "historical_bytes_preserved": True,
            "correction_rows_captured": len(rows), "check_record_sha256": digest(after)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--page", type=int)
    args = parser.parse_args()
    print(json.dumps(synchronize(args.root, args.page)))


if __name__ == "__main__":
    main()
