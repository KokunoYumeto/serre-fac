import sys
sys.path.insert(0,'FAC_CHECK/scripts/run_20261128')
import reader as r
ids=list(range(1785,1795))+list(range(1797,1806))+[2292,2298,2299,2300,2301,2925,2926,2927]
r.review(dict(page=275,rows=ids,verdict='confirmed',reason='Full page compared in three layers, enlarging the paired exact sequences, missing grammatical subject on, script L sequence, inline binomial and final emphasis. Confirmed the source repair joining alge/briques across the page boundary, all p-1 primes and r+1 superscripts, the script L output of the sheaf functor, Gothic A/F, display-to-prose continuations and inline equalities. FAC-FR-C0042 is supported by the visibly absent subject before obtient; corrected French supplies on and English uses we. Confirmed characteristic function and its final authorial emphasis without importing later terminology.'))
r.review(dict(page=275,rows=[1795,1796,1806],verdict='amended',reason='The scan aligns the initial zeros of the two exact sequences. The later aligned environments of rows2298–2300 supersede the earlier gathered layout while retaining the combined two-line display.'))
r.done(dict(page=275,findings='Confirmed all readings, including the missing-subject correction of the original and the script resolution sheaves. Amended earlier gathered-layout verdicts to the verified alignment. No new edit.',reviewed_rows=ids+[1795,1796,1806]))
