"""Capture an exhaustive lexical inventory for later omitted-proof review.

No proof or page verdict is assigned. Every occurrence of every declared rule
in the current corrected French body is retained with its exact source block,
adjacent context, locators and hashes. A source block is a maximal sequence of
nonblank source lines. Printed-page markers are locators, not block content.
"""
from __future__ import annotations

import argparse
import bisect
import collections
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path


PAGE = re.compile(r"^%{5,}.*printed p\. (\d+)")
CHAPTER = re.compile(r"\\textsc\{Chapitre(?:\s+([IVX]+)\.|\}\s*([IVX]+)\.)")
DIVISION = re.compile(r"\\(?:textbf|textit|textsc)\{(?:§|\\S)\s*(\d+)\.")
SECTION = re.compile(r"^\s*\\textbf\{(\d+)\.")

# Rules are applied to untouched Unicode source, case-insensitively. The two
# tiers are search scopes, not semantic confidence or proof-omission verdicts.
RULES = [
    ("reader_or_exercise", "core", r"\b(?:lecteur\w*|exercice\w*|laiss\w*)"),
    ("omission_words", "core", r"\b(?:omet\w*|omett\w*|omis\w*|omission\w*)"),
    ("without_proof_phrase", "core", r"\bsans\b[^.\n]{0,100}\b(?:démonstr\w*|preuve\w*|détail\w*)"),
    ("proof_vocabulary", "core", r"\b(?:démontr\w*|démonstr\w*|prouv\w*|preuve\w*)"),
    ("ease", "core", r"\b(?:facil\w*|aisé\w*)"),
    ("immediacy", "core", r"\bimmédiat\w*"),
    ("evidence_or_triviality", "core", r"\b(?:évid\w*|clair\w*|trivial\w*)"),
    ("known_or_standard", "core", r"\b(?:connu\w*|conna[îi]t\w*|connaiss\w*|classiqu\w*|standard\w*|habituel\w*|usuel\w*)"),
    ("future_or_deferred", "core", r"\b(?:verra\w*|verron\w*|reviendr\w*|ultérieur\w*|plus\s+loin|plus\s+tard|ci[- ]dessous)\b"),
    ("admission_or_reference", "core", r"\b(?:admet\w*|admett\w*|admis\w*|renvoy\w*|renvoi\w*|report\w*)"),
    ("verification", "broad", r"\b(?:vérif\w*|constat\w*|contrôl\w*)"),
    ("showing_or_establishing", "broad", r"\b(?:montr\w*|établ\w*)"),
    ("recall_or_seen", "broad", r"\b(?:rappel\w*|on\s+sait|nous\s+savons|on\s+a\s+vu|nous\s+avons\s+vu|nous\s+venons\s+de\s+voir)\b"),
    ("parallel_argument", "broad", r"\b(?:raisonnement\w*|analogu\w*|analogi\w*|identiqu\w*|semblable\w*|pareil\w*|même\s+(?:façon|manière|méthode))\b"),
    ("sufficiency_or_consequence", "broad", r"\b(?:suffi\w*|résult\w*|conséquen\w*|découl\w*|dédui\w*|déduc\w*)"),
    ("simple_or_direct", "broad", r"\b(?:simple\w*|directement|routine|élémentaire\w*)\b"),
    ("similar_procedure", "broad", r"\b(?:procéd\w*|procèd\w*|procéder\w*|répét\w*|répèt\w*|se\s+ramène|se\s+réduit)\b"),
    ("details_or_indication", "broad", r"\b(?:détail\w*|indiqu\w*|indication\w*|esquiss\w*|abrég\w*|saut\w*)"),
    ("seeing", "broad", r"\b(?:voit|voyons|voir)\b"),
    ("brevity_or_omission", "broad", r"\b(?:born\w*|contenter\w*|dispens\w*|inutile\w*|insist\w*|développ\w*|expos\w*)"),
    ("effortless", "core", r"\b(?:sans\s+peine|sans\s+difficulté|va\s+de\s+soi)\b"),
    ("cross_reference", "broad", r"\bcf\."),
]


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def write_tsv(path, rows, fields):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def macro_at(line, start):
    """Return exact first braced macro, including nested braces."""
    opening = line.index("{", start)
    depth = 1
    for index in range(opening + 1, len(line)):
        if line[index] in "{}" and (index == 0 or line[index - 1] != "\\"):
            depth += 1 if line[index] == "{" else -1
            if depth == 0:
                return line[start:index + 1]
    return line[start:]


