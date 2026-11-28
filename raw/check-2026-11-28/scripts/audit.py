"""Sequential FAC audit support. This script records decisions supplied by the reader.
It performs no visual adjudication and never certifies a page automatically.
"""
import argparse,csv,difflib,json,re,sys
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
WORK=ROOT.parent/'work'
INPUT=ROOT.parent/'input'
FIELDS=['file','layer','printed_page','line','statement','old','new','evidence','kind','confidence']
def now(): return datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
def page_text(layer,page):
 p=ROOT/'sources'/layer/'fac_body.tex'; lines=p.read_text().splitlines()
 starts=[(i,int(m.group(1))) for i,x in enumerate(lines) if (m:=re.search(r'^%{5,}.*printed p\. (\d+)',x))]
 idx=next(k for k,x in enumerate(starts) if x[1]==page)
 start=starts[idx][0];end=starts[idx+1][0] if idx+1<len(starts) else len(lines)
 return p, start+1, end, lines[start:end]
def packet(page,english=False):
 p,s,e,a=page_text('french-diplomatic',page)
 q,t,u,b=page_text('french-corrected',page)
 print(f'AS-PRINTED {p.relative_to(ROOT)}:{s}-{e}')
 for i,x in enumerate(a,s): print(f'{i}: {x}')
 print(f'CORRECTED {q.relative_to(ROOT)}:{t}-{u}')
 print('\n'.join(difflib.unified_diff(a,b,fromfile='as-printed',tofile='corrected',lineterm='')) or 'Text identical to as-printed on this page.')
 for name in ['FRENCH_CORRECTIONS.csv','FRENCH_TRANSCRIPTION_REPAIRS.csv']:
  with (INPUT/'context/edition_records/working_folder_controls'/name).open() as f:
   rows=list(csv.DictReader(f))
  selected=[]
  for x in rows:
   n=x['printed_page']
   ns=list(map(int,re.findall(r'\d+',n)))
   if page in ns or ('-' in n and len(ns)==2 and ns[0]<=page<=ns[1]):selected.append(x)
  print(name+': '+json.dumps(selected,ensure_ascii=False))
 if english:
  for p in sorted((ROOT/'sources/english/components').glob('*.tex')):
   txt=p.read_text(); m=re.search(r'printed pp?\.\s*(\d+)(?:[–-]+(\d+))?',txt[:700])
   if m and int(m.group(1))<=page<=int(m.group(2) or m.group(1)):
    print(f'ENGLISH {p.relative_to(ROOT)}')
    for i,x in enumerate(txt.splitlines(),1):print(f'{i}: {x}')
def render(page):
 import fitz
 from PIL import Image
 dest=WORK/'images';dest.mkdir(parents=True,exist_ok=True)
 doc=fitz.open(INPUT/'scans/FAC_Annals_1955_61_197-278.pdf')
 pix=doc[page-196].get_pixmap(dpi=400); path=dest/f'p{page}.png';pix.save(path)
 im=Image.open(path);w,h=im.size
 # Overlapping bands retain every pixel; margins remain in the full-page image.
 for j in range(3):
  y0=max(0,int(h*j/3)-35);y1=min(h,int(h*(j+1)/3)+35)
  im.crop((100,y0,w-100,y1)).save(dest/f'p{page}_band{j+1}.png')
 print(f'Rendered printed {page}, PDF {page-195}, 400 dpi, {w}x{h}.')
def change(data):
 rel=data['file'];p=ROOT/rel;old=data['old'];new=data['new'];txt=p.read_text()
 if 'scope_page' in data:
  lines=txt.splitlines(keepends=True)
  starts=[(i,int(m.group(1))) for i,x in enumerate(lines) if (m:=re.search(r'^%{5,}.*printed p\. (\d+)',x))]
  j=next(k for k,x in enumerate(starts) if x[1]==int(data['scope_page']))
  st=starts[j][0];en=starts[j+1][0] if j+1<len(starts) else len(lines)
  part=''.join(lines[st:en]);assert part.count(old)==data.get('occurrences',1),(rel,part.count(old),old)
  txt=''.join(lines[:st])+part.replace(old,new)+''.join(lines[en:])
 else:
  assert txt.count(old)==data.get('occurrences',1),(rel,txt.count(old),old)
  txt=txt.replace(old,new)
 p.write_text(txt)
 with (ROOT/'CORRECTIONS.tsv').open('a',newline='') as f:csv.DictWriter(f,fieldnames=FIELDS,delimiter='\t',extrasaction='ignore').writerow(data)
 print('Changed',rel,data['printed_page'],data['kind'])
def done(page,data):
 log=(ROOT/'progress.log').read_text()
 completed=[int(x) for x in re.findall(r'^page (\d+) done ',log,re.M)]
 assert page==(max(completed)+1 if completed else 197),'Page order violation'
 t=now();entries=[]
 for layer in ('french-diplomatic','french-corrected'):
  p,s,e,lines=page_text(layer,page);entries.append(f'`{p.relative_to(ROOT)}`, lines {s}-{e}')
 with (ROOT/'CORRECTIONS.tsv').open() as f:changes=[x for x in csv.DictReader(f,delimiter='\t') if x['printed_page']==str(page)]
 counts={}
 for x in changes:counts[x['layer']+'/'+x['kind']]=counts.get(x['layer']+'/'+x['kind'],0)+1
 record=f'### Printed page {page}\n\n- Scan: PDF page {page-195}, scan idx {page-196}; rendered at 400 dpi; full image and specified detail crops inspected.\n- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.\n- French comparison: '+ '; '.join(entries)+'.\n- English comparison: '+data['english']+'.\n- Visual reading: '+data['reading']+'\n- Existing corrected-French entries: '+data.get('existing','None on this page.')+'\n- New changes: '+(str(counts) if counts else 'as-printed 0; corrected 0; English 0.')+'\n- Completed: '+t+'.\n\n'
 with (ROOT/'CHECK_RECORD.md').open('a') as f:f.write(record)
 with (ROOT/'progress.log').open('a') as f:f.write(f'page {page} done {t}\n')
 print(f'page {page} done {t}')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('action',choices=['packet','render','change','done']);ap.add_argument('page',type=int,nargs='?');ap.add_argument('--english',action='store_true');a=ap.parse_args()
 if a.action=='packet':packet(a.page,a.english)
 elif a.action=='render':render(a.page)
 elif a.action=='change':change(json.load(sys.stdin))
 else:done(a.page,json.load(sys.stdin))
