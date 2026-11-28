"""Read-only terminology search. No source, ledger, or verdict writes."""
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


def load_tsv(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def write_tsv(path, rows, fields):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def phrase_pattern(term):
    return r"(?<!\w)" + r"\s+".join(re.escape(x) for x in term.split()) + r"(?!\w)"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--inputs", type=Path, default=Path("input"))
    ap.add_argument("--edition", type=Path, default=Path("FAC_CHECK"))
    args = ap.parse_args()
    out = args.edition / "run_20261128/terminology"
    out.mkdir(parents=True, exist_ok=True)
    decisions = load_tsv(args.inputs / "DECISIONS_20261119b.tsv")
    doubts = load_tsv(args.inputs / "DOUBT_DECISIONS_20261119.tsv")
    glossary = load_tsv(args.inputs / "GLOSSARY_en_20261119/GLOSSARY_en.tsv")
    sources = {}
    files = sorted((args.edition / "sources/english/components").glob("*.tex"))
    files += [args.edition / f"sources/{layer}/fac_body.tex" for layer in ("french-diplomatic", "french-corrected")]
    for p in files:
        rel = p.relative_to(args.edition).as_posix()
        text = p.read_text(encoding="utf-8")
        markers = [(m.start(), m.group(1)) for m in re.finditer(r"printed p\. (\d+)", text)]
        authority = re.search(r"printed pp?\. ([0-9-]+)", text[:500])
        sources[rel] = dict(text=text, markers=markers, authority=authority.group(1) if authority else "", sha256=hashlib.sha256(p.read_bytes()).hexdigest())

    def occurrences(pattern, language="English", flags=re.I):
        found = []
        regex = re.compile(pattern, flags)
        for rel, d in sources.items():
            is_en = "/english/" in rel
            if language == "English" and not is_en:
                continue
            if language == "French" and is_en:
                continue
            s = d["text"]
            for m in regex.finditer(s):
                line_start = s.rfind("\n", 0, m.start()) + 1
                if s[line_start:m.start()].lstrip().startswith("%"):
                    continue
                marker_index = bisect.bisect_right([x[0] for x in d["markers"]], m.start()) - 1
                page = d["markers"][marker_index][1] if marker_index >= 0 else d["authority"]
                found.append(dict(file=rel, source_line=s.count("\n", 0, m.start()) + 1,
                                  source_column=m.start()-line_start+1,
                                  char_start=m.start(), char_end=m.end(),
                                  source_sha256=d["sha256"], printed_page_or_range=page,
                                  page_basis="source page marker" if marker_index >= 0 else "component authority comment; range only",
                                  matched=m.group(), context=s[max(0,m.start()-85):min(len(s),m.end()+100)].replace("\n", " ")))
        return found

    rules = [
        ("inductive_limit", r"\binductive\s+limits?\b", "direct limit; direct limits", "DECISIONS_20261119b.tsv:8; DOUBT_DECISIONS_20261119.tsv:149", "standard variant"),
        ("projective_limit", r"\bprojective\s+limits?\b", "inverse limit; inverse limits", "DECISIONS_20261119b.tsv:9; DOUBT_DECISIONS_20261119.tsv:150", "standard variant"),
        ("inductive_system", r"\binductive\s+systems?\b", "direct system; direct systems", "DECISIONS_20261119b.tsv:8; DOUBT_DECISIONS_20261119.tsv:151", "standard variant"),
        ("projective_system", r"\bprojective\s+systems?\b", "inverse system; inverse systems", "DECISIONS_20261119b.tsv:9; DOUBT_DECISIONS_20261119.tsv:151", "standard variant"),
        ("filtered", r"\b(?:filtered|cofiltered)\b", "filtering; cofiltering", "DECISIONS_20261119b.tsv:14; DOUBT_DECISIONS_20261119.tsv:152", "reader checks the French term"),
        ("directed", r"\bdirected\b", "filtering", "DECISIONS_20261119b.tsv:14", "reader checks the French term"),
        ("capitalized_adjective", r"\b(?:Noetherian|Artinian|Henselian|Abelian|Cartesian)\b", "noetherian; artinian; henselian; abelian; cartesian", "DECISIONS_20261119b.tsv:11", "case-sensitive search"),
        ("terminal_object", r"\bterminal\s+objects?\b", "final object", "DECISIONS_20261119b.tsv:10", "standard variant"),
        ("scholium", r"\bscholium\b|\bscholia\b", "scholie; theorem-scholie", "DECISIONS_20261119b.tsv:13", "standard variant"),
        ("pullback", r"\bpullbacks?\b|\bpull-backs?\b", "inverse image", "DECISIONS_20261119b.tsv:15", "reader checks the French term"),
        ("british_spelling", r"\b(?:fibre\w*|neighbour\w*|behaviour\w*|centres?|\w+isations?|\w+ising|\w+ised)\b", "American spelling", "DECISIONS_20261119b.tsv:7", "lexical candidate only"),
        ("iff", r"\biff\b", "if and only if", "DECISIONS_20261119b.tsv:17", "standard variant"),
        ("unaccented_etale", r"\betale\b", "étale", "DECISIONS_20261119b.tsv:17", "reader checks TeX accent encoding"),
        ("finitely_generated", r"\bfinitely\s+generated\b", "of finite type", "GLOSSARY_en_20261119/GLOSSARY_en.tsv:27", "reader checks the French term"),
        ("fiber", r"\bfibers?\b", "stalk for fibre of a sheaf at a point; fiber for fibres of morphisms", "DECISIONS_20261119b.tsv:12", "context inventory; no replacement decision"),
    ]
    candidates, rule_summary = [], []
    for rule_id, pattern, requested, authority, status in rules:
        occ = occurrences(pattern, flags=0 if rule_id == "capitalized_adjective" else re.I)
        rule_summary.append(dict(rule_id=rule_id, pattern=pattern, count=len(occ), standard_wording=requested, authority=authority, status=status))
        for o in occ:
            candidates.append(dict(rule_id=rule_id, standard_wording=requested, authority=authority, status=status, **o))
    fields = ["rule_id", "standard_wording", "authority", "status", "file", "source_line", "source_column", "char_start", "char_end", "source_sha256", "printed_page_or_range", "page_basis", "matched", "context"]
    write_tsv(out / "english_candidates.tsv", candidates, fields)
    write_tsv(out / "english_searches.tsv", rule_summary, ["rule_id", "pattern", "count", "standard_wording", "authority", "status"])
    baseline_root = args.inputs / "FAC_CHECK_checkpoint_06/sources/english/components"
    if baseline_root.is_dir():
        baseline=[]
        for rule_id, pattern, requested, authority, status in rules:
            regex = re.compile(pattern, 0 if rule_id == "capitalized_adjective" else re.I)
            for p in sorted(baseline_root.glob("*.tex")):
                s=p.read_text(encoding="utf-8")
                for m in regex.finditer(s):
                    start=s.rfind("\n",0,m.start())+1
                    if s[start:m.start()].lstrip().startswith("%"):
                        continue
                    baseline.append(dict(rule_id=rule_id,file="sources/english/components/"+p.name,source_line=s.count("\n",0,m.start())+1,source_column=m.start()-start+1,matched=m.group(),source_sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
        write_tsv(out / "checkpoint06_baseline_candidates.tsv",baseline,list(baseline[0]))

    override = {"limite inductive":"direct limit", "limite projective":"inverse limit", "système inductif":"direct system", "système projectif":"inverse system", "filtrant":"filtering", "noethérien":"noetherian"}
    exact_glossary, glossary_hits = [], []
    for line, row in enumerate(glossary, 2):
        term = override.get(row["french"], row["rendering"])
        terms = [t.strip() for t in term.split(";")]
        if term == "topos (plural topoi)": terms = ["topos", "topoi"]
        if term == "anabelian (algebraic) geometry": terms = ["anabelian geometry", "anabelian algebraic geometry"]
        found=[]
        for t in terms:
            for o in occurrences(phrase_pattern(t)):
                found.append(o)
                glossary_hits.append(dict(glossary_line=line, french=row["french"], rendering_as_supplied=row["rendering"], searched_rendering=t, **o))
        exact_glossary.append(dict(glossary_line=line, french=row["french"], rendering_as_supplied=row["rendering"], effective_search_term=term, supplied_status=row["status"], override_authority="STANDARDS_20261119b.md, English section" if row["french"] in override else "", occurrence_count=len(found), search_patterns=json.dumps([phrase_pattern(t) for t in terms],ensure_ascii=False)))
    write_tsv(out / "glossary_exact_searches.tsv", exact_glossary, list(exact_glossary[0]))
    write_tsv(out / "glossary_exact_occurrences.tsv", glossary_hits, list(glossary_hits[0]))

    hold_rows=[]
    for filename, rows in [("DECISIONS_20261119b.tsv", decisions), ("DOUBT_DECISIONS_20261119.tsv", doubts)]:
        for line, row in enumerate(rows, 2):
            relevant = " ".join(row.get(k, "") for k in ["decision", "changes_the_standard", "replaces_and_why"])
            kinds=[]
            if row.get("confidence", "").lower()=="low" or re.search(r"\blow confidence\b", relevant, re.I): kinds.append("low confidence")
            if re.search(r"\bheld\b|\bhold\b", relevant, re.I): kinds.append("held")
            if re.search(r"\bundecided\b|present term stays", relevant, re.I): kinds.append("undecided")
            if not kinds and "to check against the book" in row.get("basis", ""):
                kinds.append("secondhand witness awaiting book check; no explicit held/low label")
            if not kinds: continue
            hold_rows.append(dict(id=f"{filename}:{line}", source_file=filename, source_line=line, language=row["language"], flag="; ".join(kinds), concept=row.get("concept", row.get("french_term", "")), decision=row["decision"], exact_fields_json=json.dumps(row,ensure_ascii=False), applicability="No translation file in the declared language occurs in the FAC source tree; English/French lexical witnesses are listed separately."))
    prose=(args.inputs / "STANDARDS_20261119b.md").read_text(encoding="utf-8").splitlines()
    for line in (163,225):
        hold_rows.append(dict(id=f"STANDARDS_20261119b.md:{line}",source_file="STANDARDS_20261119b.md",source_line=line,language="zh-Hans" if line==163 else "zh-Hans; ko",flag="low-confidence prose notice",concept="motif" if line==163 else "Chinese limit vocabulary; Korean fibre",decision=prose[line-1],exact_fields_json=json.dumps({"line":prose[line-1]},ensure_ascii=False),applicability="No translation file in the declared language occurs in the FAC source tree; retained for the main reader's decision about the revision-b footer."))
    write_tsv(out / "held_low_decisions.tsv", hold_rows, list(hold_rows[0]))
    # These exact surface searches locate possible concept witnesses; no sense has been assigned.
    concepts={
        "corps, champ":(["corps","champ"],["field","stack"]),
        "espace annelé":(["espace annelé","espaces annelés"],["ringed space","ringed spaces"]),
        "espace localement annelé":(["espace localement annelé","espaces localement annelés"],["locally ringed space","locally ringed spaces"]),
        "foncteur représentable":(["foncteur représentable","foncteurs représentables"],["representable functor","representable functors"]),
        "lisse":(["lisse","lisses"],["smooth"]),
        "propre":(["propre","propres"],["proper"]),
        "propre (morphisme)":(["propre","propres"],["proper"]),
        "radiciel":(["radiciel","radicielle","radiciels","radicielles"],["radicial"]),
        "universellement fermé":(["universellement fermé","universellement fermée"],["universally closed"]),
        "motif":(["motif","motifs"],["motive","motives"]),
        "filtrant":(["filtrant","filtrante","filtrants","filtrantes"],["filtered","filtering","directed"]),
        "corps (commutatif)":(["corps"],["field","fields"]),
        "champ":(["champ","champs"],["stack","stacks"]),
        "anneau de valuation":(["anneau de valuation","anneaux de valuation"],["valuation ring","valuation rings"]),
        "schéma en groupes":(["schéma en groupes","schémas en groupes"],["group scheme","group schemes"]),
        "multiplicité (modulaire)":(["multiplicité modulaire","multiplicités modulaires","multiplicité","multiplicités"],["modular multiplicity","modular multiplicities","multiplicity","multiplicities"]),
        "Chinese limit vocabulary; Korean fibre":(["limite inductive","limites inductives","limite projective","limites projectives","fibre","fibres"],["inductive limit","inductive limits","direct limit","direct limits","inverse limit","inverse limits","projective limit","projective limits","fiber","fibers"]),
    }
    witnesses, hold_summary=[],[]
    for row in hold_rows:
        fr,en=concepts[row["concept"]]
        for lang, terms in [("French",fr),("English",en)]:
            occ=[]
            for term in terms:
                oo=occurrences(phrase_pattern(term),lang)
                for o in oo:witnesses.append(dict(decision_id=row["id"],language_searched=lang,pattern=phrase_pattern(term),sense_status="unreviewed lexical candidate",**o))
                occ.extend(oo)
            hold_summary.append(dict(decision_id=row["id"],language_searched=lang,patterns=json.dumps([phrase_pattern(t) for t in terms],ensure_ascii=False),count=len(occ),status="No language-matching target file in this edition; counts are French/English witnesses only."))
    write_tsv(out / "held_low_searches.tsv",hold_summary,list(hold_summary[0]))
    write_tsv(out / "held_low_concept_witnesses.tsv",witnesses,list(witnesses[0]))
    write_tsv(out / "source_hashes.tsv",[dict(file=k,sha256=v["sha256"]) for k,v in sources.items()],["file","sha256"])
    metadata=dict(utc=datetime.now(timezone.utc).isoformat(), source_files=len(sources), english_components=sum("/english/" in s for s in sources), decisions=len(decisions), decision_confidence_counts=dict(collections.Counter(r["confidence"] for r in decisions)), doubt_decisions=len(doubts), english_doubt_decisions=sum(r["language"]=="en" for r in doubts), glossary_rows=len(glossary), glossary_status_counts=dict(collections.Counter(r["status"] for r in glossary)), candidates=len(candidates), candidate_counts={r["rule_id"]:r["count"] for r in rule_summary}, held_low_record_count=len(hold_rows), held_low_english_records=sum(r["language"] in ("en","all") for r in hold_rows), source_mutations=0, scan_reading_verdicts=0)
    (out/"metadata.json").write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=["# Mechanical terminology inventory", "", "This inventory searches the current TeX and the supplied terminology tables. It assigns no scan reading, translation verdict, or mathematical equivalence and changes no source or correction ledger.", "", "## Precedence supplied by the task", "", "The revision-b standard and decision table govern the English. The revised doubt decisions govern their listed rows. The 115-row glossary supplies decided terms where the standard is silent. Older glossary wording is subordinate to those inputs. Held and low-confidence decisions remain unapplied.", "", "## English candidates", "", "`english_candidates.tsv` gives exact matched text, source line and column, character offsets, file hash, and component printed-page range. Component authority comments provide ranges; they do not establish a printed-page decision. The main reader compares each candidate with the page image.", "", "| Search | Occurrences |", "|---|---:|"]
    lines += [f"| {r['rule_id']} | {r['count']} |" for r in rule_summary]
    lines += ["", "The `fiber` rows are a context inventory; their presence records no proposed replacement. `directed` and `filtered` require the reader's French comparison. The case-sensitive adjective query identifies capitalization candidates. Zero-result searches and their exact regular expressions are preserved in `english_searches.tsv`.", "", "`glossary_exact_searches.tsv` covers every one of the 115 supplied glossary rows. Exact phrase matching is case-insensitive and allows whitespace between words. It does not exhaust morphological or TeX-macro variants. Six glossary search words have revision-b overrides: direct limit, inverse limit, direct system, inverse system, filtering, and noetherian. `glossary_exact_occurrences.tsv` preserves the exact occurrence locators.", "", "## Held and low-confidence records", "", "`held_low_decisions.tsv` preserves the decision text and every original field for four held decision-table rows, six held doubt-table rows, seven low-confidence doubt-table rows, two undecided doubt-table rows, two prose notices, and one additional Chinese representable-functor row whose basis awaits a book check without an explicit held/low label. All those rows name languages outside the three FAC trees (French as printed, corrected French, English). Each row has zero language-matching edition files. `held_low_concept_witnesses.tsv` nevertheless supplies French/English lexical candidates for finding the same named concepts in this edition. Those candidates have no assigned mathematical sense.", "", "The revision-b decision table contains 70 rows: 42 high, 28 medium, zero low. The standard's introductory 67-row/2-low statement describes the earlier version. Its line 225 still calls Chinese limits and Korean fibre low-confidence, while decision-table lines 52 and 56 mark their revised decisions medium. Both records are exposed for the main reader to resolve in OPEN_DECISIONS.md. No English row is involved in that conflict.", "", "## Reproduction", "", "Run the inventory script from the workspace containing `input/` and `FAC_CHECK/`; the optional `--inputs` and `--edition` arguments select other locations. Output paths are relative, and source hashes identify the precise read state. Run it again after source edits to obtain current line numbers. No external editions or translations were consulted."]
    (out/"README.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    low=["# Terminology decisions held or marked low confidence", "", "Prepared as a mechanical draft for the main reader. The decision text below is transcribed exactly from the supplied terminology inputs. No edition source is changed by this inventory. Source locators use the original file's 1-based text line number.", "", "This FAC package has French as printed, corrected French, and English. The held/low rows below name Chinese, Japanese, Korean, Spanish, Brazilian Portuguese, or German. There are zero translation files in any of those named languages in `sources/`. French/English lexical witnesses, including zero-result searches, are recorded in `held_low_searches.tsv` and `held_low_concept_witnesses.tsv`; they permit location without claiming that a word has the decision's mathematical sense.", ""]
    for row in hold_rows:
        low += [f"## {row['id']} — {row['language']} — {row['concept']}", "", f"Flag: {row['flag']}.", "", "Decision wording:", "", "> " + row['decision'], "", "All supplied fields:", "", "```json", json.dumps(json.loads(row['exact_fields_json']),ensure_ascii=False,indent=2), "```", "", "Applicable translation-file locations in this edition: 0. Lexical witnesses: filter `held_low_concept_witnesses.tsv` by this entry's `decision_id`.", ""]
    (out/"TERMINOLOGY_LOW_CONFIDENCE_DRAFT.md").write_text("\n".join(low)+"\n",encoding="utf-8")
    print(json.dumps(metadata,ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
