"""Tools for the single human-model reader; verdicts must be explicitly supplied.

This program renders and locates material. It assigns no visual verdicts.
Paths in retained records are relative to the deliverable root.
"""
import argparse, csv, difflib, hashlib, json, re, sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT.parent
RUN = ROOT / 'run_20261128'
IMAGES = BASE / 'work' / 'images_20261128'
FIELDS = ['file','layer','printed_page','line','statement','old','new','evidence','kind','confidence']

def now():
    return datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')

def rows():
    with (ROOT/'CORRECTIONS.tsv').open() as f:
        return list(csv.DictReader(f, delimiter='\t'))

def page_range(text, page):
    starts = list(re.finditer(r'^%{5,}[^\n]*printed p\. (\d+)[^\n]*\n', text, re.M))
    i = next(i for i, m in enumerate(starts) if int(m.group(1)) == page)
    return starts[i].start(), starts[i+1].start() if i+1<len(starts) else len(text)

def spans(old,new):
    sm = difflib.SequenceMatcher(None,old,new,autojunk=False)
    groups = list(sm.get_grouped_opcodes(32))
    return [(old[g[0][1]:g[-1][2]],new[g[0][3]:g[-1][4]]) for g in groups]

def show(page, all_rows=False, sources=False, brief=False):
    print('PRINTED PAGE',page,'PDF',page-195)
    rs=rows(); grouped=defaultdict(list)
    for i,r in enumerate(rs,1):
        if r['printed_page']==str(page) and (all_rows or 'pending' in r['confidence']):
            key=(r['old'],r['new'],r['kind'],r['line'],r['evidence'])
            grouped[key].append((i,r['layer'],r['file']))
    for (old,new,kind,line,evidence),identities in grouped.items():
        print('ROWS', ', '.join(str(i)+':'+layer for i,layer,f in identities), kind, line)
        if brief and re.sub(r'\\mathcal',r'\\mathfrak',old)==new:
            letters=re.findall(r'\\mathcal\s*\{?([A-Za-z])',old)
            print('EXACT ALPHABET OPERATION: mathcal -> mathfrak at',len(letters),'occurrences; letters',','.join(sorted(set(letters))))
        else:
            for a,b in spans(old,new):
                print(json.dumps(a,ensure_ascii=False),'->',json.dumps(b,ensure_ascii=False))
        if not brief or kind in ['translation','misprint of the original','terminology']:
            print('EVIDENCE',evidence)
    if brief:
        ts=[]
        for layer in ['french-diplomatic','french-corrected']:
            t=(ROOT/'sources'/layer/'fac_body.tex').read_text();a,b=page_range(t,page);ts.append(t[a:b])
        print('CURRENT FRENCH-LAYER DIFFERENCES')
        for a,b in spans(ts[0],ts[1]):print(json.dumps(a,ensure_ascii=False),'->',json.dumps(b,ensure_ascii=False))
    if sources:
        for layer in ['french-diplomatic','french-corrected']:
            p=ROOT/'sources'/layer/'fac_body.tex';t=p.read_text();a,b=page_range(t,page)
            if layer=='french-diplomatic':
                print('FRENCH',t[a:b]);fr=t[a:b]
            else:
                print('CORRECTED DIFFERENCES','\n'.join(difflib.unified_diff(fr.splitlines(),t[a:b].splitlines(),lineterm='')))
    print('PENDING ROW IDS', [i for i,r in enumerate(rs,1) if r['printed_page']==str(page) and 'pending' in r['confidence']])

def render(page):
    import fitz
    from PIL import Image
    IMAGES.mkdir(parents=True,exist_ok=True)
    doc=fitz.open(BASE/'input/FAC_scans/FAC_Annals_1955_61_197-278.pdf')
    p=doc[page-196]
    dest=IMAGES/f'p{page}.png'
    pix=p.get_pixmap(dpi=400);pix.save(dest)
    im=Image.open(dest); w,h=im.size
    # The complete 400-dpi raster is retained in scratch; overlapping bands
    # expose all content and leave source pixel values unchanged.
    for j in range(3):
        y0=max(0,round(h*j/3)-45);y1=min(h,round(h*(j+1)/3)+45)
        im.crop((100,y0,w-100,y1)).save(IMAGES/f'p{page}_band{j+1}.png')
    with (RUN/'render_log.jsonl').open('a') as f:
        f.write(json.dumps({'page':page,'pdf_page':page-195,'dpi':400,'width':w,'height':h,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'utc':now()})+'\n')
    print(json.dumps({'page':page,'pixels':[w,h],'bands':[f'work/images_20261128/p{page}_band{j}.png' for j in range(1,4)]}))

