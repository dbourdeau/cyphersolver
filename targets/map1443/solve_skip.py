"""Word-pattern search with skips: simple substitution (one sign = one letter, injective), each cipher word must be a
corpus word unless skipped (at most K skips; a skipped word scores SKIP). Ranks keys by summed log frequency.
Duplicate cipher words are merged (and weighted by count).

usage: python solve_skip.py WORDFILE K [--sure] [--top N] [--minlen 2]
"""
import collections, math, sys
import solve_words as sw
from anneal import DOUBT

SKIP = -22.0


def main():
    a = sys.argv[1:]
    words = [w.strip().replace('G', 'g') for w in open(a[0]) if w.strip()]
    K = int(a[1])
    if '--sure' in a:
        words = [w for w in words if w not in DOUBT]
    top = int(a[a.index('--top') + 1]) if '--top' in a else 20
    cnt = collections.Counter(words)
    uw = list(cnt)
    freq = sw.load_freq()
    tot = sum(freq.values())
    bypat = collections.defaultdict(list)
    for w, n in freq.items():
        if n >= 3:
            bypat[(len(w), sw.pattern(w))].append((math.log(n / tot), w))
    cands = [sorted(bypat[(len(w), sw.pattern(w))], reverse=True)[:250] for w in uw]
    # most constraining first: long words and repeated words
    order = sorted(range(len(uw)), key=lambda i: (len(cands[i]) if cands[i] else 10**6) / (len(uw[i]) * cnt[uw[i]]))
    best = []
    bound = [-1e18]

    def rec(k, fwd, inv, sc, skips, ch):
        if k == len(order):
            best.append((sc, dict(ch)))
            best.sort(key=lambda t: -t[0])
            del best[top * 5:]
            return
        i = order[k]
        cw = uw[i]
        wt = cnt[cw]
        for lp, w in cands[i]:
            f2, i2, ok = dict(fwd), dict(inv), True
            for c, p in zip(cw, w):
                if f2.setdefault(c, p) != p or i2.setdefault(p, c) != c:
                    ok = False
                    break
            if ok:
                ch[i] = w
                rec(k + 1, f2, i2, sc + wt * lp, skips, ch)
                del ch[i]
        if skips < K:
            ch[i] = '[' + cw + ']'
            rec(k + 1, fwd, inv, sc + wt * SKIP, skips + 1, ch)
            del ch[i]

    rec(0, {}, {}, 0.0, 0, {})
    seen = set()
    for sc, ch in best:
        t = ' . '.join(ch[uw.index(w)] for w in words)
        if t in seen:
            continue
        seen.add(t)
        print(f'{sc:8.1f}  {t}')
        if len(seen) >= top:
            break


if __name__ == '__main__':
    main()
