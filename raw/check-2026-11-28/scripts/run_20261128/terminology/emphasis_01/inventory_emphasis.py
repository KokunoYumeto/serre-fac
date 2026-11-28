"""Read-only body-emphasis navigation and candidate query pairs; no scan decisions."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,collections,hashlib,json,re


def read_tsv(p):
    with p.open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f,delimiter="\t"))


def table(p,rows,fields=None):
    fields=fields or list(rows[0])
    with p.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter="\t",lineterminator="\n");w.writeheader();w.writerows(rows)


def close_brace(s,opening):
    n=1;i=opening+1
    while i<len(s) and n:
        if s[i]=="\\":
            m=re.match(r"\\(?:[A-Za-z]+|.)",s[i:],re.S)
            if m:i+=len(m.group());continue
        if s[i]=="{":n+=1
        elif s[i]=="}":n-=1
        i+=1
    if n:raise ValueError("unclosed source brace")
    return i


def comment_ranges(s):
    result=[]
    for m in re.finditer(r"%[^\n]*",s):
        n=0;i=m.start()-1
        while i>=0 and s[i]=="\\":n+=1;i-=1
        if n%2==0:result.append((m.start(),m.end()))
    return result


def blank_ranges(s,ranges):
    chars=list(s)
    for start,end in ranges:
        chars[start:end]=["\n" if c=="\n" else " " for c in s[start:end]]
    return "".join(chars)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--edition",type=Path,default=Path("FAC_CHECK"))
    ap.add_argument("--inputs",type=Path,default=Path("input"))
    ap.add_argument("--output",type=Path,default=Path("FAC_CHECK/run_20261128/terminology/emphasis_01"))
    args=ap.parse_args();out=args.output;out.mkdir(parents=True,exist_ok=True)
    if (out/"metadata.json").exists():raise SystemExit("Snapshot exists; use a new output directory.")
    paths=sorted((args.edition/"sources/english/components").glob("*.tex"))
    paths += [args.edition/f"sources/{x}/fac_body.tex" for x in ("french-diplomatic","french-corrected")]
    sources={};all_spans=[]
    for p in paths:
        s=p.read_text();file=p.relative_to(args.edition).as_posix();comments=comment_ranges(s)
        sections=[(m.start(),m.group(1)) for m in re.finditer(r"\\textbf\{(\d+)\.",s)]
        pages=[(m.start(),m.group(1)) for m in re.finditer(r"printed p\. (\d+)",s)]
        bibliography=re.search(r"\\textsc\{Bibliographie\}|\\begin\{thebibliography\}",s)
        spans=[]
        for m in re.finditer(r"\\(textit|emph|textbf|textsc|underline)\{",s):
            end=close_brace(s,m.end()-1);content=s[m.end():end-1]
            kind="body emphasis"
            if any(a<=m.start()<b for a,b in comments):kind="comment"
            elif m.group(1) in ("textbf","textsc"):kind="heading or statement-label macro; excluded"
            elif bibliography and m.start()>=bibliography.start():kind="bibliography; excluded"
            elif content in ("Printed in U.S.A.","Note"):kind="front matter or label; excluded"
            spans.append(dict(file=file,start=m.start(),end=end,argument_start=m.end(),argument_end=end-1,macro=m.group(1),exact_content=content,classification=kind))
        for r in spans:
            if any(q["classification"]=="heading or statement-label macro; excluded" and q["start"]<r["start"]<q["end"] for q in spans):r["classification"]="inside heading or label; excluded"
        excluded=comments+[(r["start"],r["end"]) for r in spans if r["classification"]!="body emphasis"]
        for m in re.finditer(r"\\label\{",s):excluded.append((m.start(),close_brace(s,m.end()-1)))
        for m in re.finditer(r"\\hyperref\[[^\]]*\]",s):excluded.append((m.start(),m.end()))
        for m in re.finditer(r"\\addcontentsline\{",s):
            end=close_brace(s,m.end()-1)
            for _ in range(2):
                while end<len(s) and s[end].isspace():end+=1
                if end<len(s) and s[end]=="{":end=close_brace(s,end)
            excluded.append((m.start(),end))
        sources[file]=dict(text=s,visible=blank_ranges(s,excluded),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),sections=sections,pages=pages,spans=spans)
        all_spans += spans
    def locate(file,start,end):
        d=sources[file];s=d["text"]
        section=next((v for k,v in reversed(d["sections"]) if k<=start),"0")
        page=next((v for k,v in reversed(d["pages"]) if k<=start),"")
        authority=re.search(r"printed pp?\. ([0-9-]+)",s[:500])
        return dict(file=file,source_line=s.count("\n",0,start)+1,source_column=start-s.rfind("\n",0,start),char_start=start,char_end=end,section=section,printed_page_or_range=page or (authority.group(1) if authority else ""),exact_string=s[start:end],context_before=s[max(0,start-80):start].replace("\n"," "),context_after=s[end:min(len(s),end+100)].replace("\n"," "),source_sha256=d["sha256"])
    inventory=[]
    for r in all_spans:inventory.append({"macro":r["macro"],"classification":r["classification"],**locate(r["file"],r["argument_start"],r["argument_end"])})
    table(out/"emphasis_spans.tsv",inventory)
    dictionaries={}
    for fn,field in [("FAC_context/glossary/GLOSSARY_SGA_EN_UNIFIED.tsv","english"),("GLOSSARY_en_20261119/GLOSSARY_en.tsv","rendering")]:
        for line,r in enumerate(read_tsv(args.inputs/fn),2):dictionaries[r["french"].lower()]=(r[field],f"{fn}:{line}")
    dictionaries["limite inductive"]=("direct limit","DECISIONS_20261119b.tsv:8")
    dictionaries["filtrant"]=("filtering","DECISIONS_20261119b.tsv:14")
    # Explicit search pairs supplement the exact glossary keys, without assigning a translation verdict.
    queries={
      "même":"same","fermé":"closed","complète":"complete","induit":"induced","induite":"induced","anneaux":"rings","modules":"modules","groupes abéliens":"abelian groups","filtrante":"filtering","l'ensemble":"set","famille":"family","composée":"composite","constante":"constant","projections":"projections","n'est pas":"not","ne contient pas nécessairement":"does not necessarily contain","puissance":"power","analytiques":"analytic","définition":"definition","toute":"every","libre":"free","libres":"free","virtuel":"virtual","finis":"finite","plus fin":"finer","plus fine":"finer","régulière":"regular","gradué":"graded","homogène":"homogeneous","contravariants":"contravariant"}
    for fr,en in queries.items():dictionaries.setdefault(fr,(en,"explicit literal query pair for navigation; no translation verdict"))
    def occurrence_list(file,term,section):
        s=sources[file]["visible"];pattern=r"(?<!\w)"+r"\s+".join(re.escape(x) for x in term.split())+r"(?!\w)"
        return [m for m in re.finditer(pattern,s,re.I) if locate(file,m.start(),m.end())["section"]==section]
    def ancestors(file,start,end):return [x["macro"] for x in sources[file]["spans"] if x["classification"]=="body emphasis" and x["argument_start"]<=start and x["argument_end"]>=end]
    frfile="sources/french-corrected/fac_body.tex"
    comparison=[];candidates=[];seen=set()
    for span in sources[frfile]["spans"]:
        if span["classification"]!="body emphasis":continue
        term=span["exact_content"]
        if "\\" in term or "$" in term or not re.search(r"\w",term):continue
        entry=dictionaries.get(term.lower())
        if entry is None:continue
        en,authority=entry
        if any(x in en for x in (";","/","(","[")):continue
        frloc=locate(frfile,span["argument_start"],span["argument_end"]);sec=frloc["section"]
        english_files=[f for f,d in sources.items() if "/english/components/" in f and any(v==sec for _,v in d["sections"])]
        fmatches=occurrence_list(frfile,term,sec)
        ordinal=next((i for i,m in enumerate(fmatches) if m.start()==span["argument_start"] and m.end()==span["argument_end"]),None)
        for enfile in english_files:
            ematches=occurrence_list(enfile,en,sec)
            selected=[];basis=""
            if len(fmatches)==len(ematches) and ordinal is not None:
                selected=[ematches[ordinal]];basis="same section; equal literal-term counts; same ordinal"
            elif len(ematches)==1:
                selected=ematches;basis="same section; unique English query occurrence; French counts differ"
            elif ematches and not any(ancestors(enfile,m.start(),m.end()) for m in ematches):
                selected=ematches;basis="same section; every English query occurrence lacks an enclosing emphasis macro; positional pairing unresolved"
            for em in selected:
                e=locate(enfile,em.start(),em.end());style=ancestors(enfile,em.start(),em.end())
                item=dict(French_query=term,English_query=en,query_source=authority,alignment_basis=basis,French_literal_count=len(fmatches),English_literal_count=len(ematches),English_emphasis_macros=";".join(style),**{"French_"+k:v for k,v in frloc.items()},**{"English_"+k:v for k,v in e.items()})
                comparison.append(item)
                key=(frloc["char_start"],enfile,e["char_start"])
                if not style and key not in seen:candidates.append(item);seen.add(key)
    table(out/"literal_emphasis_comparisons.tsv",comparison)
    table(out/"missing_English_emphasis_candidates.tsv",candidates, list(comparison[0]))
    table(out/"source_hashes.tsv",[dict(file=k,sha256=v["sha256"]) for k,v in sources.items()])
    # Fresh cf/resp residue search in this snapshot only.
    previous=args.edition/"run_20261128/terminology/final_01"
    rules=[r for r in read_tsv(previous/"remaining_standard_searches.tsv") if r["rule"] in ("respectively","resp_gap_13") or r["rule"].startswith("cf_")]
    recurrence=[];search_counts=[]
    for r in rules:
        allowed=None if r["allowed_files_json"]=="all English components" else set(json.loads(r["allowed_files_json"]))
        n=0
        for file,d in sources.items():
            if "/english/components/" not in file or (allowed is not None and file not in allowed):continue
            for m in re.finditer(r["pattern"],d["visible"],re.I|re.S):
                recurrence.append(dict(rule=r["rule"],status="literal residue; no scan verdict",**locate(file,m.start(),m.end())));n+=1
        search_counts.append(dict(rule=r["rule"],pattern=r["pattern"],count=n))
    table(out/"cf_resp_residue.tsv",recurrence)
    table(out/"cf_resp_search_counts.tsv",search_counts)
    now=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    meta=dict(utc=now,source_files=len(sources),body_emphasis_spans=sum(r["classification"]=="body emphasis" for r in inventory),all_recorded_spans=len(inventory),literal_comparisons=len(comparison),missing_English_emphasis_candidates=len(candidates),source_edits=0,scan_images_read=0,earlier_snapshot_writes=0,cf_resp_residue=len(recurrence))
    (out/"metadata.json").write_text(json.dumps(meta,indent=2)+"\n")
    lines=["# Body-emphasis candidate navigation", "", now, "", "This mechanical snapshot records exact body-emphasis spans in the current French and English. It reads no scans and assigns no reading, translation, or typography verdict. It edits no source or earlier inventory.", "", "`emphasis_spans.tsv` inventories textit, emph, underline, textbf and textsc arguments. Headings and statement-label macros, comment occurrences, front matter, and bibliography titles are explicitly excluded from body candidate matching. Label identifiers and contents-list source syntax are masked only for searches; every reported string and locator comes from the unchanged source bytes.", "", "The candidate matcher uses exact glossary keys and explicitly recorded literal query pairs in the same numbered section. It reports the exact pairing rule and literal counts. Equal-count ordinal pairing is shown separately from an unresolved section-level pairing. An English occurrence is flagged only when no recorded enclosing body-emphasis macro contains that occurrence. A candidate does not establish that the English occurrence translates the French emphasis span; the main reader checks that correspondence against the print.", "", "## Candidates", "", "| French printed page / no. | French exact emphasized string | English exact candidate | English component : line | Pairing |", "|---|---|---|---|---|"]
    for r in candidates:lines.append(f"| {r['French_printed_page_or_range']} / {r['French_section']} | `{r['French_exact_string']}` | `{r['English_exact_string']}` | {Path(r['English_file']).name}:{r['English_source_line']} | {r['alignment_basis']} |")
    lines += ["", "The full rows in `missing_English_emphasis_candidates.tsv` add exact French/English source lines and columns, offsets, surrounding strings, and source hashes. `literal_emphasis_comparisons.tsv` also records the query pairs already enclosed by an English emphasis macro. Macro counts alone are not used as candidate evidence: a French statement can divide italic text into several groups around its formulas.", "", "## cf./resp. recurrence", "", "`cf_resp_residue.tsv` records the current remaining matches of the earlier exact citation patterns and respectively queries. Its section-level resp. query preserves the earlier no. 13 paragraph locator. The five full-word French respectivement counterparts remain contextual matches. `cf_resp_search_counts.tsv` includes zero-result queries. No broader see/compare search is used.", "", "## Reproduction", "", "Run inventory_emphasis.py with a new --output directory for a later immutable capture. Existing metadata prevents overwriting this snapshot."]
    (out/"README.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(json.dumps(meta,indent=2))


if __name__=="__main__":main()
