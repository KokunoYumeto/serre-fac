"""Read-only article-immediately-before-inline-math inventory."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,hashlib,json,re,collections


def table(p,rows,fields=None):
    fields=fields or list(rows[0])
    with p.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter="\t",lineterminator="\n");w.writeheader();w.writerows(rows)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--edition",type=Path,default=Path("FAC_CHECK"))
    ap.add_argument("--output",type=Path,default=Path("FAC_CHECK/run_20261128/terminology/articles_01"))
    args=ap.parse_args();out=args.output;out.mkdir(parents=True,exist_ok=True)
    if (out/"metadata.json").exists():raise SystemExit("Snapshot exists; choose a new directory.")
    pattern=re.compile(r"(?P<article>\b(?:a|an))(?P<separation>\s+(?:(?:\\(?:textit|emph|textbf)\{)\s*)?)(?:\$(?P<dollar_math>(?:\\.|[^$])*?)\$|\\\((?P<paren_math>.*?)\\\))",re.I|re.S)
    rows=[];hashes=[]
    for p in sorted((args.edition/"sources/english/components").glob("*.tex")):
        s=p.read_text();sha=hashlib.sha256(p.read_bytes()).hexdigest();file=p.relative_to(args.edition).as_posix();hashes.append(dict(file=file,sha256=sha))
        # Asterisks and TeX-font wrappers remain in the raw field; leading-token extraction is a separate locator field.
        dollars=[m.start() for m in re.finditer(r"(?<!\\)\$",s)]
        authority=re.search(r"printed pp?\. ([0-9-]+)",s[:500])
        sections=[(m.start(),m.group(1)) for m in re.finditer(r"\\textbf\{(\d+)\.",s)]
        for m in pattern.finditer(s):
            line_start=s.rfind("\n",0,m.start())+1
            if s[line_start:m.start()].lstrip().startswith("%"):
                continue
            if sum(x<m.start() for x in dollars)%2:
                continue
            raw=m.group("dollar_math") if m.group("dollar_math") is not None else m.group("paren_math")
            leading=raw.lstrip()
            letter=re.match(r"(?:\\(?:mathcal|mathfrak|mathbf|mathrm|mathbb|mathsf|mathtt)\s*\{?\s*)?([A-Za-z])",leading)
            macro=re.match(r"\\([A-Za-z]+)",leading)
            article=m.group("article").lower();token=letter.group(1) if letter else "\\"+macro.group(1) if macro else leading[:20]
            status="recorded for context; leading token outside letter-name query"
            expected=""
            if letter:
                expected="an" if token.upper() in "AEFHILMNORSX" else "a"
                status="candidate for article review" if article!=expected else "matches the explicit letter-name query"
            elif macro and macro.group(1) in ("alpha","epsilon","varepsilon","eta","iota","omega","Omega"):
                expected="an";status="candidate for article review" if article!=expected else "matches the explicit Greek-name query"
            rows.append(dict(file=file,source_line=s.count("\n",0,m.start())+1,source_column=m.start()-line_start+1,char_start=m.start(),char_end=m.end(),section=next((v for k,v in reversed(sections) if k<=m.start()),"0"),printed_page_range=authority.group(1) if authority else "",article_exact=m.group("article"),symbol_exact=raw,leading_token=token,query_article=expected,status=status,exact_match=m.group(),following_source=s[m.end():m.end()+100].replace("\n"," "),context_before=s[max(0,m.start()-80):m.start()].replace("\n"," "),source_sha256=sha))
    table(out/"articles_before_math.tsv",rows)
    candidates=[r for r in rows if r["status"]=="candidate for article review"]
    table(out/"article_candidates.tsv",candidates,list(rows[0]))
    table(out/"source_hashes.tsv",hashes)
    counts=collections.Counter(r["status"] for r in rows)
    now=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    meta=dict(utc=now,English_files_read=len(hashes),article_math_occurrences=len(rows),candidate_count=len(candidates),status_counts=dict(counts),source_edits=0,scan_reading_verdicts=0,earlier_snapshot_writes=0)
    (out/"metadata.json").write_text(json.dumps(meta,indent=2)+"\n")
    lines=["# Articles immediately before mathematical symbols", "", now, "", "This mechanical inventory records a/an immediately before inline mathematics, allowing intervening whitespace, a line break, and an opening textit/emph/textbf wrapper. Every result retains the exact article and TeX, following source text, line/column, character offsets, component page range, and file hash. It reads no scan and edits no source.", "", "For the explicit letter-name query, the leading single-letter tokens A, E, F, H, I, L, M, N, O, R, S and X are paired with an; the other single-letter tokens are paired with a. TeX font wrappers are recorded unchanged and separately inspected for their leading letter. Alpha, epsilon, eta, iota and omega macro names are also listed by an explicit query. This query only generates review candidates; it does not assign a source-reading or pronunciation verdict for every mathematical expression.", "", f"Captured occurrences: **{len(rows)}**. Article-review candidates from these exact queries: **{len(candidates)}**.", "", "`articles_before_math.tsv` holds all occurrences. `article_candidates.tsv` contains the candidate rows, or only its header for a zero-result capture. `source_hashes.tsv` identifies the exact text state.", "", "The p.268 no.74 passage identified by the main reader already contains an before the line-broken $\\mathcal O_x$-module in this capture. Other displayed or indirectly introduced symbols are outside the immediate-inline query and receive no claim here.", "", "Re-run inventory_articles.py with a new --output directory for a later capture; an existing metadata file prevents overwriting this snapshot."]
    (out/"README.md").write_text("\n".join(lines)+"\n")
    print(json.dumps(meta,indent=2))


if __name__=="__main__":main()
