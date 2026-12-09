"""Pattern search for catalogue 2374 (MAP CXXXVII, doc. 40).

Each dot-separated cipher run is taken as one Italian word, signs as a simple substitution (one sign = one letter,
several signs may share a letter only if --homophones). Candidate words come from the quattrocento Tuscan corpus.
A backtracking search keeps assignments consistent across all words and ranks them by summed log frequency.

usage: python solve_words.py VARIANT   (variant names in WORDS below)
"""
import collections, math, re, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.join(HERE, '..', '..', 'lang', 'corpora', 'it-quattrocento-tuscan.txt')

# Sign labels: P = the '2s' ligature (or 2 + long s in variant 'split'), 3 round three, Z flat-topped z with tail,
# 4, 8, 1, 2, c, y, G (g/9 form), T (crossed tt), a (a with stroke), S long s.
WORDS = {
    'joined': ['P3cy34Z', 'G8T1', 'G3', 'P34Z2a', 'P34ZG3PTa3', '8Zc3', 'GT2T'],
    'split':  ['2S3cy34Z', 'G8T1', 'G3', '2S34Z2a', '2S34ZG32STa3', '8Zc3', 'GT2T'],
}


def load_freq():
    txt = open(CORPUS, encoding='utf8', errors='ignore').read().lower()
    txt = txt.replace('j', 'i').replace('v', 'u')
    words = re.findall(r"[a-zàèéìòù]+", txt)
    tr = str.maketrans('àèéìòù', 'aeeiou')
    return collections.Counter(w.translate(tr) for w in words)


def pattern(w):
    m = {}
    return tuple(m.setdefault(ch, len(m)) for ch in w)


def solve(cwords, freq, top=30, min_count=3):
    total = sum(freq.values())
    bypat = collections.defaultdict(list)
    for w, n in freq.items():
        if n >= min_count:
            bypat[(len(w), pattern(w))].append((math.log(n / total), w))
    cands = []
    for cw in cwords:
        lst = sorted(bypat[(len(cw), pattern(cw))], reverse=True)
        cands.append(lst)
        print(f'{cw}: {len(lst)} candidates', file=sys.stderr)
    order = sorted(range(len(cwords)), key=lambda i: len(cands[i]))
    results = []

    def rec(k, fwd, inv, score, chosen):
        if k == len(order):
            results.append((score, dict(chosen)))
            return
        i = order[k]
        cw = cwords[i]
        for lp, w in cands[i]:
            f2, i2, ok = dict(fwd), dict(inv), True
            for c, p in zip(cw, w):
                if f2.get(c, p) != p or i2.get(p, c) != c:
                    ok = False
                    break
                f2[c] = p
                i2[p] = c
            if ok:
                chosen[i] = w
                rec(k + 1, f2, i2, score + lp, chosen)
                del chosen[i]

    rec(0, {}, {}, 0.0, {})
    results.sort(key=lambda r: -r[0])
    for s, ch in results[:top]:
        print(f'{s:8.1f}  ' + ' . '.join(ch[i] for i in range(len(cwords))))
    print(f'{len(results)} consistent solutions', file=sys.stderr)


if __name__ == '__main__':
    v = sys.argv[1] if len(sys.argv) > 1 else 'joined'
    freq = load_freq()
    solve(WORDS[v], freq)
