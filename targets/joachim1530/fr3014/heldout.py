"""Held-out test: the alphabet recovered in September from the Clairambault copy, unchanged, on the 32 new lines."""
from pathlib import Path
import json
H = Path(__file__).resolve().parent
old = json.loads((H.parent / 'key.json').read_text(encoding='utf-8'))['alphabet']
new = json.loads((H / 'key.json').read_text(encoding='utf-8'))
fix = {(e['line'], e['word']) for e in new['emendations']}
import decode
n = same = ss = none = codes = diff = 0
for k, words in decode.load().items():
    if k[0] == 'A':
        continue
    for i, w in enumerate(words, 1):
        for t in w.split():
            if t in (',', '{,}'): continue
            n += 1
            o = old.get({'Q1': 'Q'}.get(t, t))
            if t in new['codes']: codes += 1
            elif o is None: none += 1
            elif o == new['alphabet'][t]: same += 1
            elif t == 'T' and o == 's': ss += 1
            else: diff += 1
print(f'signs {n}: old value kept {same} ({same/n:.1%}), T, s to ss, {ss}, old value changed {diff}, no old value {none}, code signs {codes}')
