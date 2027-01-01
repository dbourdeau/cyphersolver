"""Reruns, with numpy alone, the two tests that this folder can show in full.

    python check.py            print the tests; write decryption.txt
    python check.py --check    fail if decryption.txt is not what key.tsv gives for signs.tsv

1. blind_key.tsv, learnt by solver.py on 48 other lines (725 signs, not printed), is applied unchanged to the 17 lines of signs.tsv.
2. Every sign with purple strokes added is scored in its line twice: by its first strokes, and by its shape with the added strokes."""
import csv, pathlib, sys
import numpy as np
D = pathlib.Path(__file__).resolve().parent; AZ = 'abcdefghijklmnopqrstuvwxyz'
rows = list(csv.DictReader(open(D / 'signs.tsv', encoding='utf-8'), delimiter='\t')); LINES = {}
for r in rows: LINES.setdefault(r['line'], []).append(r)
K = {}
for r in csv.DictReader(open(D / 'key.tsv', encoding='utf-8'), delimiter='\t'): K[r['sign']] = r['letters']
B = list(csv.DictReader(open(D / 'blind_key.tsv', encoding='utf-8'), delimiter='\t'))
SEEN = {r['sign']: int(r['seen']) for r in B}; E = np.array([[float(r[c]) for c in AZ] for r in B]).T
IX = {r['sign']: i for i, r in enumerate(B)}; E = .97 * E / E.sum(1, keepdims=True) + .03 / len(B)


def triples():
    C = np.load(D / 'letter_triples.npz')['counts'].astype(float); C *= 1e5 / C.sum(); b = C.sum(0); u = C.sum((0, 1)); u /= u.sum()
    t = b.sum(1, keepdims=True); P2 = b / (t + 20) + 20 / (t + 20) * u
    t = C.sum(2, keepdims=True); P3 = C / (t + 40) + 40 / (t + 40) * P2[None]
    return .995 * P3 + .005 / 27


P3 = triples(); MISS, FALSE = .09, .04


def weights(r, shape=None):
    """how likely each letter is to give this sign"""
    s = shape or r['first strokes']; alt = [] if shape or not r['other choices'] else r['other choices'].split('|')
    o = [(s, .6 if alt else 1.)] + [(a, .4 / len(alt)) for a in alt]; o = [(IX[a], w) for a, w in o if a in IX]
    return sum(w * E[:, i] for i, w in o) + 1e-12 if o else np.ones(26)


def run(W, breaks, back=False):
    """log likelihood of one line under the letter-triple model; with back, also the likeliest letter of each sign"""
    F = []; S = []; ll = 0.
    for t, (w, m) in enumerate(zip(W, breaks)):
        if t == 0: f = np.zeros((27, 26)); f[26] = P3[26, 26, :26] * w
        else:
            a, s = (FALSE, (1 - FALSE) * 5) if m else (1 - MISS, MISS); p = F[-1]
            f = np.zeros((27, 26)); f[:26] = a * np.einsum('hi,hij->ij', p, P3[:, :26, :26]); f[26] = s * (p * P3[:, :26, 26]).sum(0) @ P3[:26, 26, :26]; f *= w
        z = f.sum(); F.append(f / z); S.append(z); ll += np.log(z)
    if not back: return ll
    G = np.ones((27, 26)); out = []
    for t in range(len(W) - 1, -1, -1):
        out.append(AZ[(F[t] * G).sum(0).argmax()])
        if t:
            a, s = (FALSE, (1 - FALSE) * 5) if breaks[t] else (1 - MISS, MISS); H = W[t] * G
            G = (a * np.einsum('hij,ij->hi', P3[:, :26, :26], H[:26]) + s * P3[:, :26, 26] * (P3[:26, 26, :26] @ H[26])) / S[t]
    return ll, ''.join(out[::-1])


def key(s):
    """letters key.tsv gives for a shape: the longest listed name that fits"""
    v = K.get(s) or K.get(s.split('[')[0]) or '?'
    return v.upper() if len(v) == 1 else '(' + '/'.join(v.upper()) + ')'


def main():
    out = ['# The unedited output of key.tsv on the first strokes of signs.tsv. (A/G) one of these, told apart by height; ? no sure value.', '']
    for k, l in LINES.items():
        s = ''.join((' ' if r['break before'] and i else '') + key(r['first strokes']) for i, r in enumerate(l)); out.append(f"{k}, page {l[0]['node']}, {l[0]['date']}: {s}")
    text = '\n'.join(out) + '\n'; p = D / 'decryption.txt'
    if '--check' in sys.argv:
        if not p.exists() or p.read_text(encoding='utf-8') != text: sys.exit('decryption.txt differs')
        return print('decryption.txt: ok')
    p.write_text(text, encoding='utf-8')
    W = {k: [weights(r) for r in l] for k, l in LINES.items()}; M = {k: [bool(r['break before']) for r in l] for k, l in LINES.items()}; n = len(rows)
    score = lambda w: sum(run(w[k], M[k]) for k in w) / n
    print('1. the blind key on lines it was not learnt from\n'); right = tot = 0
    for k, l in LINES.items():
        got = run(W[k], M[k], True)[1]; want = ''.join(r['letter'] for r in l); ok = [a == b for a, b in zip(got, want) if b != '?']; right += sum(ok); tot += len(ok)
        print(f'   {k:10} {got:26} read as {want}')
    print(f'\n   letters the same as in the reading: {right} of {tot} ({right / tot:.0%})')
    real = score(W); rng = np.random.default_rng(1); N = 100
    sh = np.array([score({k: [w[i] for i in rng.permutation(len(w))] for k, w in W.items()}) for _ in range(N)])
    pk = np.array([score({k: [w[q] for w in v] for k, v in W.items()}) for q in (rng.permutation(26) for _ in range(N))])
    print(f'   score per sign {real:.3f}; signs shuffled inside each line: mean {sh.mean():.3f}, best of {N} {sh.max():.3f} (z {(real - sh.mean()) / sh.std():.1f}); letters of the key dealt out at random: best of {N} {pk.max():.3f}')
    print('\n2. purple strokes: which layer carries the text?\n'); res = []
    for k, l in LINES.items():
        for i, r in enumerate(l):
            a, b = r['first strokes'], r['with added strokes']
            if r['pencil of the added strokes'] != 'purple' or a == b or min(SEEN.get(a, 0), SEEN.get(b, 0)) < 3: continue
            f = lambda s: run([weights(r, s) if j == i else w for j, w in enumerate(W[k])], M[k]); d = f(a) - f(b); res.append(d); print(f"   {k:10} sign {i + 1:2}  {a:8} -> {b:10} log odds for the first strokes {d:+.1f}")
    print(f'\n   first strokes fit the line better on {sum(d > 0 for d in res)} of {len(res)}; sum of log odds {sum(res):+.1f}')
    print('   (left out: signs where either shape was seen fewer than 3 times when the key was learnt)\n')
    for k in LINES:
        e = [r['pencil of the added strokes'] == 'purple' for r in LINES[k]]
        if any(e): print(f"   {k:10} first strokes: {run(W[k], M[k], True)[1]:20} with the purple: {run([weights(r, r['with added strokes'] or None) if x else w for r, x, w in zip(LINES[k], e, W[k])], M[k], True)[1]}")


if __name__ == '__main__': main()
