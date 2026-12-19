"""Checks of the rebuilt key, on the reading as published here (reading.txt) against the cipher (transcription.txt).

1. Leave one run out: for each of the seven runs (α β γ δ ε ξ H), take the sign values seen in the other six runs only,
   and count how many letters of the held-out run they give. A letter counts when the held-out letter is among the
   values the other runs show for that sign.
2. Control: the same count when the reading's words are paired with cipher words of the same length at random
   (200 shuffles, seed 1632). Because several signs carry two or three letters, chance is high; the margin matters.
Run: python heldout.py"""
import random
import re
import unicodedata
from collections import defaultdict
import replay

RUNS = 'αβγδεξH'


def letters(w):
    w = unicodedata.normalize('NFD', w.lower().replace('[', '').replace(']', ''))
    return ''.join(c for c in w if c.isascii() and c.isalpha())


def runs():
    """[(run, [(cipher word, plain word)])] using the run marks in transcription.txt."""
    marks, cur = [], None
    for s in replay.text('transcription.txt').splitlines():
        if not s.strip() or s.startswith('#'):
            continue
        for part in re.split(r'(\{[^}]*\})', s.split(' ', 1)[1]):
            if part in ('{%s}' % r for r in RUNS):
                cur = part[1]
            elif not part.startswith('{'):
                for t in part.split():
                    if not t.endswith('|'):
                        marks.append(cur)
    cw = [c for _, c in replay.cipher_words()]
    ws = [w for w, _ in replay.words()]
    assert len(marks) == len(cw) == len(ws)
    out = defaultdict(list)
    for r, c, w in zip(marks, cw, ws):
        out[r].append((c, letters(w)))
    return [(r, out[r]) for r in RUNS]


def score(pairs_by_run):
    good = tot = 0
    for i, (r, pairs) in enumerate(pairs_by_run):
        seen = defaultdict(set)
        for j, (r2, p2) in enumerate(pairs_by_run):
            if j != i:
                for c, w in p2:
                    for s, l in zip(c, w):
                        seen[s].add(l)
        for c, w in pairs:
            for s, l in zip(c, w):
                if s == '?':
                    continue
                tot += 1
                good += l in seen[s]
    return good, tot


if __name__ == '__main__':
    R = runs()
    g, t = score(R)
    print(f'leave one run out: {g}/{t} letters = {g / t:.4f}')
    rng = random.Random(1632)
    flat = [(r, c, w) for r, p in R for c, w in p]
    vals = []
    for _ in range(200):
        bylen = defaultdict(list)
        for _, c, w in flat:
            bylen[len(c)].append(w)
        for k in bylen:
            rng.shuffle(bylen[k])
        it = {k: iter(v) for k, v in bylen.items()}
        sh = defaultdict(list)
        for r, c, w in flat:
            sh[r].append((c, next(it[len(c)])))
        gg, tt = score([(r, sh[r]) for r in RUNS])
        vals.append(gg / tt)
    m = sum(vals) / len(vals)
    sd = (sum((v - m) ** 2 for v in vals) / len(vals)) ** 0.5
    print(f'shuffled pairings (200): mean {m:.4f} sd {sd:.4f} max {max(vals):.4f}; real {g / t:.4f}, z {(g / t - m) / sd:.1f}')
