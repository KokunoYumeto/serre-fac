import urllib.request,concurrent.futures,hashlib,json
from pathlib import Path
from datetime import datetime,timezone
out=Path('work/external_notes_20261128')
urls={k:f'https://stacks.math.columbia.edu/tag/{k}' for k in ['01IA','01XB','01XD','01XF','01XS','0B5S','02O5','0FVZ','08A9','0BEM','0BEN']}
urls.update({'GAGA':'https://www.numdam.org/article/AIF_1956__6__1_0.pdf','EGAIII1':'https://www.numdam.org/item/PMIHES_1961__11__5_0.pdf','Tohoku':'https://www.jstage.jst.go.jp/article/tmj1949/9/2/9_2_119/_pdf','Quillen_GDZ':'https://gdz.sub.uni-goettingen.de/id/PPN356556735_0036','Roitman':'https://www.ams.org/journals/proc/1977-064-02/S0002-9939-1977-0444638-1/S0002-9939-1977-0444638-1.pdf'})
def f(x):
 k,u=x
 try:
  req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
  with urllib.request.urlopen(req,timeout=30) as r:b=r.read();final=r.url;mime=r.headers.get('Content-Type')
  ext='.pdf' if b.startswith(b'%PDF') else '.html';(out/(k+ext)).write_bytes(b)
  return {'id':k,'url':u,'resolved_url':final,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'mime_type':mime,'file_name':k+ext,'utc':datetime.now(timezone.utc).isoformat(),'status':'downloaded'}
 except Exception as e:return {'id':k,'url':u,'status':'failed','error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:rs=list(ex.map(f,urls.items()))
(out/'download_manifest.json').write_text(json.dumps(rs,indent=2)+'\n')
Path('FAC_CHECK/run_20261128/notes_support/EXTERNAL_DOWNLOADS.json').write_text(json.dumps(rs,indent=2)+'\n')
for r in rs:print(r['id'],r['status'],r.get('bytes'),r.get('sha256',''),r.get('error',''))
