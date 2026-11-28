"""Read-only conservative lexical screening of the complete correction ledger.

This helper supplies candidates to the responsible reader. It assigns no
mathematical correctness, equivalence, or editorial verdict. Exact strings,
offsets, and the explicit string projections used for exclusions are retained.
"""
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

TOKEN = re.compile(r"\\[A-Za-z@]+|\\[^\n]|\s+|[^\W\d_]+|\d+|.", re.S)
FONT = set(r"\mathcal \mathfrak \mathscr \mathbb \mathbf \mathrm \mathit \mathsf \mathtt \boldsymbol \boldmath \bm \cal \frak \rm \bf \it \sf".split())
PROSE_FONT = set(r"\emph \textit \textbf \textsc \textnormal \textrm \textsf".split())
LAYOUT = set(r"\[ \] \( \) $ $$ \, \; \: \! \quad \qquad \enspace \thinspace \medspace \thickspace \displaystyle \textstyle \scriptstyle \scriptscriptstyle \nolimits \limits \left \right \big \Big \bigg \Bigg \bigl \bigr \Bigl \Bigr \biggl \biggr \Biggl \Biggr \begin \end \\ \hfill \hfil \allowbreak".split()) | {"{", "}", "&", "aligned", "align", "alignat", "equation", "equation*", "gather", "gathered", "multline", "split", "displaymath", "math"}
DOC_COMMANDS = set(r"\text \emph \textit \textbf \textsc \textnormal \textrm \textsf \textsuperscript \textsubscript \footnote \footnotetext \footnotemark \label \ref \pageref \section \subsection \subsubsection \paragraph \noindent \par \small \footnotesize \normalsize \large \Large \textwidth \linewidth \parindent \hangindent \hangafter \item \vspace \hspace \vskip \hskip \medskip \smallskip \bigskip \centering \centerline \begin \end \textemdash \textendash \textquoteleft \textquoteright \textquotedblleft \textquotedblright \IeC".split()) | PROSE_FONT
MATH_ENV = {"math", "displaymath", "equation", "equation*", "align", "align*", "aligned", "alignat", "alignat*", "gather", "gather*", "gathered", "multline", "multline*", "split", "array", "matrix", "pmatrix", "bmatrix", "cases", "tikzcd"}
COMMAND_PAIRS = {
    (a, b) for a, b in [
        (r"\longrightarrow", r"\to"), (r"\rightarrow", r"\to"),
        (r"\longleftarrow", r"\leftarrow"), (r"\simeq", r"\approx"),
        (r"\ldots", r"\cdots"), (r"\varnothing", r"\emptyset"),
        (r"\widehat", r"\hat"), (r"\widetilde", r"\tilde"),
        (r"\binom", r"\dbinom"), (r"\geq", r"\geqq"),
        (r"\leq", r"\leqq"), (r"\ge", r"\geqq"), (r"\le", r"\leqq")
    ] for a, b in [(a, b), (b, a)]
}
WORD = re.compile(r"(?i)\b(?:inject\w*|surject\w*|biject\w*|isomorph\w*|homomorph\w*|finite|finitely|fini\w*|infinite|infini\w*|exact\w*|local\w*|global\w*|direct\w*|induct\w*|filter\w*|filtr\w*|coheren\w*|cohéren\w*|project\w*|affine\w*|regular\w*|régulier\w*|tensor\w*|tensoriel\w*|symmetr\w*|symétr\w*|altern\w*|kernel|cokernel|noyau|conoyau|image|cohomolog\w*|homolog\w*|dimension\w*|zero|zéro|nonzero|null\w*|nul\w*|non|not|only|all|every|any|some|unique\w*|uniqu\w*|tout\w*|aucun\w*|chaque|seul\w*|quelconque\w*|iff|if|si|unless|respect\w*|resp|inclusion\w*|intersection\w*|sum|somme|product|produit|quotient|module\w*|sheaf|sheaves|faisceau\w*|ring\w*|anneau\w*|left|right|gauche|droite|continuous\w*|continu\w*|open|ouvert\w*|closed|fermé\w*|cover\w*|recouvrement\w*|support|section\w*|limit\w*|limite\w*|dual\w*|libre\w*|free|generated|generator\w*|engendr\w*|génér\w*)\b")
ACCENTS = str.maketrans({a: b for a, b in zip("àâäáãåÀÂÄÁÃÅéèêëÉÈÊËîïíÎÏÍôöóõÔÖÓÕùûüúÙÛÜÚçÇÿŸ", "aaaaaaAAAAAAeeeeEEEEiiiIIIooooOOOOuuuuUUUUcCyY")})
PRIVACY = re.compile(r"(?:/(?:workspace|home|Users|tmp|mnt)/|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})")
STATUS = re.compile(r"\b(confirmed|amended|withdrawn|pending|unreviewed)\b", re.I)
ID = re.compile(r"\b(?:AUD-[A-Z0-9][A-Za-z0-9_-]*|FAC-(?:FR-)?C\d{4}|C\d{4}|FAC-M[0-9A-Za-z_-]+)\b")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def tokens(s):
    return [{"text": m[0], "start": m.start(), "end": m.end()} for m in TOKEN.finditer(s) if not m[0].isspace()]


