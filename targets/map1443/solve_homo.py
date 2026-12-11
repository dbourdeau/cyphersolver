"""Word-level search allowing homophones (several signs -> one letter; still one letter per sign).
Score = sum of word log-frequencies - PEN * (number of letters with more than one sign).
Run E may be split into several words: give alternatives with '|' for a split point that is optional.

usage: python solve_homo.py
"""
import collections, math, sys, itertools
import solve_words as sw

PEN = 4.0


def candidates(freq, total, cw, min_count):
    L = len(cw)
    pat = sw.pattern(cw)
    out = []
    for w, n in freq.items():
        if n >= min_count and len(w) == L:
            # sign-consistency only (same sign -> same letter); different signs may share a letter
            m = {}
            ok = True
            for c, p in zip(cw, w):
                if m.setdefault(c, p) != p:
                    ok = False
                    break
            if ok:
                out.append((math.log(n / total), w))
    out.sort(reverse=True)
    return out[:400]


def solve(cwords, freq, top=25, min_count=3):
    total = sum(freq.values())
    cands = [candidates(freq, total, cw, min_count) for cw in cwords]
    order = sorted(range(len(cwords)), key=lambda i: len(cands[i]))
    res = []

    def nhomo(fwd):
        inv = collections.defaultdict(set)
        for c, p in fwd.items():
            inv[p].add(c)
        return sum(len(v) - 1 for v in inv.values())

    def rec(k, fwd, score, chosen):
        if k == len(order):
            res.append((score - PEN * nhomo(fwd), dict(chosen), dict(fwd)))
            return
        i = order[k]
        for lp, w in cands[i][:150]:
            f2 = dict(fwd)
            ok = True
            for c, p in zip(cwords[i], w):
                if f2.setdefault(c, p) != p:
                    ok = False
                    break
            if ok and nhomo(f2) <= 3:
                chosen[i] = w
                rec(k + 1, f2, score + lp, chosen)
                del chosen[i]
    rec(0, {}, 0.0, {})
    res.sort(key=lambda r: -r[0])
    seen = set()
    for s, ch, f in res:
        t = ' . '.join(ch[i] for i in range(len(cwords)))
        if t in seen:
            continue
        seen.add(t)
        print(f'{s:8.1f}  {t}')
        if len(seen) >= top:
            break
    print(len(res), 'solutions', file=sys.stderr)


if __name__ == '__main__':
    freq = sw.load_freq()
    words = sys.argv[1].split(',') if len(sys.argv) > 1 else ['P3cy34Z', 'G8T1', 'G3', 'P34Z2a', '8Zc3', 'GT2T']
    solve(words, freq)
