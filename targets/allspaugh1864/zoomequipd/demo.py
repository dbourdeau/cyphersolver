"""The solver on a cipher whose answer is known: English from a text file, one made-up sign per letter, then spoilt.

    python demo.py TEXTFILE [confusion=0.25] [misreading=0.08] [seed=1]

confusion: chance that a sign is taken for a look-alike; misreading: chance that it is taken for any sign at all. About 1,000 signs.
The solver sees neither the text nor the made-up key. Prints the share of letters it gets right."""
import collections, pathlib, random, re, sys
import numpy as np
import solver
D = pathlib.Path(__file__).resolve().parent


def models():
    """letter pairs and triples from letter_triples.npz, smoothed as solver.lm does"""
    C = np.load(D / 'letter_triples.npz')['counts'].astype(float); C *= 1e5 / C.sum()
    b = C.sum(0); u = C.sum((0, 1)); u /= u.sum(); P2 = np.zeros((27, 27)); P3 = np.zeros((27, 27, 27))
    for i in range(27):
        t = b[i].sum(); l = t / (t + 20); P2[i] = l * b[i] / max(t, 1e-9) + (1 - l) * u
    for i in range(27):
        for j in range(27):
            t = C[i, j].sum(); l = t / (t + 40); P3[i, j] = l * C[i, j] / max(t, 1e-9) + (1 - l) * P2[j]
    return .995 * P2 + .005 / 27, .995 * P3 + .005 / 27


def main(path, confusion=.25, misreading=.08, seed=1, n=1000):
    rnd = random.Random(seed); words = re.findall('[a-z]+', open(path, encoding='utf-8', errors='ignore').read().lower())
    i = rnd.randrange(len(words) // 2); text = []
    while sum(map(len, text)) < n: text.append(words[i]); i += 1
    letters = list('abcdefghijklmnopqrstuvwxyz'); rnd.shuffle(letters); family = {c: k // 4 for k, c in enumerate(letters)}
    lines = [[]]; truth = []
    for w in text:
        if len(lines[-1]) > 14: lines.append([])
        for j, c in enumerate(w):
            s = c
            if rnd.random() < confusion: s = rnd.choice([x for x in letters if family[x] == family[c]])
            if rnd.random() < misreading: s = rnd.choice(letters)
            lines[-1].append(({'sign ' + s: 1.}, j == 0 and rnd.random() > .1)); truth.append(ord(c) - 97)
    kinds = sorted({k for l in lines for w, _ in l for k in w}); P2, P3 = models()
    ll, E, post = solver.solve(solver.pack(lines, kinds), P2, P3, seed, R=400, keep=8)
    got = post[0].argmax(1); print(f'{len(truth)} signs, {len(kinds)} shapes: {np.mean(got == truth):.0%} of letters right')
    print('text   ', ''.join(chr(97 + c) for c in truth[:70])); print('solver ', ''.join(chr(97 + c) for c in got[:70]))


if __name__ == '__main__':
    a = sys.argv[1:]; main(a[0], *map(float, a[1:3]), *map(int, a[3:4])) if a else print(__doc__)
