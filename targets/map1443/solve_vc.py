"""Search under the 1431 Medici-family structure (lorenzana1432): digit signs are vowels (homophones allowed),
letter-like signs are consonants (one letter each, no two consonant signs alike).

usage: python solve_vc.py "w1,w2,..." [vowel-signs]
Signs: one character each. Default vowel signs: 12347 8 (7 = the flat-topped z with tail).
"""
import collections, math, sys
import solve_words as sw

VOW = set('aeiou')


def main():
    words = sys.argv[1].split(',')
    vsigns = set(sys.argv[2]) if len(sys.argv) > 2 else set('123478')
    freq = sw.load_freq()
    total = sum(freq.values())
    cands = []
    for cw in words:
        lst = []
        for w, n in freq.items():
            if n < 3 or len(w) != len(cw):
                continue
            m = {}
            ok = True
            for c, p in zip(cw, w):
                if (c in vsigns) != (p in VOW) or m.setdefault(c, p) != p:
                    ok = False
                    break
            if ok:
                lst.append((math.log(n / total), w))
        lst.sort(reverse=True)
        cands.append(lst[:300])
        print(cw, len(lst), [w for _, w in lst[:8]], file=sys.stderr)
    order = sorted(range(len(words)), key=lambda i: len(cands[i]))
    res = []

    def rec(k, fwd, inv, sc, ch):
        if k == len(order):
            res.append((sc, dict(ch)))
            return
        i = order[k]
        for lp, w in cands[i]:
            f2, i2, ok = dict(fwd), dict(inv), True
            for c, p in zip(words[i], w):
                if f2.setdefault(c, p) != p:
                    ok = False
                    break
                if c not in vsigns:
                    if i2.setdefault(p, c) != c:
                        ok = False
                        break
            if ok:
                ch[i] = w
                rec(k + 1, f2, i2, sc + lp, ch)
                del ch[i]
    rec(0, {}, {}, 0.0, {})
    res.sort(key=lambda r: -r[0])
    for sc, ch in res[:25]:
        print(f'{sc:8.1f}  ' + ' . '.join(ch[i] for i in range(len(words))))
    print(len(res), 'solutions', file=sys.stderr)


if __name__ == '__main__':
    main()
