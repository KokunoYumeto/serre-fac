"""Build held/low report and a new current literal-candidate capture; no source edits."""
import argparse
import collections
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re


def read_tsv(p):
    with p.open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f,delimiter="\t"))


def table(p,rows,fields=None):
    fields=fields or list(rows[0])
    with p.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter="\t",lineterminator="\n");w.writeheader();w.writerows(rows)


def pat(term):return r"(?<!\w)"+r"\s+".join(re.escape(x) for x in term.split())+r"(?!\w)"


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--edition",type=Path,default=Path("FAC_CHECK"))
    ap.add_argument("--inputs",type=Path,default=Path("input"))
    ap.add_argument("--output",type=Path,default=Path("FAC_CHECK/run_20261128/terminology/final_01"))
    args=ap.parse_args();out=args.output;out.mkdir(parents=True,exist_ok=True)
    if (out/"metadata.json").exists():raise SystemExit("Snapshot already exists; use another output directory.")
    old=args.edition/"run_20261128/terminology"
    records=read_tsv(old/"held_low_decisions.tsv")
    decisions=read_tsv(args.inputs/"DECISIONS_20261119b.tsv")
    doubts=read_tsv(args.inputs/"DOUBT_DECISIONS_20261119.tsv")
    standard=(args.inputs/"STANDARDS_20261119b.md").read_text().splitlines()
    for r in records:
        if r["source_file"].endswith(".tsv"):
            rr=(decisions if r["source_file"].startswith("DECISIONS_") else doubts)[int(r["source_line"])-2]
            assert rr==json.loads(r["exact_fields_json"])
        elif r["source_line"]=="163":
            r["source_line"]="162-163"
            r["decision"]="\n".join(standard[161:163])
            r["exact_fields_json"]=json.dumps({"lines_162_163":r["decision"]},ensure_ascii=False)
        else:
            assert r["decision"]==standard[int(r["source_line"])-1]
    sources={}
    files=sorted((args.edition/"sources/english/components").glob("*.tex"))
    files += [args.edition/f"sources/{x}/fac_body.tex" for x in ("french-diplomatic","french-corrected")]
    for p in files:
        s=p.read_text();sources[p.relative_to(args.edition).as_posix()]={"text":s,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"pages":[(m.start(),m.group(1)) for m in re.finditer(r"printed p\. (\d+)",s)],"sections":[(m.start(),m.group(1)) for m in re.finditer(r"\\textbf\{(\d+)\.",s)]}
    def locate(file,start,end):
        d=sources[file];s=d["text"]
        page=next((v for k,v in reversed(d["pages"]) if k<=start),"")
        sec=next((v for k,v in reversed(d["sections"]) if k<=start),"0")
        authority=re.search(r"printed pp?\. ([0-9-]+)",s[:500])
        return dict(file=file,layer=file.split("/")[1],source_line=s.count("\n",0,start)+1,source_column=start-s.rfind("\n",0,start),char_start=start,char_end=end,section=sec,printed_page_or_range=page or (authority.group(1) if authority else ""),page_basis="source page marker" if page else "component authority range",matched=s[start:end],context_before=s[max(0,start-80):start].replace("\n"," "),context_after=s[end:min(len(s),end+100)].replace("\n"," "),source_sha256=d["sha256"])
    def occurrences(pattern,language=None,flags=re.I,allowed_files=None):
        result=[]
        for file,d in sources.items():
            lang="English" if "/english/" in file else "French"
            if language and language!=lang:continue
            if allowed_files is not None and file not in allowed_files:continue
            for m in re.finditer(pattern,d["text"],flags):
                start=d["text"].rfind("\n",0,m.start())+1
                if d["text"][start:m.start()].lstrip().startswith("%"):
                    continue
                result.append(locate(file,m.start(),m.end()))
        return result
    concepts={
        "corps, champ":(["corps","champ","champs"],["field","fields","stack","stacks"]),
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
    group_ids={k:f"G{i:02d}" for i,k in enumerate(concepts,1)}
    witnesses=[];searches=[];groups={}
    for concept,(fr,en) in concepts.items():
        found=[]
        for lang,terms in (("French",fr),("English",en)):
            n=0
            for term in terms:
                matches=occurrences(pat(term),lang)
                for m in matches:
                    item=dict(group_id=group_ids[concept],concept=concept,language_searched=lang,pattern=pat(term),sense_status="literal lexical occurrence; no mathematical sense assigned",**m)
                    witnesses.append(item);found.append(item)
                n+=len(matches)
            searches.append(dict(group_id=group_ids[concept],concept=concept,language_searched=lang,search_patterns_json=json.dumps([pat(x) for x in terms],ensure_ascii=False),occurrences=n))
        groups[concept]=found
    record_rows=[]
    for r in records:
        rr=dict(r);rr["occurrence_group"]=group_ids[r["concept"]]
        rr["target_language_translation_files"]=0
        for layer in ["french-diplomatic","french-corrected","english"]:rr[layer+"_lexical_occurrences"]=sum(x["layer"]==layer for x in groups[r["concept"]])
        record_rows.append(rr)
    table(out/"held_low_decisions.tsv",record_rows)
    table(out/"held_low_searches.tsv",searches)
    table(out/"held_low_fac_occurrences.tsv",witnesses)
    table(out/"source_hashes.tsv",[dict(file=k,sha256=v["sha256"]) for k,v in sources.items()])

    query_source=old/"ellipsis_01/remaining_standard_searches.tsv"
    queries=read_tsv(query_source)
    old_candidates=read_tsv(old/"ellipsis_01/remaining_standard_candidates.tsv")
    candidates=[];current_queries=[];resolved_contexts=[]
    for q in queries:
        restricted=q["rule"].startswith("cf_") or q["rule"]=="resp_gap_13"
        allowed={x["file"] for x in old_candidates if x["rule"]==q["rule"]} if restricted else None
        flags=0 if q["rule"]=="capitalized_adjective" else re.I
        if q["rule"]=="resp_gap_13":flags |= re.S
        raw_matches=occurrences(q["pattern"],"English",flags,allowed)
        resolved=[]
        if q["rule"]=="resp_gap_13":
            resolved=[m for m in raw_matches if len(re.findall(r"\bresp\.",m["matched"]))==2]
            for m in resolved:
                resolved_contexts.append(dict(rule=q["rule"],resolution="locator paragraph contains both restored resp. tokens",resp_token_count=2,**m))
        matches=[m for m in raw_matches if m not in resolved]
        for m in matches:candidates.append({"rule":q["rule"],"standard_wording":q["standard_wording"],"authority":q["authority"],"status":q["status"],"pattern":q["pattern"],**m})
        current_queries.append({**q,"count":len(matches),"raw_context_matches":len(raw_matches),"resolved_context_matches":len(resolved),"allowed_files_json":json.dumps(sorted(allowed)) if allowed is not None else "all English components"})
    table(out/"remaining_standard_candidates.tsv",candidates)
    table(out/"remaining_standard_searches.tsv",current_queries)
    table(out/"resolved_register_contexts.tsv",resolved_contexts,["rule","resolution","resp_token_count",*list(locate(next(iter(sources)),0,0))])
    byfile=collections.defaultdict(list)
    for r in candidates:byfile[r["file"]].append(r)
    file_rows=[]
    for file,rr in sorted(byfile.items()):file_rows.append(dict(file=file,printed_page_or_range=rr[0]["printed_page_or_range"],rules="; ".join(sorted(set(r["rule"] for r in rr))),source_lines="; ".join(map(str,sorted(set(r["source_line"] for r in rr)))),match_count=len(rr),source_sha256=rr[0]["source_sha256"]))
    table(out/"remaining_standard_candidate_files.tsv",file_rows)
    now=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    relout=out.relative_to(args.edition).as_posix()
    lines=["# Terminology decisions held, low-confidence, or unresolved", "", f"Current FAC locator capture: {now}.", "", "## Scope and application status", "", "This report preserves the exact decision wording and supplied status/confidence fields for every held or low-confidence entry identified in the supplied revision-b materials. It also retains the two undecided Chinese entries and the Chinese representable-functor entry awaiting a book check. No held, low-confidence, or unresolved change was applied by this report.", "", "The supplied FAC source tree contains French as printed, corrected French, and English. Every held/low/unresolved record listed here names Chinese, Japanese, Korean, Spanish, Brazilian Portuguese, or German; the count of FAC translation files in each record's named language is **0**. The relevant `en` and `all` decision rows contain no held or low-confidence entry. French/English lexical occurrence groups below locate the named terms in the actual FAC text without assigning a mathematical sense or prescribing a replacement.", "", "All source occurrences below have exact file/line/column locators and hashes in `"+relout+"/held_low_fac_occurrences.tsv`. They use source-page markers for French and the component's supplied authority range for English. A zero count means zero matches of the explicitly listed lexical queries in this capture.", "", "## Counts and the retained revision-b discrepancy", "", "`DECISIONS_20261119b.tsv` has 70 data rows: 42 high, 28 medium, and 0 low. Four rows contain a hold. `DOUBT_DECISIONS_20261119.tsv` contributes six explicitly held rows, seven explicitly low-confidence rows, two undecided rows, and one additional row whose basis awaits a book check. Two low-confidence prose notices are retained from the standard, giving **22 records** here. Rows appearing in both input tables remain separately identified.", "", "The opening 67-row/2-low count in the standard describes its earlier version. The footer at line 225 calls Chinese limit vocabulary and Korean fibre low-confidence. Revised decision-table lines 52 and 56 each carry confidence `medium`; their exact fields are provided with that footer entry below. This report preserves both records and applies neither language decision to the FAC source trees.", "", "## Record index", "", "| Source locator | Language | Recorded flag | FAC lexical group | French as printed | Corrected French | English |", "|---|---|---|---|---:|---:|---:|"]
    for r in record_rows:lines.append(f"| {r['source_file']}:{r['source_line']} | {r['language']} | {r['flag']} | {r['occurrence_group']} | {r['french-diplomatic_lexical_occurrences']} | {r['french-corrected_lexical_occurrences']} | {r['english_lexical_occurrences']} |")
    lines += ["", "## Exact supplied records", "", "The blocks below reproduce the supplied fields. A confidence/status field absent from an input row remains absent; the report does not create a confidence judgment. Edition counts, edition names, and documentary locators inside those fields are retained as supplied. The tables provide aggregate edition references for these decisions; no additional edition files or line locators have been invented."]
    for r in record_rows:
        obj=json.loads(r["exact_fields_json"])
        lines += ["", f"### {r['source_file']}:{r['source_line']} — {r['language']} — {r['concept']}", "", f"Retained flag: {r['flag']}. FAC occurrence group: **{r['occurrence_group']}**. Translation files in the row's named language: **0**.", "", "```json",json.dumps(obj,ensure_ascii=False,indent=2),"```"]
        if r["source_file"]=="STANDARDS_20261119b.md" and r["source_line"]=="225":
            lines += ["", "The corresponding revised table records retain these edition locators and confidence fields:", "", "```json",json.dumps([{ "source":"DECISIONS_20261119b.tsv:52",**decisions[50]},{"source":"DECISIONS_20261119b.tsv:56",**decisions[54]}],ensure_ascii=False,indent=2),"```"]
    lines += ["", "## FAC lexical occurrence groups", "", "Every row below gives exact observed spelling and source location. The searches include the displayed singular/plural forms only. Source synonyms, formula-only references, and inferred conceptual correspondences are not added to these literal counts."]
    for concept,terms in concepts.items():
        group=group_ids[concept];found=groups[concept]
        lines += ["",f"### {group} — {concept}","", "French queries: "+", ".join("`"+t+"`" for t in terms[0])+".","", "English queries: "+", ".join("`"+t+"`" for t in terms[1])+".",""]
        if not found:
            lines += ["Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**."]
        else:
            lines += ["| File | Source line:column | Printed page or component range | Exact match |", "|---|---|---|---|"]
            for v in found:lines.append(f"| `{v['file']}` | {v['source_line']}:{v['source_column']} | {v['printed_page_or_range']} | `{v['matched']}` |")
    lines += ["", "## Reproduction and later application", "", "The paired machine-readable decision and occurrence files are in `"+relout+"/`. `held_low_decisions.tsv` carries exact source fields and stable input locators; `held_low_searches.tsv` carries every regular expression, including zero-result searches; `held_low_fac_occurrences.tsv` carries exact text positions, matched strings, context, and source hashes. These records support a later separately authorized decision without applying any held choice now.", "", "The accompanying `remaining_standard_candidates.tsv` and `remaining_standard_candidate_files.tsv` are the current lexical/register queries for the main reader's recurrence pass. Context-only matches and the five French respectivement counterparts retain their flags from the earlier inventories; they are not automatically replacement instructions.", "", "The report script writes only this terminology report and a new capture directory. It reads no scans, programme materials, or notes, and edits no edition source or correction ledger."]
    report=args.edition/"TERMINOLOGY_LOW_CONFIDENCE.md"
    report.write_text("\n".join(lines)+"\n",encoding="utf-8")
    metadata={"utc":now,"held_low_records":len(record_rows),"source_files":len(sources),"occurrence_groups":len(groups),"fac_lexical_occurrences":len(witnesses),"remaining_literal_candidates":len(candidates),"candidate_files":len(file_rows),"held_low_changes_applied":0,"source_edits":0,"earlier_snapshot_writes":0,"source_input_hashes":{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [args.inputs/"DECISIONS_20261119b.tsv",args.inputs/"DOUBT_DECISIONS_20261119.tsv",args.inputs/"STANDARDS_20261119b.md"]},"query_source":"run_20261128/terminology/ellipsis_01/remaining_standard_searches.tsv","query_source_sha256":hashlib.sha256(query_source.read_bytes()).hexdigest(),"report":"TERMINOLOGY_LOW_CONFIDENCE.md","report_sha256":hashlib.sha256(report.read_bytes()).hexdigest()}
    (out/"metadata.json").write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+"\n")
    (out/"README.md").write_text("# Current terminology report capture\n\n"+now+"\n\nThe top-level TERMINOLOGY_LOW_CONFIDENCE.md provides the exact held/low records, supplied other-edition locators, and every FAC literal occurrence or zero-query result. This directory preserves the matching data and hashes. Remaining-standard query results are current to this capture and do not overwrite earlier inventories. To create another capture, run build_terminology_report.py with a new --output directory; the top-level report is then updated to that capture. No source files, ledger rows, scans, programme materials, or notes are changed or read beyond the stated source-text inventory.\n",encoding="utf-8")
    print(json.dumps(metadata,ensure_ascii=False,indent=2))


if __name__=="__main__":main()