def capture(raw):
    text = raw.decode("utf-8")
    lines = text.splitlines(keepends=True)
    char_starts, byte_starts = [0], [0]
    for line in lines:
        char_starts.append(char_starts[-1] + len(line))
        byte_starts.append(byte_starts[-1] + len(line.encode("utf-8")))
    page = chapter = division = section = None
    chapter_heading = division_heading = section_heading = None
    page_numbers, sections, line_states = [], [], []
    for index, line in enumerate(lines):
        if found := PAGE.match(line):
            page = int(found[1])
            page_numbers.append(page)
        if found := CHAPTER.search(line):
            chapter = found[1] or found[2]
            chapter_heading = {"line": index + 1, "tex": macro_at(line, found.start())}
            division = section = None
            division_heading = section_heading = None
        if found := DIVISION.search(line):
            division = int(found[1])
            division_heading = {"line": index + 1, "tex": macro_at(line, found.start())}
            section = None
            section_heading = None
        if found := SECTION.match(line):
            section = int(found[1])
            section_heading = {"line": index + 1, "tex": macro_at(line, line.index("\\textbf"))}
            sections.append(section)
        line_states.append({"printed_page": page, "chapter": chapter,
                            "division": division, "section": section,
                            "chapter_heading": chapter_heading,
                            "division_heading": division_heading,
                            "section_heading": section_heading})
    if page_numbers != list(range(197, 279)):
        raise ValueError("printed-page markers are not the exact ordered 197-278 sequence")
    if sections != list(range(1, 82)):
        raise ValueError("numbered-section markers are not the exact ordered 1-81 sequence")
    blocks, start = [], None
    for index in range(len(lines) + 1):
        boundary = index == len(lines) or not lines[index].strip() or PAGE.match(lines[index])
        if boundary and start is not None:
            body = "".join(lines[start:index])
            block = {"paragraph_id": f"FR-PAR-{len(blocks) + 1:04d}",
                     "source_first_line": start + 1, "source_last_line": index,
                     "source_first_byte": byte_starts[start], "source_end_byte_exclusive": byte_starts[index],
                     "source_first_character": char_starts[start],
                     "printed_pages": sorted({line_states[i]["printed_page"] for i in range(start, index)
                                              if line_states[i]["printed_page"] is not None}),
                     "section_locator": line_states[start], "paragraph_tex": body,
                     "paragraph_sha256": digest(body.encode("utf-8")), "matches": []}
            if raw[byte_starts[start]:byte_starts[index]] != body.encode("utf-8"):
                raise ValueError("paragraph byte range failed exact replay")
            blocks.append(block)
            start = None
        if index < len(lines) and not boundary and start is None:
            start = index
    global_matches = []
    for rule_id, tier, pattern in RULES:
        for match in re.finditer(pattern, text, re.IGNORECASE):
            first_line = bisect.bisect_right(char_starts, match.start()) - 1
            last_line = bisect.bisect_right(char_starts, match.end() - 1) - 1
            candidates = [block for block in blocks
                          if block["source_first_line"] <= first_line + 1 <= block["source_last_line"]]
            if len(candidates) != 1:
                raise ValueError("keyword occurrence has no unique paragraph block")
            block = candidates[0]
            record = {"rule_id": rule_id, "tier": tier, "exact_match": match[0],
                      "source_line": first_line + 1, "source_last_line": last_line + 1,
                      "source_column_unicode": match.start() - char_starts[first_line] + 1,
                      "source_first_byte": len(text[:match.start()].encode("utf-8")),
                      "source_end_byte_exclusive": len(text[:match.end()].encode("utf-8")),
                      "printed_page": line_states[first_line]["printed_page"],
                      "section": line_states[first_line]["section"],
                      "paragraph_id": block["paragraph_id"]}
            if last_line + 1 > block["source_last_line"]:
                # Cross-block phrase matches are retained as such, not silently
                # assigned to a reconstituted or edited paragraph.
                record["crosses_source_block_boundary"] = True
            if raw[record["source_first_byte"]:record["source_end_byte_exclusive"]] != match[0].encode("utf-8"):
                raise ValueError("matched-string byte range failed exact replay")
            block["matches"].append(record)
            global_matches.append(record)
    selected = []
    for index, block in enumerate(blocks):
        block["matches"].sort(key=lambda item: (item["source_first_byte"], item["rule_id"]))
        if not block["matches"]:
            continue
        first = blocks[max(0, index - 1)]["source_first_line"] - 1
        last = blocks[min(len(blocks) - 1, index + 1)]["source_last_line"]
        cross_end = max(item["source_last_line"] for item in block["matches"])
        last = max(last, cross_end)
        context = "".join(lines[first:last])
        block.update({"candidate_id": f"FR-PROOF-CANDIDATE-{len(selected) + 1:03d}",
                      "rule_ids": sorted({item["rule_id"] for item in block["matches"]}),
                      "tiers": sorted({item["tier"] for item in block["matches"]}),
                      "context_first_line": first + 1, "context_last_line": last,
                      "context_first_byte": byte_starts[first], "context_end_byte_exclusive": byte_starts[last],
                      "context_tex": context, "context_sha256": digest(context.encode("utf-8"))})
        if raw[byte_starts[first]:byte_starts[last]] != context.encode("utf-8"):
            raise ValueError("context byte range failed exact replay")
        selected.append(block)
    global_matches.sort(key=lambda item: (item["source_first_byte"], item["rule_id"]))
    return blocks, selected, global_matches, len(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_root = Path(__file__).resolve().parents[3]
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--inventory", type=Path)
    parser.add_argument("--page", type=int)
    parser.add_argument("--core-only", action="store_true")
    args = parser.parse_args()
    if args.inventory:
        data = json.loads(args.inventory.read_text(encoding="utf-8"))
        for item in data["candidates"]:
            if args.page is not None and args.page not in item["printed_pages"]:
                continue
            if args.core_only and "core" not in item["tiers"]:
                continue
            print(item["candidate_id"], "page", item["printed_pages"], "section", item["section_locator"]["section"])
            print(item["paragraph_tex"], end="\n")
        return 0
    if args.output is None or args.output.exists():
        parser.error("capture requires a fresh --output directory")
    relative = "sources/french-corrected/fac_body.tex"
    path = args.root / relative
    raw = path.read_bytes()
    blocks, selected, matches, line_count = capture(raw)
    utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    if path.read_bytes() != raw:
        raise ValueError("corrected French source changed during capture; no output written")
    rule_counts = collections.Counter(item["rule_id"] for item in matches)
    result = {"utc": utc, "source": relative, "source_bytes": len(raw),
              "source_sha256": digest(raw), "source_lines": line_count,
              "printed_pages_verified": list(range(197, 279)),
              "numbered_sections_verified": list(range(1, 82)),
              "block_definition": "Maximal nonblank source-line run; printed-page marker lines are separate locators. No printed-paragraph reconstruction or text normalization.",
              "context_definition": "Exact source span from the preceding through following source block, retaining every intervening blank line and page marker; extended through any cross-block phrase match.",
              "scope": "Exhaustive occurrence inventory for the declared lexical rules; candidate membership is not a proof-omission, scan, mathematical or editorial verdict.",
              "rule_flags": "re.IGNORECASE on unchanged Unicode source",
              "rules": [{"rule_id": name, "tier": tier, "regex": pattern, "occurrences": rule_counts[name]}
                        for name, tier, pattern in RULES],
              "source_blocks": len(blocks), "candidate_blocks": len(selected),
              "core_candidate_blocks": sum("core" in item["tiers"] for item in selected),
              "matched_occurrences": len(matches), "candidates": selected}
    args.output.mkdir(parents=True)
    (args.output / "inventory.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    block_rows = [{"paragraph_id": item["paragraph_id"], "printed_pages": ";".join(map(str, item["printed_pages"])),
                   "chapter": item["section_locator"]["chapter"], "division": item["section_locator"]["division"],
                   "section": item["section_locator"]["section"], "first_line": item["source_first_line"],
                   "last_line": item["source_last_line"], "first_byte": item["source_first_byte"],
                   "end_byte_exclusive": item["source_end_byte_exclusive"], "sha256": item["paragraph_sha256"],
                   "candidate_id": item.get("candidate_id", ""),
                   "rule_ids": ";".join(item.get("rule_ids", [])), "occurrences": len(item["matches"])} for item in blocks]
    write_tsv(args.output / "paragraph_index.tsv", block_rows, list(block_rows[0]))
    match_fields = ["rule_id", "tier", "exact_match", "source_line", "source_last_line", "source_column_unicode", "source_first_byte", "source_end_byte_exclusive", "printed_page", "section", "paragraph_id", "crosses_source_block_boundary"]
    write_tsv(args.output / "matches.tsv", matches, match_fields)
    page_rows = [{"printed_page": page,
                  "source_blocks": sum(page in item["printed_pages"] for item in blocks),
                  "candidate_blocks": sum(page in item["printed_pages"] for item in selected),
                  "core_candidate_blocks": sum(page in item["printed_pages"] and "core" in item["tiers"] for item in selected),
                  "occurrences": sum(item["printed_page"] == page for item in matches)} for page in range(197, 279)]
    write_tsv(args.output / "pages.tsv", page_rows, list(page_rows[0]))
    intro = ["# French proof-omission and deferral search inventory", "", f"Captured: {utc}.", "",
             f"Source: `{relative}`; SHA-256 `{digest(raw)}`; {len(raw)} bytes and {line_count} lines.", "",
             f"All 82 printed-page markers (197–278) and all 81 numbered section markers were verified in order. The {len(blocks)} source blocks yield {len(selected)} candidate blocks, including {result['core_candidate_blocks']} matching the core vocabulary, and {len(matches)} total rule occurrences.", "",
             "This is an exhaustive lexical occurrence inventory under the published rules. Every hit is retained, including references to proofs actually supplied and incidental uses of the same words. No hit is assigned a proof-omission or deferral verdict. The core and broad tiers name search vocabularies only.", "",
             "A source paragraph block is the maximal nonblank line run bounded by blank lines or printed-page markers. This mechanical unit can be shorter than a printed paragraph around a display or a page break. Each candidate also carries exact adjacent context: the preceding, matching and following source blocks, with all intervening original bytes. No paragraph continuation is inferred.", "",
             "`inventory.json` preserves exact paragraph and context strings, their byte ranges and SHA-256 hashes. `paragraph_index.tsv` covers every source block, including zero-hit blocks. `matches.tsv` records every literal hit and its source line/column. `pages.tsv` gives all-page coverage. Byte ends are exclusive; line numbers and Unicode columns start at one. Readable code blocks below omit only their final newline for display; exact strings remain in JSON.", "",
             "Rules are applied case-insensitively to unchanged Unicode source. No Unicode, whitespace, TeX or mathematical normalization is applied.", "",
             "## Declared rules", "", "| Rule | Search tier | Occurrences | Exact regex |", "|---|---|---:|---|"]
    for name, tier, pattern in RULES:
        intro.append(f"| {name} | {tier} | {rule_counts[name]} | `{pattern.replace('|', '&#124;')}` |")
    intro.extend(["", "## Candidate paragraphs", ""])
    for item in selected:
        locator = item["section_locator"]
        intro.extend([f"### {item['candidate_id']} — printed page {', '.join(map(str, item['printed_pages']))}; numbered section {locator['section']}", "",
                      f"Chapter {locator['chapter']}; division {locator['division']}. Paragraph lines {item['source_first_line']}–{item['source_last_line']}; context lines {item['context_first_line']}–{item['context_last_line']}.", "",
                      "Matched rules: " + ", ".join(item["rule_ids"]) + ".", "",
                      f"Exact paragraph SHA-256: `{item['paragraph_sha256']}`.", "",
                      "```tex", item["paragraph_tex"].rstrip("\n"), "```", "",
                      f"Exact adjacent-context SHA-256: `{item['context_sha256']}`. The complete context is retained in `inventory.json`.", ""])
    (args.output / "CANDIDATES.md").write_text("\n".join(intro) + "\n", encoding="utf-8")
    summary = {key: result[key] for key in ("utc", "source", "source_sha256", "source_bytes", "source_lines", "source_blocks", "candidate_blocks", "core_candidate_blocks", "matched_occurrences")}
    summary["source_still_matches_at_end"] = path.read_bytes() == raw
    (args.output / "CAPTURE.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
