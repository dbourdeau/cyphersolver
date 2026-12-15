"""Simulated annealing with free word division for the Macinghi runs (cat. 2374 + MAP V 513).

Simple substitution (one sign = one letter; --homo lets two signs share a letter). Each dot-separated run may hold one
or more words: its score is the best Viterbi segmentation under a unigram word model of the quattrocento Tuscan corpus
(an unknown stretch costs UNK per letter). Doubtful runs (anneal.DOUBT) count at half weight unless --sure drops them.

usage: python anneal3.py WORDFILE [--sure] [--homo] [--restarts N] [--iters N] [--fix 3=a,...] [--shuffle] [--seed N]
"""
import math, random, sys, collections
import solve_words as sw
from anneal import DOUBT

LETTERS = 'abcdefghilmnopqrstuvz'
UNK = -9.0
MAXW = 12


def main():
    a = sys.argv[1:]
    words = [w.strip().replace('G', 'g') for w in open(a[0]) if w.strip()]
    if '--sure' in a:
        words = [w for w in words if w not in DOUBT]
    if '--seed' in a:
        random.seed(int(a[a.index('--seed') + 1]))
    if '--shuffle' in a:
        flat = list(''.join(words)); random.shuffle(flat)
        out, i = [], 0
        for w in words:
            out.append(''.join(flat[i:i + len(w)])); i += len(w)
        words = out
    homo = '--homo' in a
    vh = '--vh' in a  # vowels may have up to 3 signs, consonants one
    homo = homo or vh
    restarts = int(a[a.index('--restarts') + 1]) if '--restarts' in a else 10
    iters = int(a[a.index('--iters') + 1]) if '--iters' in a else 15000
    fix = dict(kv.split('=') for kv in a[a.index('--fix') + 1].split(',')) if '--fix' in a else {}
    freq = sw.load_freq()
    tot = sum(freq.values())
    wlp = {w: math.log(n / tot) for w, n in freq.items() if n >= 2 and len(w) <= MAXW}
    cnt = collections.Counter(words)
    runs = [(w, n * (0.5 if w in DOUBT else 1.0)) for w, n in cnt.items()]
    signs = sorted(set(''.join(words)))
    free = [s for s in signs if s not in fix]

    def seg(t):
        L = len(t)
        best = [0.0] + [-1e18] * L
        back = [0] * (L + 1)
        for j in range(1, L + 1):
            for i in range(max(0, j - MAXW), j):
                v = wlp.get(t[i:j])
                v = UNK * (j - i) if v is None else v
                v += best[i] - 2.0  # small per-word cost so a run is not cut into letters
                if v > best[j]:
                    best[j], back[j] = v, i
        parts, j = [], L
        while j:
            parts.append(t[back[j]:j]); j = back[j]
        return best[L], ' '.join(reversed(parts))

    def score(key):
        s, out = 0.0, {}
        for w, wt in runs:
            v, p = seg(''.join(key[c] for c in w))
            s += wt * v
            out[w] = p
        return s, out

    results = []
    for r in range(restarts):
        if vh:
            pool = random.sample([x for x in LETTERS if x not in fix.values()], len(free))
            key = dict(fix); key.update({s: pool[i] for i, s in enumerate(free)})
        elif homo:
            key = {s: fix.get(s, random.choice(LETTERS)) for s in signs}
        else:
            pool = random.sample([x for x in LETTERS if x not in fix.values()], len(free))
            key = dict(fix)
            key.update({s: pool[i] for i, s in enumerate(free)})
        cur, dec = score(key)
        best = (cur, dict(key), dec)
        T0 = 6.0
        for it in range(iters):
            T = T0 * (1 - it / iters) + 0.05
            s = random.choice(free)
            L = random.choice(LETTERS)
            if L == key[s] or L in fix.values():
                continue
            old = key[s]
            if vh and L not in 'aeiou' and any(key[t] == L for t in signs if t != s):
                other = next((t for t in free if key[t] == L and t != s), None)
                if other is None:
                    continue
            elif vh and L in 'aeiou' and sum(key[t] == L for t in signs) >= 3:
                continue
            else:
                other = None if homo else next((t for t in free if key[t] == L), None)
            key[s] = L
            if other:
                key[other] = old
            sc, d = score(key)
            if sc >= cur or random.random() < math.exp((sc - cur) / T):
                cur, dec = sc, d
                if cur > best[0]:
                    best = (cur, dict(key), d)
            else:
                key[s] = old
                if other:
                    key[other] = L
        results.append(best)
        print(f'{best[0]:8.1f}  ' + ' | '.join(best[2][w] for w in words), flush=True)
    results.sort(key=lambda t: -t[0])
    b = results[0]
    print('BEST', f'{b[0]:.1f}', ' '.join(f'{k}={v}' for k, v in sorted(b[1].items())))


if __name__ == '__main__':
    main()
