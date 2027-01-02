"""Count words.txt by page: a word in brackets is a hole.  python scripts/count.py"""
import collections, pathlib
H = pathlib.Path(__file__).resolve().parent.parent
n, h = collections.Counter(), collections.Counter()
for l in (H / 'words.txt').read_text(encoding='utf-8').splitlines():
    if not l or l[0] == '#': continue
    line, *ws = l.split(); p = line.split('.')[0]
    n[p] += len(ws); h[p] += sum('[' in w for w in ws)
for p in n: print(p, n[p] - h[p], 'of', n[p], f'{1 - h[p] / n[p]:.3f}')
N, K = sum(n.values()), sum(h.values()); print('all', N - K, 'of', N, f'{1 - K / N:.3f}')
