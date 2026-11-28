"""Apply only the explicitly selected, visually adjudicated page decisions.
These helpers neither inspect scans nor choose a reading.
"""
import re
from pathlib import Path
from audit import ROOT, page_text, change

def french_fonts(page,letters,locations=None):
 for directory,layer in [('french-diplomatic','as-printed'),('french-corrected','corrected')]:
  p,s,e,lines=page_text(directory,page)
  for number,old in enumerate(lines,s):
   new=re.sub(r'\\mathcal\{(['+letters+r'])\}',r'\\mathfrak{\1}',old)
   if old!=new:
    loc=(locations or {}).get(number,'paragraph/formula beginning '+re.sub(r'\\[A-Za-z]+','',old)[:80])
    change(dict(file=str(p.relative_to(ROOT)),layer=layer,printed_page=str(page),scope_page=page,line=loc,statement='Alphabet in the indicated passage',old=old,new=new,evidence=f'PDF {page-195} / printed {page}, full 400-dpi page and enlarged bands: the selected letters {letters} are Gothic in this passage. The same sheaves and maps remain, with identity on each stalk; only the transcribed alphabet changes.',kind='reading',confidence='high; second reading pending'))

def english_fonts(page,filename,start,end,letters):
 p=ROOT/'sources/english/components'/filename
 for n,old in enumerate(p.read_text().splitlines(),1):
  if not start<=n<=end:continue
  new=re.sub(r'\\mathcal\{(['+letters+r'])\}',r'\\mathfrak{\1}',old)
  if old!=new:
   current=p.read_text();lines=current.splitlines(keepends=True)
   # Include sufficient unchanged surrounding text to locate one exact occurrence.
   if current.count(old)>1:
    left=n-1;right=n
    while True:
     context=''.join(lines[left:right]);replacement=context.replace(old,new,1)
     if current.count(context)==1:break
     left=max(0,left-1);right=min(len(lines),right+1)
    old,new=context,replacement
   change(dict(file=str(p.relative_to(ROOT)),layer='English',printed_page=str(page),line='corresponding author paragraph/formula; English source line '+str(n),statement='Alphabet in the indicated passage',old=old,new=new,evidence=f'PDF {page-195} / printed {page}, enlarged bands: restore Gothic letters {letters} to match corrected French formulas. The stalks, sections, and maps are the same objects with their identity maps.',kind='reading',confidence='high; second reading pending'))

def remove_editorial_note(page,filename,prefix,statement,location):
 p=ROOT/'sources/english/components'/filename;s=p.read_text();a=s.index('\\footnote{'+prefix);b=a+len('\\footnote{');depth=1
 while depth:
  if s[b]=='{':depth+=1
  elif s[b]=='}':depth-=1
  b+=1
 old=s[a:b]
 change(dict(file=str(p.relative_to(ROOT)),layer='English',printed_page=str(page),line=location,statement=statement,old=old,new='',evidence=f'PDF {page-195} / printed {page}: this editorial footnote is absent from the author text. The corrected formula remains; its justification belongs to the separate audit notes.',kind='translation',confidence='high; second reading pending'))

def french_change(page,old,new,line,statement,kind,evidence,layers=('french-diplomatic','french-corrected')):
 for directory in layers:
  change(dict(file=f'sources/{directory}/fac_body.tex',layer='as-printed' if directory=='french-diplomatic' else 'corrected',printed_page=str(page),scope_page=page,line=line,statement=statement,old=old,new=new,evidence=f'PDF {page-195} / printed {page}: '+evidence,kind=kind,confidence='high; second reading pending'))
