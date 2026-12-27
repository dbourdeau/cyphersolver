"""Search for all rows of common English words that fit the ten cipher groups (one sign = one letter, no letter twice).
    python search.py [shuffles]     needs lang/lexicons/en.json.gz of this repository. Score = sum of log10 word frequency."""
import collections, gzip, json, math, pathlib, random, sys
H = pathlib.Path(__file__).resolve().parent
G = (H / 'transcription.txt').read_text(encoding='utf-8').splitlines()[-1].replace('.', ' ').split()
LEX = next(p for p in (q / 'lang/lexicons/en.json.gz' for q in H.parents) if p.exists())
F = json.load(gzip.open(LEX, 'rt', encoding='utf-8')); TOT = sum(F.values())
F = {w: n for w, n in F.items() if w.isalpha() and w.isascii() and (len(w) > 1 or w in 'aio')}
F = {w: math.log10(n / TOT) for w, n in sorted(F.items(), key=lambda x: -x[1])[:12000]}
shape = lambda w: tuple(w.index(c) for c in w)
BY = collections.defaultdict(list)
for w, s in F.items(): BY[shape(w)].append((s, w))
for v in BY.values(): v.sort(reverse=True)

def solve(groups, keep=25, limit=300000):
    """best rows, depth first from the group with fewest candidates; bounded by the best possible rest"""
    uniq = sorted(set(groups), key=lambda g: (-len(g), len(BY[shape(g)])))
    best, steps = [], [0]
    top = [BY[shape(g)][0][0] if BY[shape(g)] else -99 for g in uniq]
    rest = [sum(top[i:]) for i in range(len(uniq) + 1)]
    def go(i, m, used, s, row):
        if steps[0] > limit: return
        steps[0] += 1
        if len(best) == keep and s + rest[i] <= best[-1][0]: return
        if i == len(uniq):
            best.append((s, ' '.join(row[g] for g in groups))); best.sort(reverse=True); del best[keep:]; return
        g = uniq[i]
        for ws, w in BY[shape(g)]:
            if len(best) == keep and s + ws + rest[i + 1] <= best[-1][0]: break
            n = {}
            for a, b in zip(g, w):
                if m.get(a, b) != b or (a not in m and b in used): break
                n[a] = b
            else: go(i + 1, {**m, **n}, used | set(n.values()), s + ws, {**row, g: w})
    go(0, {}, frozenset(), 0.0, {})
    return best, steps[0]

if __name__ == '__main__':
    best, n = solve(G); print(n, 'steps')
    for s, r in best: print(f'{s:.2f}  {r}')
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 0; rng = random.Random(1787); hits = []
    for _ in range(k):
        x = list(''.join(G)); rng.shuffle(x); it = iter(x)
        b, n = solve([''.join(next(it) for _ in g) for g in G], keep=1, limit=60000)
        if b: hits.append(b[0])
    if k: print(k, 'shuffles:', len(hits), 'with any row; best', max(hits) if hits else None)
