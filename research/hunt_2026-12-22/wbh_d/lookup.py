"""python lookup.py 48465 00633 ... : catalogue/lead entries in wbh_index.json whose recorded text holds any of these groups, best first.
The index holds only the groups an entry quotes, so no hit does not prove a message is new: compare the date, number and stations too."""
import json,re,sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
q=sys.argv[1:]; hits=[]
for o in json.loads((Path(__file__).parent/'wbh_index.json').read_text(encoding='utf8')):
    t=set(re.findall(r'\w+',json.dumps(o,ensure_ascii=False)))
    h=[g for g in q if g in t]
    if h: hits.append((-len(h),o['id'],h,o['date'],o['title'],o['files'][:4]))
for h in sorted(hits)[:25]: print(*h[1:],sep=' | ')
