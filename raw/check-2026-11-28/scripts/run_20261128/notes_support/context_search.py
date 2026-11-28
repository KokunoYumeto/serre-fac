"""Literal, reproducible searches of the two supplied programme files.

No manuscript or research-note body is supplied to this script. JSON paths are
zero based and resolve against the const DATA object on HTML line 494.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTEXT = ROOT.parent / "input/FAC_context"
OUTPUT = ROOT / "run_20261128/notes_support"

# Each regex is a literal wording query. A hit is not a mathematical verdict.
QUERIES = [
    ("FAC", "fac_name", r"\bFAC\b|Faisceaux\s+algébriques\s+cohérents"),
    ("affine_modules_sheaves", "affine", r"\baffin(?:e|es|s)?\b"),
    ("affine_modules_sheaves", "module", r"\bmodules?\b"),
    ("affine_modules_sheaves", "sheaf", r"\bfaisceaux?\b|\bsheaf\b|\bsheaves\b"),
    ("affine_modules_sheaves", "stalk_germ", r"\bstalks?\b|\bgerms?\b|\bgermes?\b"),
    ("affine_modules_sheaves", "gluing", r"\bgluing\b|\brecollement\b"),
    ("affine_modules_sheaves", "etale", r"\bétal(?:e|es|é|és)\b|\betale\b"),
    ("affine_modules_sheaves", "tensor", r"\btensor(?:s|iel|iels|ielle|ielles)?\b|\btensorielles\b"),
    ("affine_modules_sheaves", "hom", r"\bHom\b"),
    ("cech", "cech_name", r"\bČech\b|\bCech\b|\bTch[eéè]ch\b"),
    ("cech", "refinement", r"\brefinements?\b|\braffinements?\b"),
    ("cech", "descent", r"\bdescente\b|\bdescent\b"),
    ("cech", "cohomology", r"\bcohomolog(?:y|ie|ies|ical|ique|iques)\b"),
    ("cech", "filtered_colimit", r"\b(?:filtered|filtering|filtrant|filtrante|filtrantes|filtrants|colimit|colimits)\b|\blimites?\s+(?:inductives?|directes?)\b|\bdirect\s+limits?\b"),
    ("cech", "paracompact", r"\bparacompact\w*\b"),
    ("cech", "double_complex", r"\bdouble\s+complex(?:es)?\b|\bcomplexes?\s+doubles?\b"),
    ("cech", "acyclic", r"\bacycli(?:c|que|ques|city)\b"),
    ("graded_proj", "graded", r"\bgraded\b|\bgradué(?:e|s|es)?\b"),
    ("graded_proj", "proj", r"\bProj\b"),
    ("graded_proj", "projective", r"\bprojectiv(?:e|es|ity)\b|\bprojectif(?:s)?\b"),
    ("graded_proj", "hyperplane", r"\bhyperplanes?\b|\bhyperplans?\b"),
    ("graded_proj", "ega", r"\bEGA\b"),
    ("ext_duality", "ext", r"\bExt\b"),
    ("ext_duality", "duality", r"\bdualit(?:y|é|ies|és)\b|\bdualizing\b|\bdualisant(?:e|s|es)?\b"),
    ("ext_duality", "local_cohomology", r"\blocal\s+cohomology\b|\bcohomologie\s+locale\b"),
    ("coherence", "coherent", r"\bcohérent(?:e|s|es)?\b|\bcoherent\b|\bcoherence\b|\bcohérence\b"),
    ("coherence", "finite_presentation", r"\bfinite(?:ly)?[ -](?:presented|presentation)\b|\bprésentation\s+finie\b"),
    ("coherence", "syzygy", r"\bsyzyg(?:y|ies|ie|ies)\b"),
    ("hilbert_euler", "hilbert", r"\bHilbert\b"),
    ("hilbert_euler", "euler", r"\bEuler\b"),
    ("hilbert_euler", "riemann_roch", r"\bRiemann[–— -]Roch\b"),
    ("hilbert_euler", "k_theory", r"\bK[ -]theory\b|\bK[ -]théorie\b|\bKG\s*\(X\)"),
    ("bridges", "topos", r"\btopos\b|\btopoi\b"),
    ("bridges", "derivator", r"\bderivators?\b|\bdérivateurs?\b"),
    ("bridges", "vector_bundle", r"\bbundles?\b|\bfibrés?\b"),
    ("bridges", "quillen", r"\bQuillen\b"),
]


class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hidden = 0
        self.heading_tag = None
        self.heading_fragments = []
        self.heading = ""
        self.fragments = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.hidden += 1
        if re.fullmatch(r"h[1-6]", tag):
            self.heading_tag = tag
            self.heading_fragments = []

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.hidden -= 1
        if tag == self.heading_tag:
            self.heading = "".join(self.heading_fragments).strip()
            self.heading_tag = None

    def handle_data(self, text):
        if self.hidden:
            return
        if self.heading_tag:
            self.heading_fragments.append(text)
        # The source HTML is line based. Joining text nodes on the same line
        # permits a query to span inline markup without rewriting words.
        for offset, part in enumerate(text.splitlines()):
            if part.strip():
                self.fragments.append((self.getpos()[0] + offset, self.heading, part))


def records():
    md = CONTEXT / "programme/PROGRAMME_STATUS_20261117.md"
    heading = ""
    out = []
    for line, text in enumerate(md.read_text().splitlines(), 1):
        if text.startswith("#"):
            heading = text.lstrip("# ")
        if text.strip():
            out.append(dict(file=md.relative_to(ROOT.parent).as_posix(), line=line,
                            locator="", heading=heading, text=text))
    html = CONTEXT / "programme/montpellier_manuscripts.html"
    raw = html.read_text()
    parser = VisibleText()
    parser.feed(raw)
    byline = {}
    for line, heading, text in parser.fragments:
        item = byline.setdefault(line, [heading, []])
        item[1].append(text)
    for line, (heading, parts) in sorted(byline.items()):
        out.append(dict(file=html.relative_to(ROOT.parent).as_posix(), line=line,
                        locator="visible HTML text", heading=heading,
                        text="".join(parts).strip()))
    match = re.search(r"const DATA = (.*);\s*\n", raw)
    data = json.loads(match.group(1))
    data_line = raw.count("\n", 0, match.start()) + 1

    def walk(value, path):
        if isinstance(value, dict):
            for key, val in value.items():
                yield from walk(val, path + "." + key)
        elif isinstance(value, list):
            for index, val in enumerate(value):
                yield from walk(val, path + f"[{index}]")
        elif isinstance(value, str) and value:
            yield path, value

    for path, value in walk(data, "DATA"):
        heading = "All 178 folders" if path.startswith("DATA.rows[") else "Every research run, with its open questions" if path.startswith("DATA.runs[") else "DATA metadata"
        out.append(dict(file=html.relative_to(ROOT.parent).as_posix(), line=data_line,
                        locator=path, heading=heading, text=value))
    return out, data, data_line


def write_tsv(path, rows, fields):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    corpus, data, data_line = records()
    hits, queries = [], []
    files = sorted({r["file"] for r in corpus})
    for group, query_id, pattern in QUERIES:
        regex = re.compile(pattern, re.I)
        for file in files:
            found = []
            for record in corpus:
                if record["file"] != file:
                    continue
                spans = list(regex.finditer(record["text"]))
                if spans:
                    hit = dict(group=group, query_id=query_id, **record,
                               matched_spellings=" | ".join(m.group() for m in spans),
                               match_count=len(spans))
                    hits.append(hit)
                    found.append(hit)
            queries.append(dict(group=group, query_id=query_id, regex=pattern,
                                flags="IGNORECASE; Unicode; exact raw text or HTML entity-decoded visible text",
                                file=file, matching_records=len(found),
                                occurrence_count=sum(x["match_count"] for x in found)))
    write_tsv(OUTPUT / "programme_search_queries.tsv", queries,
              ["group", "query_id", "regex", "flags", "file", "matching_records", "occurrence_count"])
    write_tsv(OUTPUT / "programme_search_hits.tsv", hits,
              ["group", "query_id", "file", "line", "locator", "heading", "matched_spellings", "match_count", "text"])
    metadata = {
        "captured_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "All nonblank Markdown source lines; visible HTML text joined only within each source line; every string scalar in the supplied const DATA JSON object. HTML scripts/style outside DATA excluded.",
        "json_indices": "zero based",
        "data_line": data_line,
        "programme_files": [{"file": f, "sha256": hashlib.sha256((ROOT.parent / f).read_bytes()).hexdigest()} for f in files],
        "readme": {"file": "input/FAC_context/README.md", "sha256": hashlib.sha256((CONTEXT / "README.md").read_bytes()).hexdigest()},
        "search_queries": len(QUERIES), "query_file_rows": len(queries),
        "matching_record_rows": len(hits), "corpus_record_count": len(corpus),
        "archive_rows": len(data["rows"]), "research_runs": len(data["runs"]),
        "claim_status": "Search matches and historical programme leads only; no manuscript content or research assertion verified by this inventory."
    }
    (OUTPUT / "programme_search_metadata.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: metadata[k] for k in ("captured_utc", "search_queries", "matching_record_rows", "archive_rows", "research_runs")}, ensure_ascii=False))
    for group, query_id, pattern in QUERIES:
        counts = [r["matching_records"] for r in queries if r["query_id"] == query_id]
        print(query_id, sum(counts), counts)


if __name__ == "__main__":
    main()