def review(data):
    rs=rows();page=data['page']; ids=data['rows']; verdict=data['verdict'];reason=data['reason']
    assert verdict in ['confirmed','amended','withdrawn'] and reason and ids
    evidence=data.get('images',[f'work/images_20261128/p{page}_band{j}.png' for j in range(1,4)])
    for s in evidence: assert (BASE/s).is_file(),s
    events=[]
    for i in ids:
        r=rs[i-1];assert r['printed_page']==str(page),(i,r['printed_page'],page)
        before=hashlib.sha256(json.dumps([r[k] for k in FIELDS],ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
        status=re.sub(r';?\s*(second reading pending|independent reread pending)','',r['confidence'])
        r['confidence']=status+'; '+verdict+'; FAC-20261128-R'+str(i)
        events.append({'id':'FAC-20261128-R'+str(i),'row':i,'before_sha256':before,'page':page,'verdict':verdict,'reason':reason,'images':evidence,'utc':now(),'reviewer':'GPT-6 Astra; effort not exposed; FAC-20261128-01'})
    with (ROOT/'CORRECTIONS.tsv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS,delimiter='\t');w.writeheader();w.writerows(rs)
    with (RUN/'SECOND_READING.jsonl').open('a') as f:
        for e in events:f.write(json.dumps(e,ensure_ascii=False)+'\n')
    print('Recorded',verdict,'for',ids)

def change(d):
    p=ROOT/d['file'];t=p.read_text();a,b=0,len(t)
    if d.get('scope_page'):
        a,b=page_range(t,int(d['scope_page']))
    middle=t[a:b];n=middle.count(d['old']);assert n==d.get('occurrences',1),(n,d['old'])
    t=t[:a]+middle.replace(d['old'],d['new'])+t[b:]
    p.write_text(t)
    with (ROOT/'CORRECTIONS.tsv').open('a',newline='') as f:
        csv.DictWriter(f,fieldnames=FIELDS,delimiter='\t',extrasaction='ignore').writerow(d)
    print('Appended correction row',len(rows()))

def done(d):
    page=d['page'];path=RUN/'PAGE_REVIEW.jsonl'
    past=[json.loads(x)['page'] for x in path.read_text().splitlines()] if path.exists() else []
    assert page==(past[-1]+1 if past else 197),(page,past[-1:])
    pending=[i for i,r in enumerate(rows(),1) if r['printed_page']==str(page) and 'pending' in r['confidence']]
    assert not pending,pending
    d['utc']=now();d['reader']='GPT-6 Astra; effort not exposed; FAC-20261128-01'
    with path.open('a') as f:f.write(json.dumps(d,ensure_ascii=False)+'\n')
    with (ROOT/'progress.log').open('a') as f:f.write(f'second reading page {page} done {now()}\n')
    # Both reader records are closed before the derived page account is updated.
    import importlib.util
    hook=ROOT/'scripts/run_20261128/mechanical/sync_page_accounts.py'
    spec=importlib.util.spec_from_file_location('fac_page_record_sync',hook)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    module.synchronize(ROOT,page=page)
    print('Second reading page',page,'recorded; CHECK_RECORD synchronized')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('action',choices=['show','render','review','change','done']);ap.add_argument('page',nargs='?',type=int);ap.add_argument('--all',action='store_true');ap.add_argument('--sources',action='store_true');ap.add_argument('--brief',action='store_true');a=ap.parse_args()
    if a.action=='show':show(a.page,a.all,a.sources,a.brief)
    elif a.action=='render':render(a.page)
    else:globals()[a.action](json.load(sys.stdin))
