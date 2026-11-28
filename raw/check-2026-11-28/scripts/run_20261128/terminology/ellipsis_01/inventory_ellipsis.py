"""Read-only, immutable ellipsis and remaining-literal-candidate snapshot."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import bisect
import collections
import csv
import hashlib
import json
import re


def write_table(path, rows, fields=None):
    fields=fields or list(rows[0])
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter="\t",lineterminator="\n")
        w.writeheader();w.writerows(rows)


MATH_ENV={"equation","equation*","align","align*","alignat","alignat*","gather","gather*","multline","multline*","eqnarray","eqnarray*","displaymath","math","tikzcd"}
TEXT_MACROS={"text","textrm","textnormal","textit","textbf","textsf","texttt","mbox"}


def syntax_tokens(s):
    """Lexical delimiter/brace tracking; this is not a TeX renderer."""
    rows=[];i=0;comment=False;math=[];braces=[];envs=[];pending_macro=None
    while i<len(s):
        c=s[i]
        if c=="\n":comment=False
        if c=="%" and not comment:
            comment=True
        m=re.match(r"\\(?:ldots|cdots)\b",s[i:]) if c=="\\" else None
        if m:
            before=s[:i].rstrip()
            direct_index=before[-1:] if before[-1:] in "_^" else ""
            parents=[b[0] for b in braces]
            has_index=any(b in ("subscript","superscript") for b in parents) or bool(direct_index)
            math_env=[e for e in envs if e in MATH_ENV]
            context=("comment" if comment else "braced index" if has_index else "inside recognized math delimiters/environment" if math or math_env else "outside recognized math delimiters/environment")
            rows.append({"start":i,"end":i+len(m.group()),"command":m.group(),"is_comment":comment,"lexical_context":context,"index_brace_ancestors":";".join(x for x in parents if x in ("subscript","superscript")),"immediately_preceding_index_character":direct_index,"math_delimiters":";".join(math),"math_environments":";".join(math_env),"text_macro_ancestors":";".join(x for x in parents if x in TEXT_MACROS)})
        if comment:
            i+=len(m.group()) if m else 1;continue
        if c=="\\":
            em=re.match(r"\\(begin|end)\{([^}]+)\}",s[i:])
            if em:
                action,name=em.groups()
                if action=="begin":envs.append(name)
                elif name in envs:
                    pos=len(envs)-1-envs[::-1].index(name);envs=envs[:pos]
                i+=len(em.group());pending_macro=None;continue
            if s[i:i+2] in (r"\[",r"\("):
                math.append(s[i:i+2]);i+=2;continue
            if s[i:i+2] in (r"\]",r"\)"):
                if math:math.pop()
                i+=2;continue
            cm=re.match(r"\\([A-Za-z]+|.)",s[i:],re.S)
            if cm:
                name=cm.group(1)
                pending_macro=name if name in TEXT_MACROS else None
                i+=len(cm.group());continue
        if c=="$":
            token="$$" if s[i:i+2]=="$$" else "$"
            if math and math[-1]==token:math.pop()
            else:math.append(token)
            i+=len(token);continue
        if c=="{":
            j=i-1
            while j>=0 and s[j].isspace():j-=1
            kind="subscript" if j>=0 and s[j]=="_" else "superscript" if j>=0 and s[j]=="^" else pending_macro or "group"
            braces.append((kind,i));pending_macro=None
        elif c=="}":
            if braces:braces.pop()
            pending_macro=None
        elif not c.isspace():pending_macro=None
        i+=1
    return rows


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--edition",type=Path,default=Path("FAC_CHECK"))
    ap.add_argument("--output",type=Path,default=Path("FAC_CHECK/run_20261128/terminology/ellipsis_01"))
    args=ap.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    if (args.output/"metadata.json").exists():raise SystemExit("Snapshot exists; select a new output directory.")
    sources={}
    for p in sorted((args.edition/"sources").rglob("*.tex")):
        s=p.read_text(encoding="utf-8")
        sources[p.relative_to(args.edition).as_posix()]={"text":s,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"pages":[(m.start(),m.group(1)) for m in re.finditer(r"printed p\. (\d+)",s)],"sections":[(m.start(),m.group(1)) for m in re.finditer(r"\\textbf\{(\d+)\.",s)]}
    def locate(file,start,end):
        d=sources[file];s=d["text"]
        page=next((v for k,v in reversed(d["pages"]) if k<=start),"")
        sec=next((v for k,v in reversed(d["sections"]) if k<=start),"0")
        authority=re.search(r"printed pp?\. ([0-9-]+)",s[:500])
        return {"file":file,"layer":file.split("/")[1],"source_line":s.count("\n",0,start)+1,"source_column":start-s.rfind("\n",0,start),"char_start":start,"char_end":end,"section":sec,"printed_page_or_range":page or (authority.group(1) if authority else ""),"page_basis":"printed-page marker" if page else "component authority comment; range only" if authority else "preamble or unmarked source", "matched":s[start:end],"context_before":s[max(0,start-110):start].replace("\n"," "),"context_after":s[end:min(len(s),end+130)].replace("\n"," "),"source_sha256":d["sha256"]}
    ell=[]
    for file,d in sources.items():
        tokens=syntax_tokens(d["text"])
        assert len(tokens)==len(list(re.finditer(r"\\(?:ldots|cdots)\b",d["text"])))
        for token in tokens:
            ell.append({**locate(file,token["start"],token["end"]),**{k:v for k,v in token.items() if k not in ("start","end")}})
    write_table(args.output/"ellipsis_occurrences.tsv",ell)
    ldots=[r for r in ell if r["command"]==r"\ldots"]
    write_table(args.output/"ldots_occurrences.tsv",ldots)
    count=collections.Counter((r["layer"],r["command"],str(r["is_comment"]),r["lexical_context"]) for r in ell)
    summary=[dict(layer=k[0],command=k[1],is_comment=k[2],lexical_context=k[3],count=v) for k,v in sorted(count.items())]
    write_table(args.output/"ellipsis_counts.tsv",summary)
    page_counts=collections.Counter((r["layer"],r["printed_page_or_range"],r["section"],r["command"],str(r["is_comment"])) for r in ell)
    write_table(args.output/"ellipsis_page_section_counts.tsv",[dict(layer=k[0],printed_page_or_range=k[1],section=k[2],command=k[3],is_comment=k[4],count=v) for k,v in sorted(page_counts.items())])

    # Fresh literal searches write only this new snapshot; earlier inventories are untouched.
    rules=[
      ("inductive_limit",r"\binductive\s+limits?\b","direct limit(s)","DECISIONS_20261119b.tsv:8","literal variant",re.I),
      ("projective_limit",r"\bprojective\s+limits?\b","inverse limit(s)","DECISIONS_20261119b.tsv:9","literal variant",re.I),
      ("inductive_system",r"\binductive\s+systems?\b","direct system(s)","DECISIONS_20261119b.tsv:8","literal variant",re.I),
      ("projective_system",r"\bprojective\s+systems?\b","inverse system(s)","DECISIONS_20261119b.tsv:9","literal variant",re.I),
      ("filtered",r"\b(?:filtered|cofiltered)\b","filtering; cofiltering","DECISIONS_20261119b.tsv:14","French comparison required",re.I),
      ("directed",r"\bdirected\b","filtering","DECISIONS_20261119b.tsv:14","French comparison required",re.I),
      ("capitalized_adjective",r"\b(?:Noetherian|Artinian|Henselian|Abelian|Cartesian)\b","lower-case adjective","DECISIONS_20261119b.tsv:11","literal capitalization",0),
      ("terminal_object",r"\bterminal\s+objects?\b","final object","DECISIONS_20261119b.tsv:10","literal variant",re.I),
      ("scholium",r"\bscholium\b|\bscholia\b","scholie","DECISIONS_20261119b.tsv:13","literal variant",re.I),
      ("pullback",r"\bpull-?backs?\b","inverse image","DECISIONS_20261119b.tsv:15","French comparison required",re.I),
      ("british_spelling",r"\b(?:fibre\w*|neighbour\w*|behaviour\w*|centres?|\w+isations?|\w+ising|\w+ised)\b","American spelling","DECISIONS_20261119b.tsv:7","broad lexical query; context only",re.I),
      ("iff",r"\biff\b","if and only if","DECISIONS_20261119b.tsv:17","literal variant",re.I),
      ("unaccented_etale",r"\betale\b","étale","DECISIONS_20261119b.tsv:17","TeX accent context required",re.I),
      ("finitely_generated",r"\bfinitely\s+generated\b","of finite type","GLOSSARY_en_20261119/GLOSSARY_en.tsv:27","French comparison required",re.I),
      ("fiber",r"\bfibers?\b","stalk for fibre of a sheaf at a point; fiber for fibres of morphisms","DECISIONS_20261119b.tsv:12","context inventory only",re.I),
      ("respectively",r"\brespectively\b","resp. where the source has resp.","STANDARDS_20261119b.md, rule 6","compare with register_01 literal source pairs",re.I),
      ("contractions",r"\b[A-Za-z]+(?:n't|'re|'ve|'ll|'d|'m)\b","no contractions","STANDARDS_20261119b.md, English register","formula-context false candidates retained",re.I),
      ("pre_scheme",r"\bpre[- ]schemes?\b","prescheme","DECISIONS_20261119b.tsv:17","literal variant",re.I),
      ("pre_sheaf",r"\bpre[- ](?:sheaf|sheaves)\b","presheaf","GLOSSARY_en_20261119/GLOSSARY_en.tsv:5","literal variant",re.I),
      ("quasicompact",r"\bquasi(?:compact| compact)\b","quasi-compact","DECISIONS_20261119b.tsv:17","literal variant",re.I),
      ("quasicoherent",r"\bquasi(?:coherent| coherent)\b","quasi-coherent","GLOSSARY_en_20261119/GLOSSARY_en.tsv:43","literal variant",re.I),
      ("aspherical",r"\baspherical\b","aspheric","DECISIONS_20261119b.tsv:16","literal variant",re.I),
      ("fundamental_localizer",r"\bfundamental\s+locali[sz]ers?\b","basic localizer","DECISIONS_20261119b.tsv:16","literal variant",re.I),
      ("modeliser",r"\bmodeliser\b","modelizer","DECISIONS_20261119b.tsv:16","literal variant",re.I),
      ("c_f_abbreviation",r"\bc\.f\.","cf.","STANDARDS_20261119b.md, rule 6","literal variant",re.I),
      ("resp_without_period",r"\bresp(?!\.)\b","resp.","STANDARDS_20261119b.md, rule 6","literal variant",re.I),
    ]
    candidates=[];searches=[]
    for rule,pattern,target,authority,status,flags in rules:
        n=0
        for file,d in sources.items():
            if "/english/components/" not in file:continue
            for m in re.finditer(pattern,d["text"],flags):
                line=d["text"].rfind("\n",0,m.start())+1
                if d["text"][line:m.start()].lstrip().startswith("%"):
                    continue
                candidates.append({"rule":rule,"standard_wording":target,"authority":authority,"status":status,"pattern":pattern,**locate(file,m.start(),m.end())});n+=1
        searches.append(dict(rule=rule,pattern=pattern,count=n,standard_wording=target,authority=authority,status=status))
    explicit=[("cf_reference_54","057_",r"compare\s+\\hyperref\[fac:III:2:no:54\]"), ("cf_proposition4","057_",r"compare\s+\\hyperref\[fac:III:2:no:58:prop:4\]"), ("cf_hilbert","061_",r"see\s+\[6\],\s+Chapter\s+VIII,\s+Theorem\s+6\.5"), ("cf_grobner","074_",r"See,\s+for\s+example,\s+W\.~Gröbner"), ("cf_reference9","079_",r"See,\s+for\s+example,\s+\[9\],\s+no\.~24"), ("cf_gap_38","036_",r"others will appear later, notably in nos\.~"), ("cf_gap_69","067_",r"By\s+\\hyperref\[fac:II:4:no:48\]\{no\.~48\}"), ("resp_gap_13","011_",r"Finally, suppose that .*?The sections")]
    for rule,prefix,pattern in explicit:
        n=0
        for file,d in sources.items():
            if "/english/components/" not in file or not Path(file).name.startswith(prefix):continue
            for m in re.finditer(pattern,d["text"],re.I|re.S):
                candidates.append({"rule":rule,"standard_wording":"preserve source abbreviation","authority":"STANDARDS_20261119b.md, rule 6","status":"exact source pair preserved in register_01","pattern":pattern,**locate(file,m.start(),min(m.end(),m.start()+80))});n+=1
        searches.append(dict(rule=rule,pattern=pattern,count=n,standard_wording="preserve source abbreviation",authority="STANDARDS_20261119b.md, rule 6",status="exact source pair preserved in register_01"))
    write_table(args.output/"remaining_standard_candidates.tsv",candidates)
    write_table(args.output/"remaining_standard_searches.tsv",searches)
    byfile=collections.defaultdict(list)
    for r in candidates:byfile[r["file"]].append(r)
    file_rows=[]
    for file,rr in sorted(byfile.items()):
        file_rows.append(dict(file=file,printed_page_or_range=rr[0]["printed_page_or_range"],rules="; ".join(sorted(set(r["rule"] for r in rr))),source_lines="; ".join(str(x) for x in sorted(set(r["source_line"] for r in rr))),match_count=len(rr),source_sha256=rr[0]["source_sha256"]))
    write_table(args.output/"remaining_standard_candidate_files.tsv",file_rows)
    write_table(args.output/"source_hashes.tsv",[dict(file=f,sha256=d["sha256"]) for f,d in sources.items()])
    meta={"utc":datetime.now(timezone.utc).isoformat(),"tex_files_read":len(sources),"ellipsis_count":len(ell),"live_ellipsis_count":sum(not r["is_comment"] for r in ell),"comment_ellipsis_count":sum(r["is_comment"] for r in ell),"live_ldots_count":sum(not r["is_comment"] for r in ldots),"comment_ldots_count":sum(r["is_comment"] for r in ldots),"remaining_standard_candidates":len(candidates),"candidate_files":len(file_rows),"source_mutations":0,"earlier_snapshot_writes":0,"scan_reading_verdicts":0}
    (args.output/"metadata.json").write_text(json.dumps(meta,indent=2)+"\n")
    lines=["# Ellipsis and remaining standard candidates", "", "Immutable mechanical snapshot. No scans were read, no source or ledger was edited, and no earlier inventory was refreshed. Every occurrence retains exact raw source context and a file hash.", "", "## Ellipses", "", "`ellipsis_occurrences.tsv` contains every literal `\\ldots` and `\\cdots` in all three TeX trees, including comments. `ldots_occurrences.tsv` selects the `\\ldots` rows. Comments are explicitly marked. Counts by layer, command and lexical context are in `ellipsis_counts.tsv`; page/section counts are in `ellipsis_page_section_counts.tsv`.", "", "The lexical context labels come from source syntax: braced subscript/superscript ancestors, math delimiters (`$`, `$$`, `\\(`, `\\[`), named math environments, and text-macro ancestors. These labels record where the token occurs in the TeX; they assign neither a prose/mathematical sense nor a typography verdict. No replacement is prescribed. Every lexical-token count was checked against the independent literal regular-expression count.", "", "All live `\\ldots` at capture occur in no. 25, printed p. 218: seven in each French body and seven in English component 023. Four additional `\\ldots` in each French body occur in historical comments on that page. The corresponding contexts and exact source lines are preserved individually.", "", "## Remaining terminology and register searches", "", "`remaining_standard_candidates.tsv` records the current literal matches; `remaining_standard_searches.tsv` records every query including zero counts. `remaining_standard_candidate_files.tsv` provides one row per source file with its rules, line locators and component printed-page range. These are fresh results in this new directory, and the earlier snapshots retain their original bytes.", "", "The citation-word queries are restricted to the seven explicit French/English citation pairs preserved in `register_01`, plus the no. 13 resp. token gap. The broad word respectively includes the five source respectivement counterparts already documented there. The fiber rows are context inventories; the British-spelling query includes its previously documented raising and cited-title hits; the contraction query retains the exact formula hit Q'm. Their presence assigns no replacement.", "", "## Candidate files", "", "| File | Printed-page range | Rules |", "|---|---|---|"]
    lines += [f"| {r['file']} | {r['printed_page_or_range']} | {r['rules']} |" for r in file_rows]
    lines += ["", "## Reproduction", "", "Run `inventory_ellipsis.py` from the workspace. Use a new `--output` directory for another snapshot; an existing metadata file prevents overwriting a completed snapshot. The optional `--edition` argument selects the edition root."]
    (args.output/"README.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(json.dumps(meta,indent=2))


if __name__=="__main__":main()
