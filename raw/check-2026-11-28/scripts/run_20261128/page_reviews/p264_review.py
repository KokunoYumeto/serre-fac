import sys
sys.path.insert(0,'FAC_CHECK/scripts/run_20261128')
import reader as r
p=next((r.ROOT/'sources/english/components').glob('069*'))
for line,old,new,kind,why in [('Omega basis paragraph','$(t_0\\cdots t_r)^k/t_0\\cdots t_r;$\nThe image','$(t_0\\cdots t_r)^k/t_0\\cdots t_r;$\nthe image','translation','The printed sentence continues after a semicolon with lower-case l’image; the inline English continuation requires lower-case the.'),('paragraph following direct-product display','\\]\nThus, if \\hyperref[fac:III:4:no:71:prop:2]','\\]\n\nThus, if \\hyperref[fac:III:4:no:71:prop:2]','structure','Ainsi begins an indented new paragraph below the direct-product display.')]:
 r.change(dict(file=str(p.relative_to(r.ROOT)),layer='English',printed_page='264',line=line,statement='FAC-III-4-71',old=old,new=new,evidence='corrects the earlier run: printed p.264, complete bands and enlarged basis/product details. '+why,kind=kind,confidence='high; second reading pending'))
ids=list(range(1676,1683))+list(range(2238,2248))+list(range(2864,2871))+[3026,3027]
r.review(dict(page=264,rows=ids,verdict='confirmed',reason='Read the entire page in all layers and enlarged formé, basis monomial, shifted arguments, low dots and side-bounded products. Confirmed printed formé and corrected formée agreeing with une base; all -n grading shifts, long-exact order, alpha transpose, inline vs displayed formulas, q>r, r>=1, xi, nu and short arrows match. English lower-case continuation and new paragraph after the products restored. No unsupported French-layer difference.'))
r.done(dict(page=264,findings='Confirmed the original agreement slip formé/formée and all prior formula/structure changes; repaired an English capital after a semicolon and a missing paragraph boundary.',reviewed_rows=ids))
