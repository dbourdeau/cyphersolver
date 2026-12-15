"""Frozen measurement (PROTOCOL.md). usage: python3 -I measure.py lex N VALUES.tsv key_catalogue.tsv letter.txt [--null-only]"""
import sys, random, statistics
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode import load_values, load_catalogue, load_letter, decode
def segments(res):
    segs, cur = [], ''
    for t, k, v in res:
        if k == 'V': cur += v
        elif k == 'N': continue
        else:
            if cur: segs.append(cur)
            cur = ''
    if cur: segs.append(cur)
    return [s.lower().replace('j', 'i').replace('v', 'u') for s in segs]
def coverage(segs, lex, minlen=4):
    tot = cov = 0
    for s in segs:
        n = len(s); best = [0] * (n + 1)
        for i in range(1, n + 1):
            best[i] = best[i - 1]
            for L in range(minlen, min(16, i) + 1):
                if s[i - L:i] in lex and best[i - L] + L > best[i]: best[i] = best[i - L] + L
        tot += n; cov += best[n]
    return (cov / tot if tot else 0.0), tot
def shuffled(values, seed):
    """permute spelled values among alphabet (A), word (B) and syllable (D) positions; nulls and names fixed"""
    keys = [p for p in values if p[0] in 'ABD' and values[p] not in ('NULL', '?')]
    vs = [values[p] for p in keys]; random.Random(seed).shuffle(vs)
    nv = dict(values); nv.update(zip(keys, vs)); return nv
if __name__ == '__main__':
    lex = {w.strip().lower().replace('j', 'i').replace('v', 'u') for w in open(sys.argv[1], encoding='utf-8') if w.strip()}
    nn = int(sys.argv[2]); values = load_values(sys.argv[3]); cat = sys.argv[4]; toks = load_letter(sys.argv[5])
    def run(vals): return coverage(segments(decode(toks, load_catalogue(cat, vals), vals)), lex)
    nulls = sorted(run(shuffled(values, s))[0] for s in range(1, nn + 1))
    print(f'{cat}: null n={nn} mean={statistics.mean(nulls):.3f} max={nulls[-1]:.3f}')
    if '--null-only' not in sys.argv:
        real, tot = run(values)
        print(f'REAL coverage={real:.3f} over {tot} spelled letters; shuffled keys at or above: {sum(x >= real for x in nulls)}')
