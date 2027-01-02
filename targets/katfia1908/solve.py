"""Solve the telegram from its letters alone: one-to-one alphabet, simulated annealing, the repository's English letter model
(4-grams, no spaces). Only transcription.txt is read, each doubtful letter in its first shape.
python3 solve.py           16 starts, and 16 starts on the same letters shuffled
python3 solve.py --check   4 starts; the best must equal key.tsv on every letter that occurs four times or more"""
import math, multiprocessing, os, random, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
from lang import lm
A = 'abcdefghijklmnopqrstuvwxyz'
MODEL = lm.load('en-modern', order=4, spaces=False)
memo = {}


def letters():
    with open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8') as f:
        s = ''.join(l.split(' ', 1)[1] for l in f if l.startswith('L'))
    return ''.join(re.findall('[a-z]', re.sub(r'\{(.)[^}]*\}', r'\1', s)))


def score(ct, key):
    p = ''.join(key[c] for c in ct)
    t = 0.
    for i in range(len(p) - 3):
        g = p[i:i + 4]
        if g not in memo:
            memo[g] = float(MODEL.score_idx(MODEL.encode(g)))
        t += memo[g]
    return t / len(p)


def climb(job):
    ct, seed = job
    r = random.Random(seed)
    v = list(A)
    r.shuffle(v)
    key = dict(zip(A, v))
    s = score(ct, key)
    best = (s, dict(key))
    steps = 20000
    for i in range(steps):
        a, b = r.sample(A, 2)
        key[a], key[b] = key[b], key[a]
        n = score(ct, key)
        if n > s or r.random() < math.exp((n - s) * len(ct) / (8 * (1 - i / steps) + .3)):
            s = n
        else:
            key[a], key[b] = key[b], key[a]
        if s > best[0]:
            best = (s, dict(key))
    return best


def run(ct, starts):
    with multiprocessing.get_context('fork').Pool(8) as p:
        return sorted(p.map(climb, [(ct, i) for i in range(starts)]), key=lambda x: -x[0])


if __name__ == '__main__':
    ct = letters()
    R = run(ct, 4 if '--check' in sys.argv else 16)
    s, key = R[0]
    print(f'{len(ct)} letters, best {s:.3f} per letter;', sum(x[0] > s - .001 for x in R), 'of', len(R), 'starts reach it')
    print(''.join(key[c] for c in ct))
    print(' '.join(f'{c}={key[c]}' for c in A if c in ct))
    if '--check' in sys.argv:
        with open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') as f:
            K = dict(l.rstrip('\n').split('\t')[:2] for l in list(f)[1:])
        bad = [c for c in A if ct.count(c) >= 4 and key[c] != K[c]]
        print('differs from key.tsv at:', bad or 'no letter that occurs four times or more')
        sys.exit(bool(bad))
    mixed = list(ct)
    random.Random(1).shuffle(mixed)
    print('the same letters shuffled, best', round(run(''.join(mixed), 16)[0][0], 3))
