"""Apply the final reviewed note-context repairs and append their check events."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, shutil, subprocess, sys

ROOT=Path('FAC_CHECK')
SUP=ROOT/'run_20261128/notes_support'
RECEIPT=SUP/'ROOT_NOTE_LOCATOR_REPAIRS.json'
assert not RECEIPT.exists(), 'This dated repair batch has already been applied.'
sha=lambda b:hashlib.sha256(b).hexdigest()
source_hashes={str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in (ROOT/'sources').rglob('*') if p.is_file()}
prefix=(ROOT/'CHECK_EVENTS.tsv').read_bytes()
changes=[]

def repair(name,note,old,new,reason):
    p=Path('work')/name
    before=p.read_bytes(); text=before.decode()
    assert text.count(old)==1,(note,old)
    text=text.replace(old,new)
    p.write_text(text)
    changes.append(dict(note_id=note,file='scripts/run_20261128/notes/'+name,
                        old=old,new=new,reason=reason,
                        before_sha256=sha(before),after_sha256=sha(text.encode())))

repair('observation_notes_20261128.py','FAC-NOTE-R002',
"add('FAC-NOTE-R002','225','33',",
"add('FAC-NOTE-R002','225','31, Proposition 4',",
'The unit-fraction argument is in no.31 Proposition 4, corrected-source line1131; the earlier no.33 locator was erroneous.')
repair('misprint_notes_20261128.py','FAC-NOTE-M039',
"39:('Coincide → coïncide in the locally free argument','Restore the diaeresis. The two local free-module identifications are compared on their overlap by their transition isomorphism; the displayed bases and their ranks stay unchanged.', ['coïncide','modules projectifs']),",
"39:('Coincide → coïncide in the local rational-function criterion','Restore the diaeresis in the condition that f locally agrees with a rational fraction P/Q whose homogeneous numerator and denominator have the same degree. The map P/Q↦[P/Q]_x sends a local representative to its function germ; choosing that representative gives the inverse germ description, and restrictions preserve its values. The spelling repair leaves this local regularity criterion unchanged.', ['coïncide','fonctions rationnelles','projective']),",
'The occurrence at p.243 no.51, corrected-source line1731, concerns local rational functions. The earlier free-module explanation referred to the wrong argument; the accent correction remains the same.')
repair('misprint_notes_20261128.py','FAC-NOTE-M040',
"40:('Element → élément','The missing initial acute accent occurs in the identification of a function germ with an element of the local ring. Restore élément; the germ and its representing rational function are unchanged.', ['élément','faisceaux']),",
"40:('Element → élément','The missing initial acute accent occurs for an element of O′(n)_x, the module of degree-n homogeneous-function germs. Its representative P/Q has deg P−deg Q=n. On U_i, multiplication P/Q↦t_i^(−n)P/Q identifies this module with O_x; the inverse multiplies a degree-zero representative by t_i^n. Restore élément while retaining the germ, fraction representative and chosen-frame maps.', ['élément','faisceaux','homogène']),",
'The occurrence at p.246 no.54, corrected-source line1809, denotes O′(n)_x. The local-frame maps specify its relationship to O_x; the accent correction remains the same.')
repair('background_notes_20261128.py','FAC-NOTE-D004',
'no.77 smooth corollary, source section beginning line 2973.',
'no.77 begins at source line 2958; its smooth corollary is at lines 3041–3043.',
'Correct the section-start and smooth-corollary locators without changing the stated background inputs.')
repair('background_notes_20261128.py','FAC-NOTE-D006',
'("D006","270, 273–274","75, 78",',
'("D006","269–270, 273–274","75, 78",',
'The Cohen–Macaulay citation at source line2864 occurs on printed269; the subsequent Koszul calculation continues on270.')
repair('background_notes_20261128.py','FAC-NOTE-D008',
'FAC no.76, source lines 2931–2949; the printed subsequent remark at 2953 points to Gröbner, Moderne Algebraische Geometrie, 152.6 and 153.1.',
'FAC no.76, source lines 2931–2949; the principal-ideal associated-prime assertion is at line 2943 and cites [12], p.136, or [9], no.37. The subsequent remark at line 2953 points to Gröbner, Moderne Algebraische Geometrie, 152.6 and 153.1. These are FAC references; their external texts were not retrieved.',
'Locate the exact principal-ideal input and retain the separate subsequent Gröbner reference.')
repair('background_notes_20261128.py','FAC-NOTE-D009',
'of the cited example are carried background.',
'of the stated example are carried background.',
'Describe the author’s example without implying an attached external citation.')
repair('background_notes_20261128.py','FAC-NOTE-D009',
"FAC no.76, its irregular-cone remark and footnote 6 at line 2970: P. Dubreil, Sur la dimension des idéaux de polynômes, J. Math. Pures Appl. 15 (1936), pp.271–283; also Gröbner, §5. These are FAC's references, whose external texts were not retrieved.",
"FAC no.76, Remark (2), source line 2955: the irregular-cone example has no separately attached external citation in FAC. No external text was retrieved for the example. Footnote 6 at line 2970 belongs to the no.77 terminology for varieties k times of the first species; it is not a citation attached to this cone remark.",
'Correct the earlier citation association: the cone is in no.76 Remark (2); the Dubreil footnote concerns no.77 terminology.')

for name in ['misprint_notes_20261128.py','observation_notes_20261128.py','background_notes_20261128.py','assemble_notes_20261128.py']:
    subprocess.run([sys.executable,str(Path('work')/name)],check=True)
    shutil.copyfile(Path('work')/name,ROOT/'scripts/run_20261128/notes'/name)

now=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
assert (ROOT/'CHECK_EVENTS.tsv').read_bytes()==prefix
buf=io.StringIO(newline='')
writer=csv.DictWriter(buf,fieldnames=['statement_id','date','who','type','outcome'],delimiter='\t')
note_ids=list(dict.fromkeys(x['note_id'] for x in changes))
for nid in note_ids:
    reasons=' '.join(x['reason'] for x in changes if x['note_id']==nid)
    writer.writerow(dict(statement_id=nid,date=now,who='GPT-6 Astra; effort not exposed; FAC-20261128-01',
       type='used and rechecked in this run',
       outcome='Corrects the earlier note record: '+reasons+' Exact note text and replacement hashes are in ROOT_NOTE_LOCATOR_REPAIRS.json. No source reading changed.'))
with (ROOT/'CHECK_EVENTS.tsv').open('ab') as f:f.write(buf.getvalue().encode())
assert (ROOT/'CHECK_EVENTS.tsv').read_bytes().startswith(prefix)
assert source_hashes=={str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in (ROOT/'sources').rglob('*') if p.is_file()}
complete=json.loads((SUP/'NOTES_COMPLETE.json').read_text())
notes=(ROOT/'NOTES.md').read_bytes()
complete.update(utc=now,notes_bytes=len(notes),notes_sha256=sha(notes),check_event_rows=len(list(csv.DictReader((ROOT/'CHECK_EVENTS.tsv').open(),delimiter='\t'))))
complete['review_receipts'].append(RECEIPT.name)
(SUP/'NOTES_COMPLETE.json').write_text(json.dumps(complete,ensure_ascii=False,indent=2)+'\n')
RECEIPT.write_text(json.dumps(dict(utc=now,scope='Root accepted the exact locator/context findings of the final note audit. The original scan readings, source trees, old events and editorial verdicts remain intact.',
    changes=changes,note_ids=note_ids,old_check_events_bytes=len(prefix),old_check_events_sha256=sha(prefix),
    appended_check_events=len(note_ids),new_check_events_sha256=sha((ROOT/'CHECK_EVENTS.tsv').read_bytes()),
    final_notes_sha256=sha(notes),source_hashes_unchanged=source_hashes),ensure_ascii=False,indent=2)+'\n')
with (ROOT/'progress.log').open('a') as f:f.write(now+' final note-locator/context audit closed: seven note IDs repaired, prior events preserved, 301 assembled notes, source hashes unchanged.\n')
print(json.dumps(dict(notes=complete['notes_count'],check_events=complete['check_event_rows'],repair_ids=note_ids,notes_sha256=sha(notes))))
