import sys
sys.path.insert(0,'FAC_CHECK/scripts/run_20261128')
import reader as r
ids=list(range(1847,1877))
r.review(dict(page=278,rows=ids,verdict='confirmed',reason='Complete page at 400 dpi, all three bands, and enlarged bibliography details compared with both French layers and English component 080. Confirmed entries [6]-[19], names and initials including W. V. D. as printed, J-P., accents, roman versus italic titles, all volumes, years and page ranges, the comma after Zariski in [19], and the short Enriques-Severi hyphen. Footnote-size hanging bibliography typography matches print; English bibliography framework, labels and unchanged stylistic pp. retained. No textual difference between the French layers.'))
r.done(dict(page=278,findings='Final bibliography fully compared in all layers, including enlarged punctuation, initials, accents and publication numbers. No new edit. All 82 printed pages have now completed the ordered continuation reading.',reviewed_rows=ids))
