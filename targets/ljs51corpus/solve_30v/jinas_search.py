"""98v.10: groups 4 and 12 are the same five signs X Y Z W X and group 7 differs from them in its first sign only.
Search every Arabic string of the chain records and the page pass for a passage with three 5-letter words that share
their last four letters (two of them equal), or with word lengths close to 2 4 2 5 4 4 5 5 6 5 4 5.
Run from the repository root."""
import json, glob, sys, os
sys.path.insert(0, '.')
from lang import lm

texts = []


def walk(o, name):
    if isinstance(o, dict):
        for k, v in o.items(): walk(v, name + '/' + str(k)[:14])
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, name + '/' + str(i))
    elif isinstance(o, str) and sum('ء' <= c <= 'ي' for c in o) > 8:
        texts.append((name[-60:], o))


for p in glob.glob('research/ljs51_pass/*.json') + ['targets/ljs51corpus/chains_all.json']:
    try: walk(json.load(open(p, encoding='utf8')), os.path.basename(p))
    except Exception as e: print('skip', p, e)
for p in glob.glob('targets/ljs51corpus/*.jsonl') + glob.glob('research/ljs51_pass/*.jsonl'):
    for i, l in enumerate(open(p, encoding='utf8')):
        try: walk(json.loads(l), os.path.basename(p) + ':' + str(i))
        except Exception: pass
print(len(texts), 'strings')
G = [2, 4, 2, 5, 4, 4, 5, 5, 6, 5, 4, 5]
seen = set()
for name, t in texts:
    w = lm.norm_arabic(t).split()
    for i in range(len(w)):
        win = w[i:i + 14]
        five = [x for x in win if len(x) == 5]
        tails = {}
        for x in five: tails.setdefault(x[1:], []).append(x)
        for tl, xs in tails.items():
            if len(xs) >= 3 or (len(xs) == 2 and len(set(xs)) == 2 and any(x[0] == x[-1] for x in xs)):
                s = ' '.join(win)
                if s not in seen: seen.add(s); print('J', name, '|', s)
    for i in range(len(w) - 11):
        ww = w[i:i + 12]
        dist = sum(abs(len(a) - b) for a, b in zip(ww, G))
        if dist <= 3:
            s = ' '.join(ww)
            if s not in seen: seen.add(s); print('L', dist, name, '|', s)
