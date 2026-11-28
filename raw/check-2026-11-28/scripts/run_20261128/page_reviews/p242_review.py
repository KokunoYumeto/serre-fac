import sys
sys.path.insert(0,'FAC_CHECK/scripts/run_20261128')
import reader as r
ids=list(range(1022,1088))+[1896,1897]+list(range(2094,2100))+list(range(2716,2723))
r.review(dict(page=242,rows=ids,verdict='confirmed',reason='All three layers read against every band; diagram, dimension formula and beta enlarged threefold. The diagram has four alpha-labelled downward arrows, including zero to zero. Tensor subscripts and beta maps agree. Printed Sup dim has x in V attached to dim and is retained without redistribution. Direct-factor terminology denotes the same splitting: l maps to (p(l),l-i(p(l))), inverse (m,n) maps to i(m)+n. Neighborhood names the identical open sets and restrictions. Finite-type modules and bundles retain identical generating maps, total spaces, charts and transition maps. Running head remains outside the body.'))
r.done(dict(page=242,findings='All earlier rows confirmed. Enlarged diagram, beta tensor map and printed Sup dim placement; French layers coincide. Projective-module corollary read in all layers, with revised direct-factor and neighborhood terms checked by explicit identical data.',reviewed_rows=ids))
r.render(243)
