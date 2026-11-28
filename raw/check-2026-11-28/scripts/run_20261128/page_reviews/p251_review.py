import sys
sys.path.insert(0,'FAC_CHECK/scripts/run_20261128')
import reader as r
p=next((r.ROOT/'sources/english/components').glob('056*'))
r.change(dict(file=str(p.relative_to(r.ROOT)),layer='English',printed_page='251',line='no.58 Proposition 6',statement='FAC-III-2-58-P6',old='respectively',new='resp.',occurrences=2,evidence='corrects the earlier run: printed p.251 Proposition 6 has two resp. abbreviations. Restored under STANDARDS_20261119b; the same injective/surjective/bijective alternatives and the same map A(phi) are retained.',kind='terminology',confidence='high; second reading pending'))
p=next((r.ROOT/'sources/english/components').glob('057*'))
for old,new,line,kind,reason in [
('(compare '+r'\hyperref[fac:III:2:no:54]{no.~54}', '(cf. '+r'\hyperref[fac:III:2:no:54]{no.~54}','no.59 module action','terminology','printed p.251 has (cf. no.54), enlarged and confirmed; STANDARDS_20261119b retains cf. as an abbreviation.'),
(r'\textbf{59. Graded $S$-module associated with an algebraic sheaf.}'+'\n\nLet',r'\textbf{59. Graded $S$-module associated with an algebraic sheaf.}'+'\nLet','no.59 heading','structure','the heading and Soit F share the opening paragraph in the print; remove the extra English paragraph break.'),
('\\]\nThe group $\\Gamma(\\mathfrak{F})$','\\]\n\nThe group $\\Gamma(\\mathfrak{F})$','after graded-section definition','structure','the print begins Le groupe in a new indented paragraph after the definition display, already restored in French rows 1323–1324; restore the English paragraph boundary.')]:
 r.change(dict(file=str(p.relative_to(r.ROOT)),layer='English',printed_page='251',line=line,statement='FAC-III-2-59',old=old,new=new,evidence='corrects the earlier run: '+reason,kind=kind,confidence='high; second reading pending'))
ids=list(range(1282,1331))+list(range(2164,2172))+[2786,2787,2788]+list(range(2998,3002))
r.review(dict(page=251,rows=ids,verdict='confirmed',reason='Compared all layers with complete bands and enlarged accent, resp., cf. and module-action details. Confirmed printed masculine coherents, Gothic a/C/A/F and script O, superscript 0/1 and r+1, short arrows, low product dots, side bound on sum and both comparison homomorphisms. C0034 is justified: printed où has a grave accent, but the sentence joins the alternatives empty and reduced to {0}, requiring ou. Finite-type terminology preserves identical finite generating families. Restored two resp. and one cf. token, the no.59 inline heading and the paragraph after its defining display.'))
r.done(dict(page=251,findings='Confirmed C0034 où→ou and the printed masculine cohérents. Restored two English resp. tokens, one cf., the inline no.59 opening and the paragraph after the graded-section definition. All earlier page rows confirmed.',reviewed_rows=ids))
