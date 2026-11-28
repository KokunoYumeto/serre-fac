"""Materialize the root reader's final mathematical and completion decisions."""
from pathlib import Path
from datetime import datetime, timezone
import ast, csv, hashlib, io, json, re

ROOT=Path('FAC_CHECK')
BASE=ROOT/'run_20261128'
SUP=BASE/'notes_support'
OUT=BASE/'mechanical'
TARGET=BASE/'REPORT_DECISIONS.json'
assert not TARGET.exists(), 'Reader decisions already exist.'
sha=lambda b:hashlib.sha256(b).hexdigest()
now=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
rows=list(csv.DictReader((ROOT/'CORRECTIONS.tsv').open(),delimiter='\t'))
assert len(rows)==3047
diffs=json.loads((OUT/'french_layer_current_02/differences.json').read_text())['differences']
assert len(diffs)==61
tree=ast.parse((ROOT/'scripts/run_20261128/notes/misprint_notes_20261128.py').read_text())
reasons=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='reasons' for t in n.targets))
note_text=(SUP/'MISPRINT_NOTES.md').read_text()
selected=[3,4,5,9,10,13,14,15,18,19,20,21,22,29,37,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,61]
row_links={10:[363],29:[638,639],46:[1445,1449],47:[1446,1450],48:[1447,1451],49:[1448,1452],50:[1461,1462],52:[1561,1562],53:[3019,3020],54:[1673,1675],59:[1775,1776],61:[1811,1815]}
changes=[]
for n in selected:
    d=diffs[n-1];nid=f'FAC-NOTE-M{n:03d}'
    heading=re.search(r'^### '+re.escape(nid)+r' — p\.\d+, no\.([^:]+):',note_text,re.M)
    assert heading,nid
    title,reason,_=reasons[n]
    linked=row_links.get(n,[])
    source_status='Retained correction of the printed mathematical statement'
    if linked:source_status+='; related audit operations are listed by row'
    else:source_status+=' already present in the supplied corrected edition'
    changes.append(dict(id=nid,printed_page=d['printed_page'],statement='no.'+heading.group(1),rows=linked,
        description=title+'. '+reason+' '+source_status+'. Exact printed/corrected strings and the scan verdict are in NOTES.md, '+nid+'.',
        original_c_ids=d['original_c_ids'],difference_id=d['difference_id']))

def add(identifier,page,statement,numbers,description):
    changes.append(dict(id=identifier,printed_page=page,statement=statement,rows=numbers,description=description))

add('FAC-MATH-OPEN-MEMBERSHIP',218,'no.25, Lemma 2(a)',[476,477,505],
    'Restore membership in W_j in all three layers. The inclusion W_j→closure(W_j), x↦x, only has its inverse on W_j. For W_j=(0,1) in the paracompact space R, 0 belongs to the closure and does not belong to W_j. The former added closure changes this printed condition; the retained page verdict restores the open-set condition.')
add('FAC-MATH-CONDITION-B-PRIME',222,'no.29, condition (b′)',[611],
    'Restore the missing condition label (b′) to its displayed limit condition. The formula map is the identity; the reference assignment now sends the printed label to that exact formula. Included as a mathematical reference repair, with every limit group and map retained.')
add('FAC-MATH-CONDITION-A-PRIME',223,'no.30, Proposition 1(a)',[2568,2962],
    'The final English citation and hyperlink target are condition (A′). Row2568 removed the prime and was withdrawn; row2962 restores it. The assignment from this citation occurrence to the A′ anchor is explicit. FAC-N-II-30-A checks the equivalence of the descending-chain and minimal-member formulations by the same closed-set order; the reference restoration asserts no mathematical separation of those formulations. Both historical operations remain recorded.')
add('FAC-MATH-RATIONAL-DENOMINATOR',232,'no.40, Proposition 4 proof',[741],
    'Render h as not identically zero. Multiplication z↦hz on K(V) has inverse z↦z/h for this nonzero rational function, and sends the relation equations for f_i=g_i/h to the equations for g_i. On A¹ at0, 1/t=1/t uses h=t, which vanishes at0; a regular denominator nonzero at0 would imply h=tg and hence h(0)=0. The former nowhere-zero wording excludes this actual common-denominator construction.')
