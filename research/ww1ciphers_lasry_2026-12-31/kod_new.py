"""Kod St I telegrams of the list that no document of ours holds: his text with unconfirmed words bracketed -> kod_new.json."""
import json
from measure import R, KOD, H, kodstream, groups
from kod_match import A
from kod_apply import merged
NEWB = {'R077', 'R078', 'R090', 'R128', 'R139'}
rows = []
for r in KOD:
    if r['type'].startswith('Mark') and r['id'] not in NEWB: continue
    if r['type'][:3] not in ('Mar', 'New'): continue
    t = merged(r['record'], kodstream(r)); w, h = A.count(t); rows.append(dict(id=r['id'], ww1=r['ww1'][0], title=r['title'], text=t, words=w, holes=h, share=round((w - h) / w, 3) if w else 0))
(H / 'kod_new.json').write_text(json.dumps(rows, ensure_ascii=False, indent=0) + '\n', encoding='utf-8', newline='\n')
