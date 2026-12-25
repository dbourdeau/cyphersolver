"""Decode runs of 'System B' (targets/montauti1692 key v3 + its two context values). Usage: python decode_b.py < groups.txt"""
import json,sys
from pathlib import Path
K=json.loads((Path(__file__).resolve().parents[3]/'targets/montauti1692/key/key_v3_plus_context.json').read_text(encoding='utf8'))
for l in sys.stdin:
    l=l.split('#')[0].strip()
    if not l: continue
    a,_,b=l.partition(':'); print(a+':',''.join(K.get(g.strip('?'),'['+g+']') for g in b.split()))
