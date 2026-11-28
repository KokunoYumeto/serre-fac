"""Record explicitly supplied reader decisions; no scan interpretation."""
import csv,re
from audit import ROOT,change,now,page_text

def en_change(page,filename,old,new,line,statement,evidence,kind='translation'):
 change(dict(file='sources/english/components/'+filename,layer='English',printed_page=str(page),line=line,statement=statement,old=old,new=new,evidence=f'PDF {page-195} / printed {page}: '+evidence,kind=kind,confidence='high; second reading pending'))

def boundary_join(page,tail,statement):
 for layer in ('french-diplomatic','french-corrected'):
  p=ROOT/'sources'/layer/'fac_body.tex';txt=p.read_text()
  old=re.search(r'\n+(%{5,}[^\n]*printed p\. '+str(page)+r'[^\n]*\n)\n*'+re.escape(tail),txt).group(0)
  if re.sub(r'\n+','\n',old)==old: continue
  change(dict(file=str(p.relative_to(ROOT)),layer='as-printed' if layer.endswith('diplomatic') else 'corrected',printed_page=str(page),line='first line continuing the preceding page',statement=statement,old=old,new=re.sub(r'\n+','\n',old),evidence=f'PDF {page-195} / printed {page}: the opening text continues the preceding printed paragraph without indentation; retain the marker and remove the inserted paragraph break.',kind='structure',confidence='high; second reading pending'))

def events(rows):
 with (ROOT/'CHECK_EVENTS.tsv').open('a',newline='') as f:
  w=csv.writer(f,delimiter='\t')
  for identifier,typ,out in rows:w.writerow([identifier,now(),'GPT-6 Astra Pro; effort not exposed; FAC-20261118-01',typ,out])
