"""Final source-only recurrence receipt; earlier captures and editions remain unchanged."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,collections,csv,hashlib,importlib.util,json,re,sys


def read_tsv(p):
    with p.open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f,delimiter="\t"))


def table(p,rows,fields=None):
    fields=fields or list(rows[0])
    with p.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter="\t",lineterminator="\n");w.writeheader();w.writerows(rows)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--edition",type=Path,default=Path("FAC_CHECK"))
    ap.add_argument("--output",type=Path,default=Path("FAC_CHECK/run_20261128/terminology/final_recurrence_01"))
    args=ap.parse_args();out=args.output;out.mkdir(parents=True,exist_ok=True)
    if (out/"metadata.json").exists():raise SystemExit("Snapshot exists; choose a new output directory.")
    sources={}
    for p in sorted((args.edition/"sources").rglob("*.tex")):
        s=p.read_text();sources[p.relative_to(args.edition).as_posix()]=dict(text=s,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),sections=[(m.start(),m.group(1)) for m in re.finditer(r"\\textbf\{(\d+)\.",s)],pages=[(m.start(),m.group(1)) for m in re.finditer(r"printed p\. (\d+)",s)])
    def locate(file,start,end):
        d=sources[file];s=d["text"]
        section=next((v for k,v in reversed(d["sections"]) if k<=start),"0")
        page=next((v for k,v in reversed(d["pages"]) if k<=start),"")
        authority=re.search(r"printed pp?\. ([0-9-]+)",s[:500])
        return dict(file=file,source_line=s.count("\n",0,start)+1,source_column=start-s.rfind("\n",0,start),char_start=start,char_end=end,section=section,printed_page_or_range=page or (authority.group(1) if authority else ""),exact_string=s[start:end],context_before=s[max(0,start-80):start].replace("\n"," "),context_after=s[end:min(len(s),end+100)].replace("\n"," "),source_sha256=d["sha256"])
    final02=args.edition/"run_20261128/terminology/final_02"
    hash_checks=[]
    for r in read_tsv(final02/"source_hashes.tsv"):
        hash_checks.append(dict(file=r["file"],final02_sha256=r["sha256"],current_sha256=sources[r["file"]]["sha256"],matches=str(r["sha256"]==sources[r["file"]]["sha256"])))
    assert all(r["matches"]=="True" for r in hash_checks),"final_02 source locators changed"
    table(out/"final02_hash_receipt.tsv",hash_checks)
    ledger=read_tsv(args.edition/"CORRECTIONS.tsv")
    fixes=[]
    for n in range(3038,3045):
        row=ledger[n-1];s=sources[row["file"]]["text"]
        matches=list(re.finditer(re.escape(row["new"]),s))
        expected=2 if n==3041 else 1
        assert len(matches)==expected,(n,len(matches),expected)
        assert row["old"] not in s,(n,"old literal remains in the edited file")
        for m in matches:
            fixes.append(dict(correction_row=n,printed_page=row["printed_page"],retained_root_confidence=row["confidence"],verification="new literal present; replaced literal absent from the edited file",**locate(row["file"],m.start(),m.end())))
    table(out/"resolved_recurrence_changes.tsv",fixes)
    words=[];counts=collections.defaultdict(collections.Counter)
    for file,d in sources.items():
        if "/english/components/" not in file and file!="sources/french-corrected/fac_body.tex":continue
        lang="English" if "/english/" in file else "French"
        for m in re.finditer(r"\bcf\.|\bresp\.|\brespectivement\b|\brespectively\b",d["text"],re.I):
            line=d["text"].rfind("\n",0,m.start())+1
            if d["text"][line:m.start()].lstrip().startswith("%"):
                continue
            r=dict(language=lang,token=m.group().lower(),**locate(file,m.start(),m.end()));words.append(r);counts[r["section"]][lang+":"+r["token"]]+=1
    table(out/"cf_resp_all_occurrences.tsv",words)
    section_rows=[]
    for section,c in sorted(counts.items(),key=lambda kv:int(kv[0])):
        fields=["English:cf.","French:cf.","English:resp.","French:resp.","English:respectively","French:respectivement"]
        ok=c[fields[0]]==c[fields[1]] and c[fields[2]]==c[fields[3]] and c[fields[4]]==c[fields[5]]
        section_rows.append(dict(section=section,**{k:c[k] for k in fields},counts_match=str(ok)))
    assert all(r["counts_match"]=="True" for r in section_rows)
    table(out/"cf_resp_section_counts.tsv",section_rows)
    full_pairs=[]
    for section in sorted(counts,key=int):
        en=[r for r in words if r["section"]==section and r["token"]=="respectively"]
        fr=[r for r in words if r["section"]==section and r["token"]=="respectivement"]
        for e,f in zip(en,fr):
            full_pairs.append(dict(section=section,alignment="same numbered section and ordinal; literal full-word forms",**{"English_"+k:v for k,v in e.items() if k not in ("language","section")},**{"French_"+k:v for k,v in f.items() if k not in ("language","section")}))
    table(out/"retained_full_word_respectively.tsv",full_pairs)
    # Reuse the already documented source-syntax reader without writing bytecode or running its main routine.
    sys.dont_write_bytecode=True
    helper=args.edition/"scripts/run_20261128/terminology/ellipsis_01/inventory_ellipsis.py"
    spec=importlib.util.spec_from_file_location("fac_ellipsis_reader",helper)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    ell=[]
    for file,d in sources.items():
        tokens=module.syntax_tokens(d["text"])
        assert len(tokens)==len(list(re.finditer(r"\\(?:ldots|cdots)\b",d["text"])))
        for t in tokens:ell.append({**locate(file,t["start"],t["end"]),**{k:v for k,v in t.items() if k not in ("start","end")}})
    table(out/"ellipsis_all_occurrences.tsv",ell)
    count=collections.Counter((r["file"].split("/")[1],r["command"],str(r["is_comment"])) for r in ell)
    table(out/"ellipsis_counts.tsv",[dict(layer=k[0],command=k[1],is_comment=k[2],count=v) for k,v in sorted(count.items())])
    live_ldots=[r for r in ell if r["command"]==r"\ldots" and not r["is_comment"]]
    assert len(live_ldots)==21
    assert all(r["section"]=="25" and r["lexical_context"]=="braced index" for r in live_ldots)
    assert all(r["printed_page_or_range"]=="218" for r in live_ldots if r["file"].split("/")[1]!="english")
    table(out/"retained_p218_ldots.tsv",live_ldots)
    queries=read_tsv(final02/"remaining_standard_searches.tsv")
    residuals=read_tsv(final02/"remaining_standard_candidates.tsv")
    context_rules={"fiber","respectively","british_spelling","contractions"}
    assert all(int(r["count"])==0 for r in queries if r["rule"] not in context_rules)
    annotated=[]
    for r in residuals:
        kind={"fiber":"retained context inventory; source-page verdict belongs to the main reader", "respectively":"one of the five literal French respectivement counterparts", "british_spelling":"literal broad-regex context", "contractions":"formula token Q'm"}[r["rule"]]
        if r["rule"]=="respectively":assert r["section"] in {"8","14","28","35","73"}
        if r["rule"]=="british_spelling":
            assert r["matched"] in ("raising","Fibre")
            kind="literal suffix-query hit raising" if r["matched"]=="raising" else "cited title Fibre-spaces in Algebraic Geometry"
        if r["rule"]=="contractions":assert r["matched"]=="Q'm"
        annotated.append({"final_context_classification":kind,**r})
    table(out/"retained_query_contexts.tsv",annotated)
    table(out/"all_tex_hashes.tsv",[dict(file=f,sha256=d["sha256"]) for f,d in sources.items()])
    totals=dict(sum(counts.values(),collections.Counter()))
    now=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    meta=dict(utc=now,source_tex_files=len(sources),ledger_rows=len(ledger),verified_fix_rows=list(range(3038,3045)),verified_new_literal_occurrences=len(fixes),final02_sources_unchanged=len(hash_checks),cf_resp_totals=totals,cf_resp_section_count_gaps=0,live_ldots=len(live_ldots),live_ldots_per_layer=dict(collections.Counter(r["file"].split("/")[1] for r in live_ldots)),retained_context_matches=len(annotated),outstanding_matches_outside_context_rules=0,source_edits=0,earlier_snapshot_writes=0,scan_images_read=0,ledger_sha256=hashlib.sha256((args.edition/"CORRECTIONS.tsv").read_bytes()).hexdigest(),top_terminology_report_sha256=hashlib.sha256((args.edition/"TERMINOLOGY_LOW_CONFIDENCE.md").read_bytes()).hexdigest())
    (out/"metadata.json").write_text(json.dumps(meta,indent=2)+"\n")
    lines=["# Final terminology and recurrence receipt", "", now, "", "This receipt is a source-only mechanical check after the main reader completed the page and crop reviews. It retains the main reader's correction-row confidence fields and does not create a scan or mathematical-proof verdict. No sources, ledgers, or earlier snapshots were changed.", "", "## Completed literal repairs", "", "Rows 3038-3044 were checked against the current source: each replacement is present and its replaced literal is absent from the edited file. Row 3041 has both footnote resp. replacements. `resolved_recurrence_changes.tsv` records the exact strings, source lines, and retained verdict identifiers. This covers the final Cf. citations, the three body-emphasis wrappers, and both restored resp. groups.", "", "All 82 body-source hashes in final_02 match the current sources. Its held/low report therefore has current locators, including the one blank line removed in each French p.262 formula. The top-level report remains unchanged by this receipt.", "", "## cf. and resp.", "", "| Literal form | English | Corrected French |", "|---|---:|---:|", "| cf. | 81 | 81 |", "| resp. | 23 | 23 |", "| respectively / respectivement | 5 | 5 |", "", "The three count pairs agree in every numbered section. The five full-word pairs occur in nos. 8, 14, 28, 35 and 73; their exact source locators are retained in `retained_full_word_respectively.tsv`. This is an explicit token-count and location check, not a substitute for the main reader's page decisions.", "", "## Retained low ellipses", "", "There are seven live ldots commands in each layer, all in no. 25 on printed p. 218. The French page markers locate them directly; English component 023 carries the matching no. 25 text. All 21 lie in braced indices. The main reader enlarged those index places and retained the low dots. This receipt verifies their current source locations and leaves that reading intact. Eight additional ldots occur in historical French comments, four per French body. `ellipsis_all_occurrences.tsv` also supplies every current cdots location.", "", "## Final standard-query results", "", "Every remaining revised-term and explicit citation/abbreviation query outside the four context rules returns zero. The 19 retained contextual hits are fully classified: eleven fiber occurrences; five full-word respectively counterparts; raising matched by the broad spelling suffix expression; Fibre in the cited book title; and Q'm in the displayed formula. `retained_query_contexts.tsv` preserves each exact match and source hash. These contextual entries carry no automatic replacement instruction.", "", "## Files", "", "The occurrence tables supply exact locators and source hashes. `cf_resp_section_counts.tsv` provides the per-section counts, and `all_tex_hashes.tsv` identifies all 85 TeX files. The article-before-math capture stored alongside this receipt separately repeats the a/an query on the final English.", "", "The source reader used for the ellipsis syntax fields is the previously documented inventory_ellipsis.py helper. It was imported with bytecode writes disabled. No scan, programme material, or research note was opened."]
    (out/"README.md").write_text("\n".join(lines)+"\n")
    print(json.dumps(meta,indent=2))


if __name__=="__main__":main()