for number,page,statement,module in [(1747,271,'no.76, principal-ideal argument','A/(f)'),(1842,277,'no.81, hyperplane multiplication','M_x')]:
    add('FAC-MATH-ASSOCIATED-'+str(number),page,statement,[number],
        'Specify associated primes of '+module+'. For each nonzero z in the module, ψ_z:A→N sends a↦az; its prime kernels form the collection used in the argument. The old historical wording primes of identifies the same kernels by the identity map. The broader collection of containing primes already differs in A=K[u,v]_(u,v): Ass(A/(u))={(u)}, while (u,v) also contains (u). This English qualification is included as a substantive scope clarification; the recorded translation verdict remains confirmed. It assigns no single forced denotation to the old ambiguous English phrase.')
changes.sort(key=lambda x:(x['printed_page'],x['id']))
assert len(changes)==40

proposal_path=OUT/'math_semantic_proposal_01/SEMANTIC_PROPOSALS.json'
proposals=json.loads(proposal_path.read_text())['proposals']
actual=[p for p in proposals if p['classification']=='a_actual_mathematical_change']
same=[p for p in proposals if p['classification']=='b_same_content_explicit_map']
uncertain=[p for p in proposals if p['classification']=='c_uncertain']
assert len(actual)==29 and len(same)==539 and {n for p in uncertain for n in p['rows']}=={1747,1842}
listed={n for c in changes for n in c['rows']}
assert {n for p in actual for n in p['rows']}.issubset(listed)
adoption={
 'utc':now,'reader':'GPT-6 Astra; effort not exposed; FAC-20261128-01','status':'complete',
 'scope':'Final report classification; no source, scan verdict or historical ledger operation is altered.',
 'proposal_sha256':sha(proposal_path.read_bytes()),'corrections_sha256':sha((ROOT/'CORRECTIONS.tsv').read_bytes()),
 'historical_priority_groups':570,'historical_priority_rows':678,
 'adopted_actual_group_ids':[p['id'] for p in actual],
 'adopted_same_content_group_ids':[p['id'] for p in same],
 'wording_adoptions':[dict(proposal_id=p['id'],rows=p['rows'],decision='Include as an explicit associated-prime scope clarification; the identity on historical annihilator kernels and the larger containing-prime example preserve the two old wording interpretations.') for p in uncertain],
 'nonpriority_adoption':{'font_rows':1317,'presentation_rows':443,'command_pair_rows':382,
    'reason':'Adopt the exhibited carrier, coordinate, section, quotient-class and diagram identity maps, together with exact command replay and layout-token witnesses. The source-specific maps and ranges are retained in the proposal files. No blanket interchangeability of typography or terminology is asserted.'},
 'exact_witness_exclusions':227,'all_ledger_rows_accounted':3047,
 'original_slip_math_note_ids':[f'FAC-NOTE-M{n:03d}' for n in selected],
 'original_slip_same_carrier_note_ids':[f'FAC-NOTE-M{n:03d}' for n in range(1,62) if n not in selected],
 'top_report_items':40,
 'historical_restorations':[
   {'rows':[2568,2962],'result':'Final A′ reference restored; earlier removal withdrawn. The closed-set order equivalence is retained in FAC-N-II-30-A.'},
   {'rows':[621,622,624,627,628,629],'result':'Final ε_x restored. On germs the abbreviated and indexed labels name [f]_x↦[f|Y]_x, with identical kernel inclusion. These rows remain in the presentation-history register; no mathematical change is assigned to the map itself.'}],
 'reading_basis':'Root read the actual-change queue and its exact maps, all 52 same-content witness families, the specific grouping-convention witnesses, the six command-pair maps and their contextual isomorphisms, the two wording ambiguities, and all 61 current misprint notes. Root performed every scan page and second reading in the ordered visual stream. The support agent supplied the mechanical row coverage, exact token witnesses and complete historical event associations.',
 'references':['math_semantic_proposal_01/VALIDATION.json','math_semantic_proposal_01/SEMANTIC_PROPOSALS.json','math_semantic_proposal_01/FONT_PRESENTATION_PROPOSALS.json','math_semantic_proposal_01/command_pair_proposals.json','french_layer_current_02/differences.json','notes_support/ROOT_NOTE_LOCATOR_REPAIRS.json'],
 'mathematical_changes':changes}
