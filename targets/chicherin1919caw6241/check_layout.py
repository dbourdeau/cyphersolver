"""Test the second continuation. Supply Project Gutenberg's pg1342.txt as the argument."""
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
import json
import math
from pathlib import Path
import random
import re
import sys

import numpy as np

import replay
from check_order import training, vec

ORDER = json.loads(replay.text('key.json'))['order']
ENGLISH = '7c13190c04773de0a919e38450ecaac1673fbd572a60bad784ff8421acdfec18'
LETTERS = {c: slice(i, i+1) for i, c in enumerate('abcdefghijklmnopqrstuvwxyz')}
LETTERS['?'] = slice(None)


def model(s):
    x = vec(s)
    assert 0 <= x.min() <= x.max() < 26
    ids = ((x[:-3]*26 + x[1:-2])*26 + x[2:-1])*26 + x[3:]
    a = np.bincount(ids, minlength=26**4).reshape((26,)*4)
    b = a.sum(3)
    c = b.sum(2)
    d = c.sum(1)
    p = (d+1)/(d.sum()+26)
    q = (c+4*p)/(d[:, None]+4)
    r = (b+6*q)/(c[:, :, None]+6)
    return p, q, r, (a+8*r)/(b[:, :, :, None]+8)


def scorer(english):
    models = model(''.join(training())), model(re.sub('[^a-z]', '', english.lower()))
    probs = [np.stack(pair) for pair in zip(*models)]

    @lru_cache(maxsize=150000)
    def transition(seed, span):
        # Axes are start language, current language and up to three previous letters.
        # A missing letter ranges over 26 states. Sum it out when it leaves the history.
        mass = np.eye(2).reshape((2, 2)+(1,)*len(seed))
        for ch in span:
            ctx = seed+ch
            p = probs[len(seed)][(slice(None),)+tuple(LETTERS[c] for c in ctx)]
            mass = (.999*mass + .001*mass[:, ::-1])[..., None]*p
            if len(ctx) > 3:
                mass = mass.sum(axis=2)
            seed = ctx[-3:]
        return mass.reshape(2, 2, -1).sum(2)

    def score(s):
        a = b = .5
        start = 0
        logp = 0.
        for i in range(1, len(s)+1):
            # Three observed letters determine the entire context. Cache these
            # spans and propagate the two language weights between them.
            if i < len(s) and (i < 3 or '?' in s[i-3:i]):
                continue
            m = transition(s[max(0, start-3):start], s[start:i])
            a, b = a*m[0, 0]+b*m[1, 0], a*m[0, 1]+b*m[1, 1]
            logp += math.log10(a+b)
            a, b = a/(a+b), b/(a+b)
            start = i
        return logp

    # Check against direct enumeration with erasures at boundaries and in runs.
    for s in ('?ab?cd', 'ab??ef', 'a?bcde?'):
        words = [s]
        while '?' in words[0]:
            words = [w.replace('?', c, 1) for w in words for c in LETTERS if c != '?']
        assert math.isclose(10**score(s), sum(10**score(w) for w in words), rel_tol=1e-10)
    assert abs(score('??????')) < 1e-10
    return score


def layouts(seq):
    assert seq[7] == 'sifxa' and seq[48] == 'ennkt'
    for late in range(4):
        for after in range(18):  # zero means no internal loss
            remaining = 16-late-int(after > 0)
            for head in range(remaining+1):
                turn = remaining-head
                z = ['?']*head + seq[:after] + ['?']*int(after > 0) + seq[after:18]
                yield (head, after, turn, late), replay.pack(
                    z + ['?']*turn + seq[18:49] + ['?']*late + seq[49:])


def audit(score, seq, masked):
    scores = {k: score(replay.decrypt(ct, ORDER)) for k, ct in layouts(seq)}
    ranked = sorted(scores, key=scores.get, reverse=True)
    assert len(ranked) == 1048
    print('Layouts (initial loss, internal loss after survivor, page loss, late loss)')
    for k in ranked[:3]+[(12, 0, 4, 0)]:
        print(ranked.index(k)+1, k, round(scores[k]-scores[ranked[0]], 3))
    assert ranked[0] == (12, 8, 3, 0)
    base = score(replay.decrypt(masked, ORDER))
    swaps = []
    for i, j in combinations(range(27), 2):
        key = ORDER.copy()
        key[i], key[j] = key[j], key[i]
        swaps.append((score(replay.decrypt(masked, key))-base, (i+1, j+1)))
    ties = [pair for x, pair in swaps if abs(x) < 1e-8]
    rng = random.Random(6241)
    best = max(score(replay.decrypt(masked, rng.sample(ORDER, 27))) for _ in range(200))
    print('Masked swaps', len(swaps), 'better', sum(x > 1e-8 for x, _ in swaps), 'ties', ties)
    print('Best of 200 random orders relative to D27', round(best-base, 3))
    assert ties == [(1, 2)] and max(swaps)[0] < 1e-8 and best < base


def main():
    english = Path(sys.argv[1]).read_text(encoding='utf-8')
    assert sha256(english.encode('utf-8')).hexdigest() == ENGLISH
    score = scorer(english)
    d = replay.groups('transcription.txt')
    ct, copies = replay.streams()['final']
    print('Composite')
    def field(z):
        return z if re.fullmatch('[a-z?]{5}', z) else '?????'
    composite = [''.join(k if f == '?' else f for f, k in zip(field(a), field(b)))
                 for a, b in zip(d['lastF'], d['lastK'], strict=True)]
    audit(score, composite, ct)
    print('F alone')
    audit(score, d['lastF'], copies['F'])
    # If the gap came one group later, field 22 would be unavailable.
    touched = {i+1 for i, c in enumerate(replay.decrypt('?'*105+'x'*5+'?'*565, ORDER)) if c == 'x'}
    words = [r for r in replay.rows('alignment.tsv') if r['part'] == 'final'
             and any(int(r['start']) <= i <= int(r['end']) for i in touched)]
    assert all(r['status'] in ('corrected', 'unread') for r in words)
    print('Field 22 touches only corrected or unread segments at cells', sorted(touched))


if __name__ == '__main__':
    main()
