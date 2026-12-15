"""Step 7: the element checklist (tools/checklist.json) as the yardstick. Prints counts by area and writes CHECKLIST.md.

usage: python -I tools/checklist.py
Score = (present + 0.5 x approximate) / all elements.
"""
import json
from collections import OrderedDict

c = json.load(open('tools/checklist.json', encoding='utf8'))
E = c['elements']
by = OrderedDict()
for e in E: by.setdefault(e['area'], []).append(e)
w = {'present': 1, 'approximate': .5, 'missing': 0}
score = sum(w[e['status']] for e in E) / len(E)
lines = ['# Sultan Hasan: element checklist', '', c['note'], '',
         f"**Score: {score:.0%}** ({sum(e['status'] == 'present' for e in E)} present, {sum(e['status'] == 'approximate' for e in E)} approximate, "
         f"{sum(e['status'] == 'missing' for e in E)} missing, of {len(E)}; present counts 1, approximate 0.5).", '']
for area, es in by.items():
    s = sum(w[e['status']] for e in es) / len(es)
    lines += [f'## {area} ({s:.0%})', '', '| Element | Source | Status | Confidence | Note |', '|---|---|---|---|---|']
    lines += [f"| {e['element']} | {e['source']} | {e['status']} | {e.get('conf', '')} | {e.get('note', '')} |" for e in es]
    lines.append('')
    print(f'{area:<12} {s:4.0%}  ' + ', '.join(f"{k} {sum(e['status'] == k for e in es)}" for k in w))
open('CHECKLIST.md', 'w', encoding='utf8').write('\n'.join(lines))
print(f'checklist score: {score:.0%} of {len(E)} elements; wrote CHECKLIST.md')
