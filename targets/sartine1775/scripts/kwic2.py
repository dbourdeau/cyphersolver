"""Contexts of groups not in the key, in the 1758 settled transcription and the 1775 letters (decoded with the key).
Usage: python3 -I kwic2.py key.tsv S_1758.txt 1775_settled.txt [more...] > out"""
import sys, re, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from measure import load_key, load_runs
key = load_key(sys.argv[1])
occ = collections.defaultdict(list)
for p in sys.argv[2:]:
    tag = '1758' if '1758' in p else p.split('/')[-1][:10]
    for r in load_runs(p):
        for i, (lab, b, ok) in enumerate(r):
            if b not in key and re.fullmatch(r'\d+', b):
                ctx = []
                for j in range(max(0, i - 6), min(len(r), i + 7)):
                    l2, b2, ok2 = r[j]
                    v = key.get(b2) if (b2 in key and ok2) else None
                    s = (v if v else '·') if v is not None else f'[{b2}]'
                    ctx.append(('<<' + s + '>>') if j == i else s)
                occ[b].append(f'{tag} {lab}: ' + ' '.join(ctx))
for g in sorted(occ, key=lambda g: (-sum('1758' in o for o in occ[g]) * 100 - len(occ[g]))):
    n58 = sum('1758' in o for o in occ[g])
    print(f'== {g}  (1758: {n58}, other: {len(occ[g]) - n58})')
    for o in occ[g]:
        print('   ', o)
