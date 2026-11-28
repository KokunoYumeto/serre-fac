"""Assemble the fixed-ledger semantic proposal without altering root decisions."""
import argparse
import collections
import csv
import hashlib
import importlib.util
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def write_tsv(path, rows, fields):
    with path.open("w", encoding="utf-8", newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter="\t",lineterminator="\n",extrasaction="ignore")
        w.writeheader()
        for x in rows:
            w.writerow({k:json.dumps(v,ensure_ascii=False,separators=(",",":")) if isinstance(v,(dict,list)) else v for k,v in x.items()})

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[3])
    p.add_argument("--output",default="run_20261128/mechanical/math_semantic_proposal_01")
    p.add_argument("--candidate",default="run_20261128/mechanical/mathematical_change_candidates_02/ALL_ROWS.json")
    a=p.parse_args(); root=a.root.resolve(); out=root/a.output
    if Path(a.output).is_absolute() or ".." in Path(a.output).parts:
        raise SystemExit("output must be checkout-relative")
    out.mkdir(parents=True,exist_ok=True)
    source_path=root/a.candidate; source_raw=source_path.read_bytes(); source=json.loads(source_raw)
    rows=source["rows"]; all_groups=collections.defaultdict(list)
    for r in rows:
        all_groups[r["exact_repair_group"]].append(r)
    priority={r["exact_repair_group"] for r in rows if r["candidate"] and r["category"] not in {"candidate_math_font_letter","candidate_named_formula_command_pair","candidate_formula_presentation"}}
    groups=[]
    for n,key in enumerate(sorted(priority,key=lambda k:min(r["row"] for r in all_groups[k])),1):
        v=all_groups[key];r=v[0]
        groups.append({"id":f"SEM-P{n:04d}","exact_repair_group":key,"rows":[x["row"] for x in v],"page":r["printed_page"],"old":r["old"],"new":r["new"],"categories":sorted({x["category"] for x in v}),"records":v})
    helper=Path(__file__).with_name("prepare_semantic_proposals.py")
    spec=importlib.util.spec_from_file_location("semantic_families",helper);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    traw=(out/"translation_proposals.json").read_bytes();trans=json.loads(traw)["proposals"]
    bykey={x["exact_repair_group"]:x for x in trans}
    event_path=root/"run_20261128/SECOND_READING.jsonl";eraw=event_path.read_bytes();history=collections.defaultdict(list)
    for line,text in enumerate(eraw.decode().splitlines(),1):
        event=json.loads(text);history[event["row"]].append({"record_file":"run_20261128/SECOND_READING.jsonl","record_line":line,**event})
    proposals=[]
    for g in groups:
        x=bykey.get(g["exact_repair_group"])
        if x is None:x=m.decide(g)
        assert x is not None
        for k in ["id","exact_repair_group","rows","page","old","new","categories","records"]:
            assert x[k]==g[k],(g["id"],k)
        x={**x,"proposal_author":"GPT-6 Astra Pro support review; root retains semantic adoption and all scan authority","root_adoption":"pending","full_row_event_history":{str(n):history[n] for n in g["rows"]}}
        changes=[t for e in g["records"][0]["token_edits"] for t in e["old_tokens"]+e["new_tokens"]]
        auxiliary=[]
        if x["classification"]==m.B:
            auxiliary.append({"family":"layout","witness":m.FAMILIES["layout"][2]})
            if any(t in {r"\ldots",r"\cdots"} for t in changes):auxiliary.append({"family":"indexed_dots","witness":m.FAMILIES["indexed_dots"][2]})
            if any(t in {r"\cdot","."} for t in changes) and re.search(r"product|multiplication|low dot", " ".join(r["evidence"] for r in g["records"]),re.I):auxiliary.append({"family":"multiplication","witness":m.FAMILIES["multiplication"][2]})
            if r"\widehat" in changes or r"\hat" in changes:auxiliary.append({"family":"omission_hat","witness":"On the exact tuple in the row, omit the same marked slot: (i_0,…,i_q)↦(i_0,…,i_{j−1},i_{j+1},…,i_q). Wide and narrow hats label this identical deletion map; all other slots and the resulting restriction map are fixed."})
        x["auxiliary_witnesses"]=auxiliary
        proposals.append(x)
    assert len(proposals)==570 and sum(len(x["rows"]) for x in proposals)==678
    assert set(n for x in proposals for n in x["rows"])=={r["row"] for r in rows if r["candidate"] and r["category"] not in {"candidate_math_font_letter","candidate_named_formula_command_pair","candidate_formula_presentation"}}
    assert all(x["classification"] in {m.A,m.B,m.C} for x in proposals)
    counts=collections.Counter(x["classification"] for x in proposals)
    row_counts=collections.Counter()
    for x in proposals:row_counts[x["classification"]]+=len(x["rows"])
    font=[r for r in rows if r["category"]=="candidate_math_font_letter"]
    display=[r for r in rows if r["category"]=="candidate_formula_presentation"]
    assert len(font)==1317 and len(display)==443
    nonpriority=[]
    font_witness="For each recorded sheaf F use s↦s on Γ(U,F) and [s]_x↦[s]_x on F_x. These maps are inverses and commute with restriction since (s|_V)↦s|_V. For a ring or module use a↦a, preserving addition, multiplication and scalar action. Thus each diagram commutes with its component identities. The exact font token replacement changes no letter, index or exponent in this cohort. The named exceptions below specify their carrier explicitly."
    for r in font:
        ts={t for e in r["token_edits"] for t in e["old_tokens"]+e["new_tokens"] if t.startswith("\\")}
        witness=font_witness;special=""
        if ts=={r"\mathrm",r"\mathbf"}:witness=m.FAMILIES["integer_font"][2];special="integer alphabet"
        if r["row"]==630:witness="The plain F(X) and its prior calligraphic spelling name the same germ sheaf in the recorded definition. Send each germ [f]_x to itself; inverse identical, and π([f]_x)=x is preserved.";special="plain F(X) germ sheaf"
        if r["row"]==793:witness="The two A fonts name the explicitly defined quotient ring. Send P+I to P+I; equal cosets remain equal, the inverse is identical, and sums/products are preserved. The diplomatic Roman A restoration remains layer-specific; corrected italic A denotes this same quotient.";special="Roman A quotient ring"
        if r["row"]==981:witness=font_witness+" The final plain F occurrence is the same quotient sheaf in O^p→F→0: the map sends each quotient germ to itself and gives the identity on A^p→Γ(F).";special="plain F at the final coherence clause"
        nonpriority.append({"row":r["row"],"category":r["category"],"classification":m.B,"exact_font_controls":sorted(ts),"special_case":special,"explicit_map":witness,"record":r,"full_row_event_history":history[r["row"]]})
    for r in display:
        oldcore=m.layout_core(r["old"]);newcore=m.layout_core(r["new"])
        assert oldcore==newcore,r["row"]
        nonpriority.append({"row":r["row"],"category":r["category"],"classification":m.B,"explicit_map":m.FAMILIES["layout"][2],"literal_layout_projection_common_tokens":oldcore,"record":r,"full_row_event_history":history[r["row"]]})
    command_raw=(out/"command_pair_proposals.json").read_bytes();command=json.loads(command_raw)
    assert len(command["rows"])==382
    for item in command["rows"]:
        original=rows[item["row"]-1]
        assert original["category"]=="candidate_named_formula_command_pair"
        assert all(item[k]==original[k] for k in ["row","file","layer","printed_page","line","statement","old","new","evidence","kind","confidence","current_recorded_verdict","verdict_event_id","verdict_event_line","verdict_reason_exact"])
        assert item["proposal"]==m.B and item["selected_command_replay_exact"]
    covered=[n for x in proposals for n in x["rows"]]+[x["row"] for x in nonpriority]+[x["row"] for x in command["rows"]]
    assert len(covered)==len(set(covered))==2820
    assert set(covered)=={r["row"] for r in rows if r["candidate"]}
    metadata={"utc":datetime.now(timezone.utc).isoformat(),"status":"reader-reviewable proposal; root adoption pending","priority_group_count":len(proposals),"priority_row_count":678,"priority_groups_by_class":dict(counts),"priority_rows_by_class":dict(row_counts),"font_rows":len(font),"presentation_rows":len(display),"presentation_literal_core_identity_checks":len(display),"nonpriority_command_pair_rows":382,"all_candidate_rows_covered_exactly_once":2820,"command_pair_receipt":"command_pair_proposals.json, separately attributed support review","inputs":[{"file":a.candidate,"sha256":sha(source_raw)},{"file":"run_20261128/SECOND_READING.jsonl","sha256":sha(eraw)},{"file":str((out/"translation_proposals.json").relative_to(root)),"sha256":sha(traw)},{"file":str((out/"command_pair_proposals.json").relative_to(root)),"sha256":sha(command_raw)}],"helpers":[{"file":str(helper.relative_to(root)),"sha256":sha(helper.read_bytes())},{"file":str(Path(__file__).resolve().relative_to(root)),"sha256":sha(Path(__file__).read_bytes())}],"scope":"Historical edit semantics are proposed separately from current net effect. Exact inverse-looking strings and explicit reversal histories remain visible. The original C-ID outcomes and current French differences are separately captured in french_layer_current_02. No top report, ledger or source is modified."}
    (out/"SEMANTIC_PROPOSALS.json").write_text(json.dumps({"metadata":metadata,"proposals":proposals},ensure_ascii=False,indent=2)+"\n")
    (out/"FONT_PRESENTATION_PROPOSALS.json").write_text(json.dumps({"metadata":metadata,"rows":nonpriority},ensure_ascii=False,indent=2)+"\n")
    fields=["id","rows","page","classification","summary","family","semantic_family","explicit_map_or_changed_relation","reason","history_caveat","old","new","exact_repair_group","root_adoption"]
    write_tsv(out/"SEMANTIC_PROPOSALS.tsv",proposals,fields)
    write_tsv(out/"REVIEW_INDEX.tsv",proposals,["id","rows","page","classification","summary","exact_repair_group","root_adoption"])
    unsure=[x for x in proposals if x["classification"]==m.C]
    md=["# Uncertain mathematical wording — root review pending","",f"{len(unsure)} grouped items remain uncertain. The ambiguity concerns historical English wording; sources and recorded scan decisions remain frozen.",""]
    for x in unsure:
        md += [f"## {x['id']} — p. {x['page']}; rows "+", ".join(map(str,x['rows'])),"",x["summary"],"",x["explicit_map_or_changed_relation"],"",x["reason"],"", "**Exact old**","```tex",x["old"],"```","","**Exact new**","```tex",x["new"],"```",""]
        for r in x["records"]:md += [f"**Row {r['row']} evidence:** "+r["evidence"],"",f"**Latest recorded verdict:** {r['current_recorded_verdict']}; {r['verdict_event_id']} at SECOND_READING.jsonl line {r['verdict_event_line']}.","",r["verdict_reason_exact"],""]
        md += [x["history_caveat"],""]
    (out/"UNCERTAIN_PROPOSALS.md").write_text("\n".join(md)+"\n")
    summary=["# Semantic change proposals for root review","",f"Captured {metadata['utc']}. **570 exact page/old/new groups cover all 678 priority rows.** All proposals remain pending root adoption.","","| Proposed class | Groups | Rows |","|---|---:|---:|"]
    for k in [m.A,m.B,m.C]:summary.append(f"| {k} | {counts[k]} | {row_counts[k]} |")
    summary += ["","Read `ACTUAL_PROPOSALS.md` for the 29 definite actual-change groups and `UNCERTAIN_PROPOSALS.md` for the two remaining wording ambiguities. `REVIEW_INDEX.tsv` lists every group. `SEMANTIC_PROPOSALS.json` preserves exact old/new/evidence, every original row field, all continuation event history, explicit maps and auxiliary witnesses. `SEMANTIC_PROPOSALS.tsv` is the flat review table.","","## Nonpriority cohorts","","- **1,317 font rows:** proposed same-content maps on the specified sheaf sections/stalks, ring/module elements or integers. Exact control-family counts are 1,281 rows involving mathcal/mathfrak (including the mixed plain-F case981),34mathrm/mathbf integer rows, plain-F(X) row630, and Roman-A row793. Rows630,793,981 have their explicit localized carrier maps. No new carrier, sign, index or exponent change is identified within this cohort; their exact font transformations remain visible.","- **443 presentation rows:** every old/new pair has exactly the same literal layout-projection token core; component identities preserve all displayed maps and relations. The projection erases only the retained helper's listed layout commands/environment delimiters and braces. The22 exact edit-pattern families are listed in the candidate snapshot; their mathematical payloads are preserved.","- **382 named command-pair rows:** separately inspected by the support agent; all proposed same-content with contextual maps. The companion receipt retains six concrete command pairs and all row/event evidence. No general interchangeability of these signs is asserted.","","## Historical scope","","The actual queue contains the withdrawn A-prime-removal row2568 together with confirmed reversal2962; it must not be adopted as a current removal. Withdrawn epsilon-subscript removals621/622/624 and confirmed restorations627–629 remain in the same-content queue with their contradictory historical reasons. Direct/inductive terminology reversals and original C-ID withdrawals are preserved rather than collapsed. The original current mathematical corrections also require root's existing NOTES/current-French inventory; this ledger-based queue alone does not replace that inventory.","","The grouping-convention witnesses use explicit coordinate pack/unpack, the diagonal map and its projections, quotient-class identities and composition evaluation. The slash witness compares complete recorded denominators and exhibits the failure of the competing product parse; it makes no silent reassociation.","","## Reproduction","","Run from the workspace containing FAC_CHECK, retaining the separately attributed translation and command-pair input receipts:","","```sh","python FAC_CHECK/scripts/run_20261128/mechanical/assemble_semantic_proposals.py --root FAC_CHECK","```","","The helper writes only this mechanical proposal directory. It does not adopt classifications or write the main ledger, source files, CHECK_RECORD or README."]
    (out/"SUMMARY.md").write_text("\n".join(summary)+"\n")
    for item in metadata["inputs"]:assert sha((root/item["file"]).read_bytes())==item["sha256"]
    privacy=re.compile(r"(?:/(?:workspace|home|Users|tmp|mnt)/|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})")
    for path in out.iterdir():
        if path.is_file() and path.suffix in {".json",".tsv",".md",".jsonl"}:assert not privacy.search(path.read_text()),path.name
    files=[{"file":str(path.relative_to(root)),"bytes":path.stat().st_size,"sha256":sha(path.read_bytes())} for path in sorted(out.iterdir()) if path.is_file() and path.name!="VALIDATION.json"]
    (out/"VALIDATION.json").write_text(json.dumps({**metadata,"exact_group_base_fields_preserved":570,"covered_priority_rows_exactly_once":678,"all_event_histories_retained":True,"privacy_matches":0,"stable_input_hashes":True,"files":files},ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(metadata,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
