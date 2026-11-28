import sys
sys.path.insert(0,'FAC_CHECK/scripts/run_20261128')
import reader as r
ids=list(range(1104,1112))+[2104]+list(range(2733,2740))
r.review(dict(page=244,rows=ids,verdict='confirmed',reason='All three layers compared with every band; comparison map and lemma coordinates enlarged twice. Confirmed Gothic sheaf/cover letters, ordinary O and bold P, inline comparison and vanishing formulas, minus complement, centered coordinate ellipses, degree exponents, and all cross-references. The two French page texts coincide.'))
r.review(dict(page=244,rows=[2105,2106,2107],verdict='amended',reason='The move to inline formulas is supported by the scan, but these intermediate rows retain prose for inside math with qquad. Later rows 2735–2737 correctly put each degree qualifier in prose; those final readings are visually confirmed.'))
r.done(dict(page=244,findings='French layers coincide. Confirmed projective-space construction and support-dimension vanishing text against the scan, including enlarged indices. Three intermediate inline-formula rows are amended by their already-recorded prose-qualifier repairs. No new source changes.',reviewed_rows=ids+[2105,2106,2107]))
r.render(245)