def math_mask(s):
    """Lexical delimiter state only; incomplete ledger fragments are allowed."""
    mask = [False] * len(s)
    marker = re.compile(r"\\(?:begin|end)\{([^}]+)\}|\\[\[\]\(\)]|(?<!\\)\$\$?")
    active, begin = None, None
    for m in marker.finditer(s):
        t = m[0]
        opening = t in {r"\[", r"\("} or (t.startswith(r"\begin") and m[1] in MATH_ENV)
        closing = t in {r"\]", r"\)"} or (t.startswith(r"\end") and m[1] in MATH_ENV)
        if t.startswith("$"):
            opening, closing = active is None, active is not None
        if opening and active is None:
            active, begin = t, m.start()
        elif closing and active is not None:
            mask[begin:m.end()] = [True] * (m.end() - begin)
            active, begin = None, None
        elif closing:
            mask[:m.end()] = [True] * m.end()
    if active is not None:
        mask[begin:] = [True] * (len(s) - begin)
    return mask


def math_command(t):
    return t in FONT or (bool(re.fullmatch(r"\\[A-Za-z@]+", t)) and t not in DOC_COMMANDS and t not in LAYOUT)


def word_at(s, i, j):
    while i > 0 and s[i-1].isalpha():
        i -= 1
    while j < len(s) and s[j].isalpha():
        j += 1
    return s[i:j]


def char_edits(old, new):
    return [{"operation": op, "old_range": [a, b], "new_range": [c, d], "old": old[a:b], "new": new[c:d]} for op, a, b, c, d in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes() if op != "equal"]


def replay(old, edits):
    at, result = 0, []
    for e in edits:
        a, b = e["old_range"]
        assert old[a:b] == e["old"]
        result.extend([old[at:a], e["new"]])
        at = b
    result.append(old[at:])
    return "".join(result)


def token_edits(old, new, a, b):
    am, bm = math_mask(old), math_mask(new)
    result = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, [t["text"] for t in a], [t["text"] for t in b], autojunk=False).get_opcodes():
        if op == "equal":
            continue
        aa, bb = a[i:j], b[k:l]
        astr = [t["text"] for t in aa]
        bstr = [t["text"] for t in bb]
        explicit = any(any(am[t["start"]:t["end"]]) for t in aa) or any(any(bm[t["start"]:t["end"]]) for t in bb)
        command = any(math_command(t) for t in astr + bstr)
        punctuation = any(t in {"_", "^", "∈", "∉", "⊂", "⊆", "⊕", "⊗", "→", "←", "↔", "≅", "≈", "≤", "≥", "∞"} for t in astr + bstr)
        result.append({"operation": op, "old_token_range": [i, j], "new_token_range": [k, l], "old_tokens": astr, "new_tokens": bstr, "old_span": [aa[0]["start"], aa[-1]["end"]] if aa else [], "new_span": [bb[0]["start"], bb[-1]["end"]] if bb else [], "explicit_math_delimiter_state": explicit, "math_control_word": command, "math_script_or_unicode_symbol": punctuation})
    return result


