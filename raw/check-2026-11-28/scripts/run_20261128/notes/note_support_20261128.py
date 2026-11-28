from pathlib import Path
import re,json,hashlib,csv
from datetime import datetime,timezone
ROOT=Path('FAC_CHECK'); OUT=ROOT/'run_20261128/notes_support';OUT.mkdir(exist_ok=True)
CONTEXT=Path('input/FAC_context')
CTXFILES=[CONTEXT/'README.md',CONTEXT/'programme/PROGRAMME_STATUS_20261117.md',CONTEXT/'programme/montpellier_manuscripts.html']
TEXTS={str(p.relative_to(CONTEXT)):p.read_text() for p in CTXFILES}
raw=TEXTS['programme/montpellier_manuscripts.html'];m=re.search(r'^const DATA = (.*);\s*$',raw,re.M);DATA=json.loads(m.group(1))
QUERIES=[]
def context(noteid,terms):
 hits=[]
 for file,txt in TEXTS.items():
  for no,line in enumerate(txt.splitlines(),1):
   if line.startswith('const DATA = '):continue
   found=[q for q in terms if re.search(re.escape(q),line,re.I)]
   if found:hits.append({'file':file,'line':no,'terms':found})
 for row in DATA.get('rows',[]):
  found=[q for q in terms if any(re.search(re.escape(q),str(row.get(k,'')),re.I) for k in ('title','topic','chapter'))]
  if found:hits.append({'file':'programme/montpellier_manuscripts.html','line':494,'cote':row['cote'],'terms':found,'title':row['title']})
 QUERIES.append({'note_id':noteid,'queries':terms,'method':'Literal Unicode substring search, case-insensitive; all supplied README/programme text plus individual catalogue row title/topic/chapter. No manuscript or absent notes folder inferred.','hits':hits})
 loc=[]
 for h in hits:
  s=f"`FAC_context/{h['file']}`, line {h['line']}"+(f", catalogue cote {h['cote']}" if 'cote' in h else '')
  if s not in loc:loc.append(s)
 s='; '.join(loc[:8]) if loc else 'no literal occurrence in the supplied README, programme report, or catalogue descriptions'
 if len(loc)>8:s+=f'; {len(loc)-8} further exact locators in `ROOT_NOTE_CONTEXT_SEARCHES.json`'
 return 'Context search: '+', '.join('`'+q+'`' for q in terms)+'. Result: '+s+'. The supplied context gives an edition objective and catalogue leads; it supplies no FAC research-note proof. This item adds the stated FAC-specific justification to that objective.'
def save_queries():
 previous=[]
 dest=OUT/'ROOT_NOTE_CONTEXT_SEARCHES.json'
 if dest.exists():previous=json.loads(dest.read_text()).get('queries',[])
 ids={q['note_id'] for q in QUERIES}
 merged=[q for q in previous if q['note_id'] not in ids]+QUERIES
 (OUT/'ROOT_NOTE_CONTEXT_SEARCHES.json').write_text(json.dumps({'utc':datetime.now(timezone.utc).isoformat(),'context_files':[{'file':str(p.relative_to(CONTEXT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in CTXFILES],'notes_directory_exists':(CONTEXT/'notes').exists(),'queries':merged},ensure_ascii=False,indent=2)+'\n')
def save_events(file,rows):
 with (OUT/file).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=['statement_id','date','who','type','outcome'],delimiter='\t');w.writeheader()
  for r in rows:w.writerow({'date':datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC'),'who':'GPT-6 Astra; effort not exposed; FAC-20261128-01',**r})
