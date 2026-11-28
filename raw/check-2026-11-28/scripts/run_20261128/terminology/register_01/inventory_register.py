"""Capture literal register candidates without source or earlier-snapshot writes."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import bisect
import collections
import csv
import hashlib
import json
import re


def table(path, rows, fields=None):
    fields = fields or list(rows[0])
    with path.open("w", encoding="utf-8", newline="") as f:
        writer=csv.DictWriter(f,fieldnames=fields,delimiter="\t",lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--edition",type=Path,default=Path("FAC_CHECK"))
    ap.add_argument("--output",type=Path,default=Path("FAC_CHECK/run_20261128/terminology/register_01"))
    args=ap.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    if (args.output/"metadata.json").exists():
        raise SystemExit("Snapshot already exists; select a new output directory.")
    source={}
    paths=sorted((args.edition/"sources/english/components").glob("*.tex"))
    paths += [args.edition/"sources/french-corrected/fac_body.tex"]
    for p in paths:
        s=p.read_text(encoding="utf-8")
        source[p.relative_to(args.edition).as_posix()]={"text":s,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"sections":[(m.start(),int(m.group(1))) for m in re.finditer(r"\\textbf\{(\d+)\.",s)],"pages":[(m.start(),m.group(1)) for m in re.finditer(r"printed p\. (\d+)",s)]}
    def locate(file,start,end):
        d=source[file];s=d["text"]
        section=next((v for pos,v in reversed(d["sections"]) if pos<=start),0)
        page=next((v for pos,v in reversed(d["pages"]) if pos<=start),"")
        authority=re.search(r"printed pp?\. ([0-9-]+)",s[:500])
        return {"file":file,"line":s.count("\n",0,start)+1,"column":start-s.rfind("\n",0,start),"char_start":start,"char_end":end,"section":section,"printed_page_or_range":page or (authority.group(1) if authority else ""),"page_basis":"source printed-page marker" if page else "component authority comment; range only","matched":s[start:end],"excerpt":s[max(0,start-105):min(len(s),end+180)].replace("\n"," "),"sha256":d["sha256"]}
    def matches(pattern,language=None,flags=re.I):
        rows=[]
        for file,d in source.items():
            lang="English" if "/english/" in file else "French"
            if language and lang!=language: continue
            for m in re.finditer(pattern,d["text"],flags):
                line_start=d["text"].rfind("\n",0,m.start())+1
                if d["text"][line_start:m.start()].lstrip().startswith("%"):
                    continue
                rows.append({"language":lang,**locate(file,m.start(),m.end())})
        return rows
    resp=matches(r"\brespectively\b|\brespectivement\b|\bresp\.")
    table(args.output/"resp_occurrences.tsv",resp)
    counts=collections.defaultdict(collections.Counter)
    for r in resp:counts[r["section"]][r["language"]+":"+r["matched"].lower()]+=1
    cf_occ=matches(r"\bcf\.")
    for r in cf_occ:counts[r["section"]][r["language"]+":cf."]+=1
    section_counts=[{"section":k,**{column:v[column] for column in ["French:resp.","French:respectivement","English:resp.","English:respectively","French:cf.","English:cf."]}} for k,v in sorted(counts.items())]
    table(args.output/"section_counts.tsv",section_counts)
    pairs=[]
    for section in sorted(counts):
        fr=[r for r in resp if r["section"]==section and r["language"]=="French"]
        en=[r for r in resp if r["section"]==section and r["language"]=="English"]
        if len(fr)!=len(en):continue
        for i,(f,e) in enumerate(zip(fr,en),1):
            pairs.append({"section":section,"ordinal":i,"alignment_basis":"same numbered section; equal token counts; ordinal pairing only", "status":"candidate; no scan verdict",**{"French_"+k:v for k,v in f.items() if k!="language"},**{"English_"+k:v for k,v in e.items() if k!="language"}})
    table(args.output/"resp_candidate_pairs.tsv",pairs)
    table(args.output/"cf_occurrences.tsv",cf_occ)
    # Every pair below has a shared, explicitly written citation target in one numbered section.
    # This records the two literal source forms; it makes no image-reading decision.
    specifications=[
        ("cf-expansion",59, "057_", r"compare\s+\\hyperref\[fac:III:2:no:54\]", r"cf\. n\\textsuperscript\{o\} 54", "no. 54"),
        ("cf-expansion",59, "057_", r"compare\s+\\hyperref\[fac:III:2:no:58:prop:4\]", r"cf\. Proposition 4", "Proposition 4"),
        ("cf-expansion",63, "061_", r"see\s+\[6\],\s+Chapter\s+VIII,\s+Theorem\s+6\.5", r"cf\. \[6\], Chap\. VIII, th\. 6\.5", "[6], VIII, 6.5"),
        ("cf-expansion",76, "074_", r"See,\s+for\s+example,\s+W\.~Gröbner", r"Cf\. par exemple W\. Gröbner", "Gröbner; Moderne Algebraische Geometrie; 152.6 and 153.1"),
        ("cf-expansion",81, "079_", r"See,\s+for\s+example,\s+\[9\],\s+no\.~24", r"Cf\. \[9\], n\\textsuperscript\{o\} 24", "[9], no. 24"),
        ("cf-token-gap",38, "036_", r"others will appear later, notably in nos\.~", r"cf\. n\\textsuperscript\{os\} 48, 57 notamment", "nos. 48 and 57"),
        ("cf-token-gap",69, "067_", r"By\s+\\hyperref\[fac:II:4:no:48\]\{no\.~48\}", r"cf\. n\\textsuperscript\{o\} 48", "no. 48"),
    ]
    cf_pairs=[]
    french="sources/french-corrected/fac_body.tex"
    for kind,section,prefix,en_pat,fr_pat,target in specifications:
        english=next(p for p in source if Path(p).name.startswith(prefix))
        em=list(re.finditer(en_pat,source[english]["text"],re.I))
        fm=[m for m in re.finditer(fr_pat,source[french]["text"],re.I) if locate(french,m.start(),m.end())["section"]==section]
        if len(em)!=1 or len(fm)!=1:raise ValueError((kind,section,target,len(em),len(fm)))
        e=locate(english,em[0].start(),em[0].end());f=locate(french,fm[0].start(),fm[0].end())
        cf_pairs.append({"kind":kind,"section":section,"shared_literal_citation_target":target,"alignment_basis":"same numbered section and explicit citation target; exact patterns recorded", "status":"candidate; no scan verdict","English_pattern":en_pat,"French_pattern":fr_pat,**{"French_"+k:v for k,v in f.items()},**{"English_"+k:v for k,v in e.items()}})
    table(args.output/"cf_candidate_pairs.tsv",cf_pairs)
    # The section-13 count gap is exposed with its literal paired source sentence.
    en13=next(p for p in source if Path(p).name.startswith("011_"))
    pattern=r"Finally, suppose that .*?The sections"
    m=re.search(pattern,source[en13]["text"],re.S)
    if not m:raise ValueError("Section 13 locator not found")
    gap=[{"language":"English",**locate(en13,m.start(),m.end())}]
    gap += [r for r in resp if r["language"]=="French" and r["section"]==13]
    table(args.output/"section13_resp_count_gap.tsv",gap)
    literal_rules=[
        ("contractions",r"\b[A-Za-z]+(?:n't|'re|'ve|'ll|'d|'m)\b","no contractions", "STANDARDS_20261119b.md, English register"),
        ("pre_scheme",r"\bpre[- ]schemes?\b","prescheme","DECISIONS_20261119b.tsv:17"),
        ("pre_sheaf",r"\bpre[- ](?:sheaf|sheaves)\b","presheaf","GLOSSARY_en_20261119/GLOSSARY_en.tsv:5"),
        ("quasicompact",r"\bquasi(?:compact| compact)\b","quasi-compact","DECISIONS_20261119b.tsv:17"),
        ("quasicoherent",r"\bquasi(?:coherent| coherent)\b","quasi-coherent","GLOSSARY_en_20261119/GLOSSARY_en.tsv:43"),
        ("aspherical",r"\baspherical\b","aspheric","DECISIONS_20261119b.tsv:16"),
        ("fundamental_localizer",r"\bfundamental\s+locali[sz]ers?\b","basic localizer","DECISIONS_20261119b.tsv:16"),
        ("modeliser",r"\bmodeliser\b","modelizer","DECISIONS_20261119b.tsv:16"),
        ("c_f_abbreviation",r"\bc\.f\.","cf.","STANDARDS_20261119b.md, rule 6"),
        ("resp_without_period",r"\bresp(?!\.)\b","resp.","STANDARDS_20261119b.md, rule 6"),
    ]
    coverage=[];additional=[]
    for rule,pattern,word,authority in literal_rules:
        found=matches(pattern,"English")
        coverage.append({"rule":rule,"pattern":pattern,"count":len(found),"standard_wording":word,"authority":authority})
        additional += [{"rule":rule,**r} for r in found]
    sans=matches(r"\bsans\s+doute\b","French")
    coverage.append({"rule":"sans_doute_source","pattern":r"\bsans\s+doute\b","count":len(sans),"standard_wording":"probably","authority":"DECISIONS_20261119b.tsv:16"})
    additional += [{"rule":"sans_doute_source",**r} for r in sans]
    table(args.output/"additional_literal_rule_coverage.tsv",coverage)
    table(args.output/"additional_literal_occurrences.tsv",additional,["rule", "language",*list(locate(en13,0,0))])
    hashes=[{"file":f,"sha256":d["sha256"]} for f,d in source.items()]
    table(args.output/"source_hashes.tsv",hashes)
    meta={"utc":datetime.now(timezone.utc).isoformat(),"files_read":len(source),"source_mutations":0,"earlier_inventory_writes":0,"scan_images_read":0,"resp_token_counts":dict(collections.Counter(r["language"]+":"+r["matched"].lower() for r in resp)),"cf_token_counts":dict(collections.Counter(r["language"] for r in cf_occ)),"ordinal_resp_pairs":len(pairs),"respectively_to_resp_candidate_pairs":sum(r["English_matched"].lower()=="respectively" and r["French_matched"].lower()=="resp." for r in pairs),"respectively_to_respectivement_candidate_pairs":sum(r["English_matched"].lower()=="respectively" and r["French_matched"].lower()=="respectivement" for r in pairs),"cf_expansion_pairs":sum(r["kind"]=="cf-expansion" for r in cf_pairs),"cf_token_gap_pairs":sum(r["kind"]=="cf-token-gap" for r in cf_pairs),"additional_literal_rule_occurrences":len(additional)}
    (args.output/"metadata.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=["# Register and abbreviation candidates", "", "This is a new mechanical snapshot. It leaves the earlier terminology snapshots unchanged. Every source locator has a SHA-256, line, column and character offsets. No image was read and no editorial verdict was assigned.", "", "## Respectively and resp.", "", "`resp_occurrences.tsv` lists every literal English respectively/resp. and French respectivement/resp. occurrence. `resp_candidate_pairs.tsv` pairs those tokens by ordinal within the same numbered section, only where the counts agree. The pairing is navigation evidence for the main reader. The source heading number supplies the section key; French page markers and English authority comments supply the respective page locators.", "", f"At capture, {meta['respectively_to_resp_candidate_pairs']} pairs have English respectively and French resp.; {meta['respectively_to_respectivement_candidate_pairs']} pairs have English respectively and French respectivement. The five full-word French occurrences are in nos. 8, 14, 28, 35 and 73. Their exact wording is retained in the inventory.", "", "No. 13 has two French resp. tokens and no English resp./respectively token. `section13_resp_count_gap.tsv` supplies both French contexts and the English sentence with the same named sheaves and section lists. Its candidate status makes no reading or translation decision.", "", "## cf. and aligned citation words", "", "`cf_candidate_pairs.tsv` records five explicit citation-word pairs and two cf. token gaps. Each has the same numbered section and the same written citation target:", "", "| No. | French printed page | English locator | French reference |", "|---|---:|---|---|"]
    for r in cf_pairs:lines.append(f"| {r['section']} | {r['French_printed_page_or_range']} | {Path(r['English_file']).name}, line {r['English_line']} | {r['shared_literal_citation_target']} |")
    lines += ["", "The broader English words see and compare were not treated as replacement candidates. The citation forms in no. 20 (Compare [7], VI, 6.10), no. 58 (Compare no. 48, Lemma 1), no. 62 (See also [6], VIII, §4), the introduction's two see references, no. 41's see also [15], no. 4, and no. 77's See also Gröbner have literal French Comparer/Voir counterparts in the inspected source. All 81 French cf. tokens and all current English cf. tokens are retained in `cf_occurrences.tsv`; `section_counts.tsv` exposes the seven-token difference by section.", "", "## Additional literal rule coverage", "", "The prior inventory covered the limit/system pair, filtered/cofiltered/directed, the five capitalized adjectives, terminal object, scholium, pullback, British spelling candidates, iff, etale, finitely generated and fiber contexts. This snapshot adds the two preserved abbreviations and searches for contractions, pre-scheme, pre-sheaf, quasicompact/quasi compact, quasicoherent/quasi coherent, aspherical, fundamental localizer, modeliser, c.f., resp without its period, and the French source phrase sans doute. Every exact regular expression and its count appears in `additional_literal_rule_coverage.tsv`.", "", "Register rules concerning on/nous, sentence structure, emphasis, and unexplained additions require the main reader's source comparison. This mechanical search assigns no replacements for those rules.", "", "## Reproduction", "", "Run `inventory_register.py` from the workspace with a new `--output` subdirectory. The script refuses to overwrite an existing metadata snapshot. It writes only its output directory, never the edition sources, ledger, or earlier terminology inventories."]
    (args.output/"README.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(json.dumps(meta,ensure_ascii=False,indent=2))


if __name__=="__main__":main()