def unwrap_prose_emphasis(s):
    """Exact balanced-brace deletion of the listed prose font wrappers only."""
    pattern = re.compile(r"\\(?:emph|textit|textbf|textsc|textnormal|textrm|textsf)\{")
    removed = []
    while True:
        hit = pattern.search(s)
        if hit is None:
            break
        depth, end = 1, hit.end()
        while end < len(s) and depth:
            if s[end] == "{" and (end == 0 or s[end-1] != "\\"):
                depth += 1
            elif s[end] == "}" and (end == 0 or s[end-1] != "\\"):
                depth -= 1
            end += 1
        if depth:
            return None
        content = s[hit.end():end-1]
        words = re.findall(r"[^\W\d_]+", content)
        if not words or any(len(w) == 1 for w in words) or re.search(r"[\\$_^=<>+]|[∈∉⊂⊆⊕⊗→←↔≅≈≤≥]", content):
            return None
        removed.append({"wrapper": hit[0][:-1], "content_exact": content})
        s = s[:hit.start()] + content + s[end:]
    return s, removed


def classify(row, edits, atom, a, b):
    old, new = row["old"], row["new"]
    aa, bb = [x["text"] for x in a], [x["text"] for x in b]
    witness = {}
    if row["layer"] == "build":
        return False, "excluded_build_parameters", ["Ledger layer is explicitly build; exact row retained in all-row screen."], witness
    if aa == bb and "%" not in old + new:
        witness = {"projection": "Delete only whitespace tokens from TOKEN; preserve each control word, control symbol, whole word, number and punctuation token exactly.", "common_tokens": aa}
        return False, "excluded_whitespace_only", ["The literal nonspace token lists agree exactly; no percent-comment marker is present."], witness
    uo, un = unwrap_prose_emphasis(old), unwrap_prose_emphasis(new)
    if uo is not None and un is not None and (uo[1] or un[1]):
        po, pn = [t["text"] for t in tokens(uo[0])], [t["text"] for t in tokens(un[0])]
        if po == pn and "%" not in old + new:
            witness = {"projection": "Delete the named balanced prose emphasis wrappers and their matching braces, then delete whitespace tokens; every wrapper content is reproduced literally below.", "old_removed_wrappers": uo[1], "new_removed_wrappers": un[1], "common_tokens": po}
            return False, "excluded_prose_emphasis_only", ["Exact prose-wrapper deletion leaves the same token list; single-letter and mathematical wrapper contents were refused."], witness
    am, bm = math_mask(old), math_mask(new)
    changed_tokens = [t for x in atom for t in x["old_tokens"] + x["new_tokens"]]
    ordinary = not any(t.startswith("\\") or t in {"_", "^"} for t in changed_tokens) and all(not any(am[e["old_range"][0]:e["old_range"][1]]) and not any(bm[e["new_range"][0]:e["new_range"][1]]) and len(word_at(old, *e["old_range"])) > 1 and len(word_at(new, *e["new_range"])) > 1 for e in edits)
    if ordinary and old.translate(ACCENTS) == new.translate(ACCENTS):
        witness = {"projection": "Apply the exact ACCENTS character table in this helper; no other character is altered.", "common_string": old.translate(ACCENTS)}
        return False, "excluded_prose_diacritic_only", ["Only the listed diacritic substitutions change multi-letter prose words outside the detected math delimiters."], witness
    if ordinary and old.casefold() == new.casefold() and len(old) == len(new):
        witness = {"projection": "Unicode casefold of the complete strings; source lengths agree and every changed position lies in a multi-letter prose word outside detected math delimiters.", "common_string": old.casefold()}
        return False, "excluded_prose_case_only", ["Only prose letter case differs under the recorded exact string projection."], witness
    changes = changed_tokens
    command_change = any(math_command(t) for t in changes)
    math_state = any(x["explicit_math_delimiter_state"] for x in atom)
    script_change = any(x["math_script_or_unicode_symbol"] for x in atom)
    bare_math_fragment = any(math_command(t) for t in aa + bb) and all(not t.isalpha() or len(t) == 1 or t in {"Hom", "Ext", "Tor", "Ker", "Coker", "Im", "Spec", "Proj", "Det", "lim", "max", "min", "sup", "inf", "dim", "codim", "sgn"} for t in aa + bb)
    reasons = []
    if command_change:
        reasons.append("A mathematical control-word token changes.")
    if math_state:
        reasons.append("A changed token lies in a lexically detected mathematical delimiter span (including incomplete ledger fragments).")
    if script_change:
        reasons.append("An index/exponent marker or mathematical Unicode symbol changes.")
    if bare_math_fragment:
        reasons.append("The whole ledger fragment has a mathematical control word and no multi-letter prose token outside the explicitly listed operator names; a bare formula edit is retained.")
    if any(t in FONT for t in changes):
        reasons.append("A mathematical alphabet/font token changes; all letter/font ambiguities remain candidates.")
    all_font = bool(changes) and all(t in FONT or t in {"{", "}"} for t in changes) and any(t in FONT for t in changes)
    all_layout = bool(changes) and all(t in LAYOUT for t in changes)
    pair_atoms = [x for x in atom if x["old_tokens"] or x["new_tokens"]]
    all_pairs = bool(pair_atoms) and all(len(x["old_tokens"]) == len(x["new_tokens"]) == 1 and (x["old_tokens"][0], x["new_tokens"][0]) in COMMAND_PAIRS for x in pair_atoms)
    if all_font:
        category = "candidate_math_font_letter"
    elif all_pairs:
        category = "candidate_named_formula_command_pair"
        reasons.append("Every edit atom is one of the literal command pairs listed in COMMAND_PAIRS; no mathematical equivalence is asserted.")
    elif all_layout:
        category = "candidate_formula_presentation"
        reasons.append("Changed nonspace tokens are confined to the explicit formula-delimiter/layout token set; retained for root review.")
    elif command_change or math_state or script_change or bare_math_fragment:
        category = "candidate_formula_payload_or_mixed"
    elif row["layer"] == "English" and row["kind"] in {"translation", "terminology"}:
        category = "candidate_translation_wording"
        reasons.append("English translation/terminology wording changes and no exact prose-formatting exclusion applies.")
    elif WORD.search(" ".join(changes)):
        category = "candidate_mathematical_wording"
        reasons.append("At least one changed whole-word token matches the explicit mathematical/quantifier vocabulary.")
    elif any(t.isdecimal() for t in changes):
        category = "candidate_numeric_reference_or_content"
        reasons.append("A numerical token changes; reference, label and mathematical-number cases remain for root classification.")
    else:
        category = "candidate_unresolved_text_or_structure"
        reasons.append("The edit has no established pure spacing, prose-emphasis, diacritic, case or build exclusion; retained conservatively.")
    return True, category, reasons, witness


