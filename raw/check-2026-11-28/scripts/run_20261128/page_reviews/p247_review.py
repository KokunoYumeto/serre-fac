import sys
sys.path.insert(0,'FAC_CHECK/scripts/run_20261128')
import reader as r
p=next((r.ROOT/'sources/english/components').glob('053*'))
for old,new,line,kind,why in [(r'\textbf{55. Sections of $\mathfrak{F}(n)$.}'+'\n\nWe first',r'\textbf{55. Sections of $\mathfrak{F}(n)$.}'+'\nWe first','no.55 opening','structure','The heading and Démontrons start one printed paragraph, also restored in both French layers by 1147–1148; remove the extra English paragraph break.'),('We shall call $s_i$','we shall call $s_i$','after the displayed compatibility equation','translation','The preceding display ends with a semicolon and the print continues nous dirons in lowercase; the earlier semicolon repair 2762 left an inconsistent capitalized continuation.')]:
 r.change(dict(file=str(p.relative_to(r.ROOT)),layer='English',printed_page='247',line=line,statement='FAC-III-2-55',old=old,new=new,evidence='corrects the earlier run: printed p.247, whole-page bands and enlarged section-indices crop. '+why,kind=kind,confidence='high; second reading pending'))
ids=list(range(1145,1174))+[2129,2130,2137]+list(range(2759,2763))+[2991,2992]
r.review(dict(page=247,rows=ids,verdict='confirmed',reason='All three layers read against all bands and enlarged tensor and section-index details. Confirmed running-head exclusion, ordinary element arrow, tensor O subscript, low compatibility dot, semicolon, primes and alpha exponents. The French layers coincide. English paragraph opening is brought into agreement with the printed heading, and lowercase continuation repairs grammar after the already-restored semicolon.'))
r.done(dict(page=247,findings='French layers coincide. Confirmed tensor-product identification, denominator-extension lemma and global-generation theorem text. Repaired the extra English opening paragraph break and the capital following a semicolon; every earlier row confirmed.',reviewed_rows=ids))
r.render(248)