(OUT/'MATHEMATICAL_CHANGE_DECISIONS.json').write_text(json.dumps(adoption,ensure_ascii=False,indent=2)+'\n')

old_events=(ROOT/'CHECK_EVENTS.tsv').read_bytes()
buffer=io.StringIO(newline='')
writer=csv.DictWriter(buffer,fieldnames=['statement_id','date','who','type','outcome'],delimiter='\t')
writer.writerow(dict(statement_id='FAC-MATHEMATICAL-CHANGE-REGISTER',date=now,who='GPT-6 Astra; effort not exposed; FAC-20261128-01',type='used and rechecked in this run',
 outcome='Root adopted the explicit semantic maps for the complete 3047-row screen, including 29 actual-change groups and the two associated-prime qualifications, and reconciled them with all61 current French-difference notes. The top report has40 grouped mathematical or reference items. Historical reversals remain explicit. This is a review and classification event; it does not assign an independent proof to every printed statement. Record: run_20261128/mechanical/MATHEMATICAL_CHANGE_DECISIONS.json.'))
with (ROOT/'CHECK_EVENTS.tsv').open('ab') as f:f.write(buffer.getvalue().encode())
assert (ROOT/'CHECK_EVENTS.tsv').read_bytes().startswith(old_events)
complete=json.loads((SUP/'NOTES_COMPLETE.json').read_text())
complete['utc']=now;complete['check_event_rows']=len(list(csv.DictReader((ROOT/'CHECK_EVENTS.tsv').open(),delimiter='\t')))
(SUP/'NOTES_COMPLETE.json').write_text(json.dumps(complete,ensure_ascii=False,indent=2)+'\n')

outcomes=json.loads((OUT/'french_layer_current_02/original_c_id_outcomes.json').read_text())['outcomes']
verdicts=[]
for x in outcomes:
    decl=x['selected_explicit_declaration'];assert decl
    verdicts.append(dict(id=x['correction_id'],printed_page=int(x['supplied_record']['printed_page']),
       verdict=x['explicit_root_status'],reason=decl['exact_sentence'],
       record_ref='run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from '+decl['file']+', historical line '+str(decl['line'])))
assert len(verdicts)==42
decisions=dict(utc=now,completion_status='complete',mathematical_changes=changes,mathematical_change_list_explicitly_empty=False,
 existing_c_verdicts=verdicts,
 notes=dict(status='complete',record_ref='NOTES.md',summary='301 individual notes: 61 original-slip regions, 4 withdrawal/convention records, 74 Chapter I items, 47 Chapter II proof items plus 1 scope item, 72 Chapter III items, 6 own observations, 15 later comparisons using 17 retrieved primary sources, 10 programme maps and 11 background dependencies. All 301 IDs have check events; seven final context/locator repairs preserve the earlier events. Sources stayed frozen throughout notes.'),
 pdf_review=dict(status='complete',record_ref='PDF_CHECK.md',summary='Three pdfLaTeX passes per layer; nine logs have zero errors, zero missing characters and zero overfull boxes. Each final PDF has 63 pages. Root inspected 31 rendered whole pages spanning all three layers and every listed final underfull location. The required set of pages with pre-fix overflow above 10 pt is empty; its absence was measured and recorded.'),
 recurrence=dict(status='complete',record_ref='RECURRENCE_CHECK.md',summary='All 82 printed pages and the complete final source snapshot covered. Final typography, notation, terminology, cross-reference/paired-case abbreviations and English article scans have exact receipts. The 22 held/low/unresolved standard decisions remain unapplied at their listed locators.'),
 english_page_locators={},mathematical_decision_ref='run_20261128/mechanical/MATHEMATICAL_CHANGE_DECISIONS.json')
TARGET.write_text(json.dumps(decisions,ensure_ascii=False,indent=2)+'\n')
with (ROOT/'progress.log').open('a') as f:f.write(now+' reader decisions complete: 40 mathematical/reference items,42 original C-ID outcomes,301 notes and526 actual check events; final report generation and archive verification remain.\n')
print(json.dumps(dict(mathematical_items=len(changes),original_c_verdicts=len(verdicts),notes=complete['notes_count'],check_events=complete['check_event_rows'])))