def tsv(path, rows, fields):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        for row in rows:
            w.writerow({k: json.dumps(v, ensure_ascii=False, separators=(",", ":")) if isinstance(v, (list, dict)) else v for k, v in row.items()})


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[3])
    p.add_argument("--output", default="run_20261128/mechanical/mathematical_change_candidates_01")
    args = p.parse_args()
    root = args.root.resolve()
    rel = Path(args.output)
    if rel.is_absolute() or ".." in rel.parts:
        raise SystemExit("output must be a safe checkout-relative path")
    out = root / rel
    if out.exists():
        raise SystemExit("output already exists; choose a new immutable snapshot name")
    paths = ["CORRECTIONS.tsv", "run_20261128/SECOND_READING.jsonl"]
    raw = {name: (root / name).read_bytes() for name in paths}
    reader = csv.DictReader(io.StringIO(raw[paths[0]].decode()), delimiter="\t")
    fields = reader.fieldnames
    rows = list(reader)
    assert len(fields) == 10 and all(None not in row and all(v is not None for v in row.values()) for row in rows)
    latest = {}
    for line, text in enumerate(raw[paths[1]].decode().splitlines(), 1):
        event = json.loads(text)
        if isinstance(event.get("row"), int):
            latest[event["row"]] = {**event, "record_line": line}
    screened, exact_groups, atom_groups = [], collections.defaultdict(list), collections.defaultdict(set)
    for ordinal, row in enumerate(rows, 1):
        a, b = tokens(row["old"]), tokens(row["new"])
        edits = char_edits(row["old"], row["new"])
        assert replay(row["old"], edits) == row["new"]
        atoms = token_edits(row["old"], row["new"], a, b)
        candidate, category, reasons, witness = classify(row, edits, atoms, a, b)
        event = latest.get(ordinal)
        statuses = STATUS.findall(row["confidence"])
        status = event["verdict"] if event else (statuses[-1].lower() if statuses else "unrecorded")
        record = {"candidate_id": f"MCC-{ordinal:04d}", "row": ordinal, **row, "candidate": candidate, "category": category, "candidate_reason": reasons, "current_recorded_verdict": status, "verdict_source": "run_20261128/SECOND_READING.jsonl" if event else "CORRECTIONS.tsv confidence: last explicit status", "verdict_event_id": event.get("id", "") if event else "", "verdict_event_line": event["record_line"] if event else "", "verdict_reason_exact": event.get("reason", "") if event else "", "literal_ids": sorted(set(ID.findall(row["statement"] + "\n" + row["evidence"]))), "character_edits": edits, "token_edits": atoms, "exclusion_witness": witness, "old_sha256": sha(row["old"].encode()), "new_sha256": sha(row["new"].encode())}
        key = (row["printed_page"], row["old"], row["new"])
        exact_groups[key].append(ordinal)
        for atom in atoms:
            atom_groups[(tuple(atom["old_tokens"]), tuple(atom["new_tokens"]))].add(ordinal)
        screened.append(record)
    groups = []
    for num, (key, members) in enumerate(sorted(exact_groups.items(), key=lambda kv: min(kv[1])), 1):
        gid = f"EXACT-REPAIR-{num:04d}"
        group = {"group_id": gid, "printed_page": key[0], "rows": members, "layers": sorted({rows[x-1]["layer"] for x in members}), "candidate_rows": [x for x in members if screened[x-1]["candidate"]], "old": key[1], "new": key[2], "key_rule": "Exact printed_page, old and new strings; no normalization or semantic identification."}
        groups.append(group)
        for n in members:
            screened[n-1]["exact_repair_group"] = gid
    atom_output = []
    for num, (key, members) in enumerate(sorted(atom_groups.items(), key=lambda kv: (-len(kv[1]), min(kv[1]), kv[0])), 1):
        gid = f"TOKEN-PAIR-{num:04d}"
        candidates = sorted(n for n in members if screened[n-1]["candidate"])
        atom_output.append({"token_pair_id": gid, "row_count": len(members), "candidate_row_count": len(candidates), "rows": sorted(members), "candidate_rows": candidates, "printed_pages": sorted({rows[x-1]["printed_page"] for x in members}), "layers": sorted({rows[x-1]["layer"] for x in members}), "old_tokens": list(key[0]), "new_tokens": list(key[1]), "categories": sorted({screened[x-1]["category"] for x in members})})
        for n in members:
            screened[n-1].setdefault("token_pair_groups", []).append(gid)
    for record in screened:
        record.setdefault("token_pair_groups", [])
    counts = collections.Counter(x["category"] for x in screened)
    candidates = [x for x in screened if x["candidate"]]
    prioritized = [x for x in candidates if x["category"] not in {"candidate_math_font_letter", "candidate_named_formula_command_pair", "candidate_formula_presentation"}]
    metadata = {"utc": datetime.now(timezone.utc).isoformat(), "authority": "Mechanical lexical screening by support agent; root retains every semantic classification and verdict.", "helper": "scripts/run_20261128/mechanical/math_change_candidates.py", "helper_sha256": sha(Path(__file__).read_bytes()), "row_count": len(rows), "candidate_count": len(candidates), "excluded_count": len(rows)-len(candidates), "priority_candidate_count": len(prioritized), "category_counts": dict(sorted(counts.items())), "effective_recorded_verdict_counts": dict(collections.Counter(x["current_recorded_verdict"] for x in screened)), "latest_event_row_count": len(latest), "confidence_fallback_rows": [x["row"] for x in screened if x["verdict_event_line"] == ""], "exact_repair_group_count": len(groups), "multiple_layer_exact_groups": sum(len(x["layers"]) > 1 for x in groups), "distinct_token_pair_count": len(atom_output), "inputs": [{"file": name, "bytes": len(data), "sha256": sha(data)} for name, data in raw.items()], "all_character_edits_replay": True, "all_formula_candidates_retained": "Every nonexcluded row remains a candidate. Exclusions are limited to the exact listed build/whitespace/prose-wrapper/diacritic/case witnesses; see ALL_ROWS.json for every witness.", "historical_scope": "Each candidate concerns a recorded ledger edit, including superseded/amended/withdrawn history. No net-current mathematical-change verdict is inferred. The current corrected-versus-diplomatic comparison and original C-ID outcomes remain in french_layer_current_02.", "source_mutations": False, "main_ledger_mutations": False}
    for name, data in raw.items():
        assert (root/name).read_bytes() == data, "input changed during capture"
    bundle = {"metadata": metadata, "rows": screened}
    assert not PRIVACY.search(json.dumps(bundle, ensure_ascii=False)), "privacy pattern in input-derived inventory"
    out.mkdir(parents=True)
    for name, data in [("ALL_ROWS.json", bundle), ("EXACT_REPAIR_GROUPS.json", groups), ("TOKEN_PAIR_GROUPS.json", atom_output), ("CAPTURE.json", metadata)]:
        (out/name).write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    cols = ["candidate_id", "row", "file", "layer", "printed_page", "line", "statement", "kind", "candidate", "category", "candidate_reason", "current_recorded_verdict", "verdict_source", "verdict_event_id", "verdict_event_line", "literal_ids", "exact_repair_group", "token_pair_groups", "old", "new", "evidence", "confidence", "verdict_reason_exact", "character_edits", "token_edits", "exclusion_witness", "old_sha256", "new_sha256"]
    for name, data in [("ALL_ROWS.tsv", screened), ("CANDIDATES.tsv", candidates), ("PRIORITY_CANDIDATES.tsv", prioritized), ("EXCLUSIONS.tsv", [x for x in screened if not x["candidate"]])]:
        tsv(out/name, data, cols)
    tsv(out/"EXACT_REPAIR_GROUPS.tsv", groups, ["group_id", "printed_page", "rows", "layers", "candidate_rows", "old", "new", "key_rule"])
    tsv(out/"TOKEN_PAIR_GROUPS.tsv", atom_output, ["token_pair_id", "row_count", "candidate_row_count", "rows", "candidate_rows", "printed_pages", "layers", "old_tokens", "new_tokens", "categories"])
    quick = [{"row": x["row"], "printed_page": x["printed_page"], "layer": x["layer"], "statement": x["statement"], "category": x["category"], "current_recorded_verdict": x["current_recorded_verdict"], "changed_token_pairs": [{"old": e["old_tokens"], "new": e["new_tokens"]} for e in x["token_edits"]], "exact_repair_group": x["exact_repair_group"], "file": x["file"], "line": x["line"]} for x in prioritized]
    tsv(out/"PRIORITY_AT_A_GLANCE.tsv", quick, ["row", "printed_page", "layer", "statement", "category", "current_recorded_verdict", "changed_token_pairs", "exact_repair_group", "file", "line"])
    lines = ["# Conservative mathematical-change candidates", "", "This is a read-only lexical screen for root classification. It assigns no mathematical truth, equivalence, scan reading, or final change-list decision. Each ledger row retains its exact strings, source locator, evidence, last explicit verdict, and complete edit offsets.", "", f"Captured {metadata['utc']}; **{len(rows)} rows, {len(candidates)} candidates, {len(rows)-len(candidates)} exact-witness exclusions**. The priority queue contains {len(prioritized)} candidates. All candidates remain in CANDIDATES.tsv, including the alphabet/font, named command-pair and presentation queues.", "", "## Categories", "", "| Category | Rows |", "|---|---:|"]
    lines += [f"| `{key}` | {value} |" for key, value in sorted(counts.items())]
    lines += ["", "## Review files", "", "- `PRIORITY_CANDIDATES.tsv`: formula payload/mixed edits, translation and mathematical wording, numeric references, and unresolved text/structure.", "- `CANDIDATES.tsv`: every retained row, including formula fonts, command pairs and display presentation.", "- `ALL_ROWS.json` / `ALL_ROWS.tsv`: all rows and every exact exclusion witness; character offsets are zero-based half-open and replay the original old string to the exact new string.", "- `EXACT_REPAIR_GROUPS.tsv`: only identical printed-page, old-string and new-string triples are grouped. These are literal parallel repairs, not an assertion of mathematical identity.", "- `TOKEN_PAIR_GROUPS.tsv`: identical ordered old/new token-list pairs across rows; counts, pages and layers give a recurrence index. Whole control words and whole words remain indivisible tokens.", "- `EXCLUSIONS.tsv`: only build parameters, token-identical whitespace, exact multi-letter prose emphasis, diacritic or case changes. Every exclusion is reconstructible from its witness.", "", "## Scope and verdicts", "", "This inventory covers historical ledger edits. An amended or withdrawn edit is retained with its current recorded verdict. It does not establish the net current mathematical changes. Current French-layer differences and all original C-ID outcomes are separately recorded in `../french_layer_current_02/`.", "", "The last explicit SECOND_READING event supplies each row verdict. Row 3047 alone uses its last explicit ledger-confidence status; its event fields remain empty. The root has explicitly accepted that fallback for the build-only row.", "", "The lexical delimiter detector accepts incomplete ledger fragments. Unknown control-word edits, scripts, formula punctuation, number changes and unresolved prose remain candidates. The priority partition changes review order only. No candidate is approved for the final CHECK_RECORD list by this helper.", "", "The string projections are implemented literally in the retained helper. They delete only whitespace tokens, named balanced prose-emphasis wrappers, or apply the recorded accent/case table in their restricted prose scope. They do not modify any source and claim no theorem or formula equivalence.", "", "## Frequent exact token pairs", "", "The following are recurrence locators, each with the complete row list in TOKEN_PAIR_GROUPS.tsv.", "", "| ID | Rows | Exact old tokens | Exact new tokens |", "|---|---:|---|---|"]
    for x in atom_output[:35]:
        old = json.dumps(x["old_tokens"], ensure_ascii=False).replace("|", "&#124;")
        new = json.dumps(x["new_tokens"], ensure_ascii=False).replace("|", "&#124;")
        lines.append(f"| {x['token_pair_id']} | {x['row_count']} | `{old}` | `{new}` |")
    (out/"README.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    files = [{"file": str(p.relative_to(root)), "bytes": p.stat().st_size, "sha256": sha(p.read_bytes())} for p in sorted(out.iterdir()) if p.is_file()]
    for f in files:
        assert not PRIVACY.search((root/f["file"]).read_text()), f"privacy match: {f['file']}"
    (out/"VALIDATION.json").write_text(json.dumps({"utc": datetime.now(timezone.utc).isoformat(), "input_stability": True, "character_edit_replay_rows": len(rows), "privacy_matches": 0, "files": files}, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"output": str(rel), **metadata}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
