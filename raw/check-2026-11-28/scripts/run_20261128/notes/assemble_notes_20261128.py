"""Assemble reviewed note bodies; retain the separate support and review histories."""
from pathlib import Path
from datetime import datetime, timezone
import re, json, hashlib
from note_support_20261128 import save_events
ROOT=Path("FAC_CHECK");BASE=ROOT/"run_20261128/notes_support";INPUTS={}
def read(name):
 raw=(BASE/name).read_bytes();INPUTS[name]={"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()};return raw.decode()
def chapter(text):
 blocks=re.split(r"(?=^## FAC-N)",text,flags=re.M)[1:]
 return "\n\n".join(b.split("\n## ")[0].strip().replace("## FAC-N","### FAC-N",1) for b in blocks)
misprints=read("MISPRINT_NOTES.md")
obs=read("OBSERVATIONS_AND_WITHDRAWALS.md")
withdrawals,own=obs.split("## C. Own verified observations and convention checks",1)
own="## C. Own verified observations and convention checks"+own
ch1=chapter(read("OMITTED_CHAPTER_I.md"));ch2=chapter(read("OMITTED_CHAPTER_II.md"))
ch3=read("OMITTED_CHAPTER_III.md");later=read("LATER_WORK.md");background=read("BACKGROUND_DEPENDENCIES.md")
ctx=read("CONTEXT_MAP.md");intro=[];bodies=[];events=[]
for block in re.split(r"(?=^## )",ctx,flags=re.M)[1:]:
 heading=block.splitlines()[0]
 if re.match(r"## [A-Z]\. ",heading):
  nid=f"FAC-NOTE-G{len(bodies)+1:03d}";title=heading.split(". ",1)[1]
  bodies.append(f"### {nid} — {title}\n\n"+block[len(heading):].strip()+"\n\nAssessment: high confidence in the displayed maps and exact metadata locators. Event: used and rechecked in this run. Manuscript and historical-run claims remain leads without proof certification.\n")
  events.append({"statement_id":nid,"type":"used and rechecked in this run","outcome":title+". Root reviewed the explicit constructions, FAC locators and programme search receipts. Unread manuscript bodies and historical research-run claims remain unverified leads."})
 else:intro.append(block.replace("## ","### ",1).strip())
assert len(bodies)==10
programme="## E. FAC maps into the supplied programme\n\n"+"\n\n".join(intro[:2]+bodies+intro[-1:])
outcomes=json.loads((ROOT/"run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json").read_text())["outcomes"]
table=["## Original correction register: all 42 outcomes\n\nThe statuses reproduce explicit reader declarations. Their exact historical locators and full text are retained in the current French-layer register. C0033 has two separately adjudicated occurrences.\n\n| Original ID | Final status | Note | Explicit declaration |\n|---|---|---|---|"]
for x in outcomes:
 cid=x["correction_id"];ids=[]
 for b in re.split(r"(?=^### FAC-NOTE-)",misprints+"\n"+withdrawals,flags=re.M)[1:]:
  if cid in b or cid[-5:] in b.splitlines()[0]:ids.append(b.split()[1])
 decl=x["selected_explicit_declaration"] or {};reason=decl.get("exact_sentence","").replace("|"," / ")
 table.append(f"| {cid} | {x['explicit_root_status']} | {', '.join(ids) or 'Dated page verdict'} | {reason} |")
parts=["\n".join(table),misprints,withdrawals,
 "## B1. Abbreviated and omitted arguments in Chapter I\n\nThe 74 items retain exact source-span hashes and individual programme searches. The supporting screening table accounts for every lexical candidate.\n\n"+ch1,
 "## B2. Abbreviated and omitted arguments in Chapter II\n\nThe 47 proof items and one scope item retain exact anchors and searches. The support file separately accounts for the direct proofs already printed.\n\n"+ch2,
 ch3,own,later,programme,background]
body="\n\n".join(p.strip() for p in parts)
replacements={
 "The main reviewer owns external-source verification.":"The theorem remains a carried background input; no external proof certification is assigned here.",
 "The matching of these inputs with the complete definition in [17] remains a bibliographic dependency for the root's external-source work.":"The matching with the precise definition in FAC [17] remains a bibliographic background dependency; that external definition was not independently checked.",
 "verification of [17]'s exact definition is deferred to the root's external-source work.":"FAC [17]'s precise definition remains carried background, without an external-text check.",
 "exact external-source certification belongs to root.":"the primary comparisons actually checked are in section D; the analytic inputs remain background.",
 "root handles exact external sources.":"the exact later-work comparisons checked here are in section D.",
 "The historical question in the next paragraph is assigned to root's later-work note, not asserted as a present open question here.":"The historical question is answered by the verified primary-source comparison in L002.",
}
applied=[]
for old,new in replacements.items():
 n=body.count(old)
 if n:body=body.replace(old,new);applied.append({"old":old,"new":new,"count":n})
ids=re.findall(r"^### (FAC-N(?:OTE)?-[A-Za-z0-9-]+)",body,re.M)
assert len(ids)==len(set(ids))
now=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
front=f"""# FAC — editorial and mathematical notes

Assembled {now}. Jean-Pierre Serre, *Faisceaux algébriques cohérents*, Annals of Mathematics (2) 61 (1955), printed pp.197–278.

The **{len(ids)} individually identified notes** below were prepared after the complete page review, second-reading verdicts, three-pass builds and PDF inspection. They leave the source readings fixed. The scan and dated page accounts decide the transcription; the separate mathematical or linguistic reasons below support each retained correction of the print. All 61 current French-difference regions on 42 pages are covered, and all 42 original C-identifiers have an explicit verdict.

## Reading the checks

Every item gives its printed page and numbered location, actual argument or proof requirement, context search and programme comparison. The displayed maps specify object or convention identifications. A targeted proof check verifies its stated step and scope; imported results receive their own carried-background status. The author's probable assertion at the end of no.29 remains unresolved in this audit; OM56 records its required comparison and a concrete limit/product obstruction.

The root reader reviewed all Chapter I and II mathematical bodies and the complete programme map. An independent support review checked those bodies, the first 67 Chapter III notes and all 61 original-slip reasons. A further coverage pass supplied five additional Chapter III items, whose maps and proof obligations were reviewed by the root reader. Accepted repairs are recorded with exact note text and hashes in the retained review receipts. Scan reading was performed by the root reader in one ordered stream. Reading a statement during transcription has not been relabelled a proof check.

## Context corpus and source limits

The supplied context contains its README and two programme files with catalogue metadata and historical run leads. Its research-note directory was absent. Each item reports searches over the actual supplied corpus. A zero result concerns its exact wording query. P means FAC_context/programme/PROGRAMME_STATUS_20261117.md; H means FAC_context/programme/montpellier_manuscripts.html. Entries on HTML line 494 have exact DATA field locators in the search receipts. Historical programme claims are retained as leads without proof certification.

The corrected French source used by these notes has SHA-256 c98dabf53ba458e4c0bb425cd1ac24c6f4be2e59fd47c94a1b2a2c2c1f1a60d1. Source-span hashes and per-item context queries are retained in run_20261128/notes_support. Section D and its register give the 17 retrieved primary sources, their exact statement locators, addresses, byte hashes and pages used. No other FAC edition or translation was consulted.
"""
final=front.strip()+"\n\n"+body+"\n";(ROOT/"NOTES.md").write_text(final)
save_events("PROGRAMME_CONTEXT.events.tsv",events)
(BASE/"NOTES_ASSEMBLY.json").write_text(json.dumps({"utc":now,"note_count":len(ids),"note_ids":ids,"inputs":INPUTS,
 "support_referral_closeouts":applied,"notes_bytes":len(final.encode()),"notes_sha256":hashlib.sha256(final.encode()).hexdigest()},
 ensure_ascii=False,indent=2)+"\n")
print("assembled",len(ids),"notes",len(final.encode()),"bytes")
