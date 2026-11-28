"""Check every one of the nine retained build logs against the 2 pt limit.

This reads existing build outputs only. It does not compile, alter source
text, supply PDF-image verdicts, or classify editorial corrections.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

LAYERS = ("french-diplomatic", "french-corrected", "english")
BOX = re.compile(r"Overfull \\([hv]box) \(([0-9.]+)pt too (wide|high)\)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--records", type=Path, required=True)
    parser.add_argument("--pdf-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    summary = json.loads((args.records / "summary.json").read_text())
    per_layer = {row["layer"]: row for row in summary["layers"]}
    errors, rows = [], []
    for layer in LAYERS:
        passes = {row["pass"]: row for row in per_layer.get(layer, {}).get("passes", [])}
        for pass_number in range(1, 4):
            name = f"{layer}.pass{pass_number}.log"
            log_path = args.records / name
            if not log_path.is_file():
                errors.append(name + ": missing log")
                continue
            raw = log_path.read_bytes()
            log = raw.decode("utf-8", errors="replace")
            boxes = [float(match[2]) for match in BOX.finditer(log)]
            recorded = passes.get(pass_number)
            if recorded is None or recorded.get("returncode") != 0:
                errors.append(name + ": missing successful compiler return code")
            if recorded is not None and recorded.get("errors"):
                errors.append(name + ": compiler errors recorded")
            if any(value > 2 for value in boxes):
                errors.append(name + ": overfull box exceeds 2 pt")
            missing = sum(line.startswith("Missing character:") for line in log.splitlines())
            if missing:
                errors.append(name + ": missing-character messages")
            undefined = bool(re.search(r"(?:There were undefined references|Citation .+ undefined|Reference .+ undefined)", log))
            if pass_number == 3 and undefined:
                errors.append(name + ": final-pass undefined reference/citation")
            rows.append({
                "log": name, "sha256": hashlib.sha256(raw).hexdigest(),
                "returncode": None if recorded is None else recorded.get("returncode"),
                "overfull_count": len(boxes), "max_overfull_pt": max(boxes, default=0.0),
                "overfull_above_2pt": sum(value > 2 for value in boxes),
                "overfull_above_10pt": sum(value > 10 for value in boxes),
                "missing_character_messages": missing,
                "undefined_reference_or_citation": undefined,
            })
        if not (args.pdf_dir / f"{layer}.pdf").is_file():
            errors.append(layer + ": missing PDF")
        if not per_layer.get(layer, {}).get("pdf_pages"):
            errors.append(layer + ": no PDF page count")
    result = {
        "utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "scope": "All nine build logs; image reading remains separately recorded by the main reader.",
        "logs": rows, "errors": errors, "passed": not errors,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"passed": result["passed"], "checked_logs": len(rows), "errors": errors}))
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
