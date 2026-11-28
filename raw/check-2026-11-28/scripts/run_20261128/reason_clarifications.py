import sys,json
from collections import defaultdict
sys.path.insert(0,'FAC_CHECK/scripts/run_20261128')
import reader as r
history=[json.loads(x) for x in (r.RUN/'SECOND_READING.jsonl').read_text().splitlines()]
latest={d['row']:d for d in history};groups=defaultdict(list)
for row,d in latest.items():
 reason=d['reason']
 if d['page']==204 and 'coincident/coin cide here as coincide with one first-i dot' in reason:
  reason=reason.replace('The accent crop shows coincident/coin cide here as coincide with one first-i dot, justifying corrected coïncide.','The enlarged word in the exact-sequence paragraph is coincide: the i carries a single dot and no diaeresis. The as-printed layer retains coincide; the corrected French spelling is coïncide. This clarification supersedes the earlier garbled description of the same crop.')
 elif d['page']==221 and 'C0014 composition repair retained' in reason:
  reason=reason.replace('C0014 composition repair retained','C0015 composition repair retained (the prior reason mislabelled this C0014; C0014 is the separate coincide to coïncide spelling repair)')
 else:continue
 groups[(d['page'],d['verdict'],reason)].append(row)
for (page,verdict,reason),ids in groups.items():r.review(dict(page=page,rows=ids,verdict=verdict,reason=reason))
print('Clarified',sum(map(len,groups.values())),'prior row reasons without changing any source text or semantic verdict.')
