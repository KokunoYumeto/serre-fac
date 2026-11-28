import sys
sys.path.insert(0,'FAC_CHECK/scripts/run_20261128')
import reader as r
ids=list(range(901,922))+list(range(2079,2084))+list(range(2683,2697))+[2699]
r.review(dict(page=239,rows=[i for i in ids if i not in [2079,2081]],verdict='confirmed',reason='All layers compared with all bands and 3x cover/map details. The French layers coincide. Gothic B is visible in this particular family of coverings; the primed ambient U and F, alpha superscripts, tuple indices ending in p and q, short arrows, formula comma and double-bar greater-or-equal sign are all confirmed. English paragraphs preserve the meaning, qualifiers, references and formulas. The preamble inequality alias supplies the double-bar glyph. No new source difference.'))
r.review(dict(page=239,rows=[2079,2081],verdict='amended',reason='Their inline placement was correct, but the intermediate added parentheses/math-mode degree prose do not match the printed qualifier. Rows 2683 and 2684 repair them and are confirmed by the first band.'))
r.done(dict(page=239,findings='Verified the ambient-space reduction, both affine corollaries, Proposition 8 and Theorem 4 plus the opening of Theorem 5. French layers coincide; all three layers and all prior rows agree after the existing qualifier repairs. Enlarged the Gothic covering letter, multiple indices, sigma map and double-bar inequality. No new source change.',reviewed_rows=ids))
r.render(240)
