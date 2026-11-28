"""Append reviewed note events once, preserving every historical event byte."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv, io, json, hashlib, re
ROOT=Path("FAC_CHECK"); BASE=ROOT/"run_20261128/notes_support"
FIELDS=["statement_id","date","who","type","outcome"]
NAMES=["MISPRINT_NOTES.events.tsv","CHAPTER_I_CHECK_EVENTS_PROPOSED.tsv",
 "OMITTED_CHAPTER_II_CHECK_EVENTS.proposed.tsv","OMITTED_CHAPTER_III.events.tsv",
 "OBSERVATIONS_AND_WITHDRAWALS.events.tsv","LATER_WORK.events.tsv",
 "PROGRAMME_CONTEXT.events.tsv","BACKGROUND_DEPENDENCIES.events.tsv"]
def sha(raw):return hashlib.sha256(raw).hexdigest()
def key(row):return tuple(row[f] for f in ["statement_id","type","outcome"])
path=ROOT/"CHECK_EVENTS.tsv";before=path.read_bytes()
old=list(csv.DictReader(io.StringIO(before.decode()),delimiter="\t"))
seen={key(row) for row in old}; additions=[]; inputs=[]
for name in NAMES:
 raw=(BASE/name).read_bytes();rows=list(csv.DictReader(io.StringIO(raw.decode()),delimiter="\t"))
 assert all(set(row)==set(FIELDS) for row in rows),name
 inputs.append({"file":name,"rows":len(rows),"sha256":sha(raw)})
 for row in rows:
  if key(row) not in seen:additions.append(row);seen.add(key(row))
now=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
for nid,outcome in [
 ("FAC-NOTE-I-OM11","Root reviewed and completed the reverse quotient-topology implication: a section chart through every lift of W lies in the open inverse image and gives an open quotient chart contained in W."),
 ("FAC-NOTE-I-OM22","Root retained the coherent ambient H hypothesis before the image and quotient-kernel applications; source corollary lines 402–404 supplies it."),
 ("FAC-NOTE-I-OM47","Root checked Y empty separately: concentration forces the zero sheaf, and restriction is the unique isomorphism on zero cochain and cohomology groups. The cover construction applies to nonempty Y."),
 ("FAC-N-II-41-D","Root checked the wedge-pairing rectangle 0<=p,q<=m and zero extension outside it, using exterior-power vanishing and no.66; the reversal gives total degree 2m-n.")]:
 row={"statement_id":nid,"date":now,"who":"GPT-6 Astra; effort not exposed; FAC-20261128-01; root review",
      "type":"used and rechecked in this run","outcome":outcome}
 if key(row) not in seen:additions.append(row);seen.add(key(row))
stream=io.StringIO(newline="");writer=csv.DictWriter(stream,fieldnames=FIELDS,delimiter="\t")
writer.writerows(additions);after=before+stream.getvalue().encode()
assert after[:len(before)]==before
path.write_bytes(after)
notes=(ROOT/"NOTES.md").read_text()
ids=re.findall(r"^### (FAC-N(?:OTE)?-[A-Za-z0-9-]+)",notes,re.M)
allrows=old+additions
missing=sorted(set(ids)-{row["statement_id"] for row in allrows})
assert not missing,missing
assert len(ids)==301 and len(ids)==len(set(ids))
source=ROOT/"sources/french-corrected/fac_body.tex"
assert sha(source.read_bytes())=="c98dabf53ba458e4c0bb425cd1ac24c6f4be2e59fd47c94a1b2a2c2c1f1a60d1"
rootqueries=json.loads((BASE/"ROOT_NOTE_CONTEXT_SEARCHES.json").read_text())["queries"]
rootids={q["note_id"] for q in rootqueries}
expected={i for i in ids if re.match(r"FAC-NOTE-(M|R|O|P3|L|D)\d*",i) and not i.startswith("FAC-NOTE-I-")}
assert expected.issubset(rootids),sorted(expected-rootids)
receipt={"utc":now,"historical_rows_preserved":len(old),"appended_rows":len(additions),
 "total_rows":len(allrows),"before_sha256":sha(before),"after_sha256":sha(after),
 "historical_prefix_bytes":len(before),"historical_prefix_preserved":True,"inputs":inputs,
 "note_count":len(ids),"all_note_ids_have_events":not missing,
 "event_type_counts":dict(Counter(row["type"] for row in allrows)),
 "root_context_note_ids":len(rootids),"source_unchanged":True}
(BASE/"CHECK_EVENT_MERGE.json").write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({k:receipt[k] for k in ["historical_rows_preserved","appended_rows","total_rows","note_count","all_note_ids_have_events"]}))
