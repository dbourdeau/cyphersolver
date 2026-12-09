"""Homophonic hill-climb for catalogue 2374: each sign -> one letter (several signs may share a letter), dot-separated
runs as words, scored with an Italian character n-gram model with spaces. Many restarts; prints the best distinct
readings. The text is about 45 signs, so this overfits easily: a result counts only if it reads as sense in context
and survives a check against shuffled ciphertext (run with --shuffle).

usage: python anneal.py [variant] [--shuffle] [--restarts N] [--fix 3=a,8=o]
"""
import random, sys, os, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from lang import lm

RUNS = {
    'joined': ['P3cy34Z', 'G8T1', 'G3', 'P34Z2a', 'P34ZG3PTa3', '8Zc3', 'GT2T'],
    'split':  ['2S3cy34Z', 'G8T1', 'G3', '2S34Z2a', '2S34ZG32STa3', '8Zc3', 'GT2T'],
}
LETTERS = 'abcdefghilmnopqrstuz'
DOUBT = {'gy3T12','6a43T','g86377','TSIT761','673986a2y1','gT6371','43618','gTy3','cX3437','2+II7'}


def main():
    args = sys.argv[1:]
    variant = next((a for a in args if a in RUNS), 'joined')
    shuffle = '--shuffle' in args
    restarts = int(args[args.index('--restarts') + 1]) if '--restarts' in args else 200
    fix = {}
    if '--fix' in args:
        for kv in args[args.index('--fix') + 1].split(','):
            k, v = kv.split('=')
            fix[k] = v
    words = list(RUNS[variant])
    if '--file' in args:
        words = [w.strip().replace('G','g') for w in open(args[args.index('--file') + 1]) if w.strip()]
        if '--sure' in args:
            words = [w for w in words if w not in DOUBT]
    if shuffle:
        flat = list(''.join(words))
        random.shuffle(flat)
        out, i = [], 0
        for w in words:
            out.append(''.join(flat[i:i + len(w)]))
            i += len(w)
        words = out
    m = lm.load('it-cinquecento', order=4, spaces=True)
    signs = sorted(set(''.join(words)))

    def text(key):
        return ' ' + ' '.join(''.join(key[c] for c in w) for w in words) + ' '

    def score(key):
        return m.score(lm.norm(text(key), 'modern'))

    best_all = []
    for r in range(restarts):
        if '--mono' in args:
            pool = random.sample(LETTERS, len(signs)) if len(signs) <= len(LETTERS) else None
            key = {s: fix.get(s, pool[i]) for i, s in enumerate(signs)}
        else:
            key = {s: fix.get(s, random.choice(LETTERS)) for s in signs}
        cur = score(key)
        improved = True
        while improved:
            improved = False
            if '--mono' in args:
                for s in signs:
                    for L in LETTERS:
                        if s in fix or key[s] == L:
                            continue
                        other = next((t for t in signs if key[t] == L), None)
                        if other in fix:
                            continue
                        old = key[s]
                        key[s] = L
                        if other:
                            key[other] = old
                        sc = score(key)
                        if sc > cur + 1e-9:
                            cur, improved = sc, True
                        else:
                            key[s] = old
                            if other:
                                key[other] = L
                continue
            for s in signs:
                if s in fix:
                    continue
                old = key[s]
                for L in LETTERS:
                    if L == old:
                        continue
                    key[s] = L
                    sc = score(key)
                    if sc > cur + 1e-9:
                        cur, old, improved = sc, L, True
                    else:
                        key[s] = old
                key[s] = old
        best_all.append((cur, text(key).strip(), dict(key)))
    best_all.sort(key=lambda t: -t[0])
    seen = set()
    n = sum(len(w) for w in words)
    for sc, t, k in best_all:
        if t in seen:
            continue
        seen.add(t)
        print(f'{sc / n:7.3f}  {t}')
        if len(seen) >= 15:
            break


if __name__ == '__main__':
    main()
