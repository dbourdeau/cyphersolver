#!/usr/bin/env python3
"""Apply the two grilles of this folder, unchanged, to letters no. 128 (page 1) and no. 143 (scan 3).

    python3 nr128_143_decode.py            write the three decryption files next to this script
    python3 nr128_143_decode.py --check    compare with the files; exit 1 on a difference

No. 128: s2-3_key.tsv (17 x 17), turns 0, 3, 2, 1. No. 143: key.tsv (18 x 18), turns 3, 2, 1, 0. Nothing is edited.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
JOBS = (('nr128_transcription.txt', 's2-3_key.tsv', 17, (0, 3, 2, 1), 'nr128_decryption.txt'),
        ('nr143_transcription_blind.txt', 'key.tsv', 18, (3, 2, 1, 0), 'nr143_decryption_blind.txt'),
        ('nr143_transcription.txt', 'key.tsv', 18, (3, 2, 1, 0), 'nr143_decryption.txt'))


def lines(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return [l.split() for l in f if l.strip() and not l.startswith(('#', 'row'))]


def rot(r, c, k, n):
    for _ in range(k):
        r, c = c, n - 1 - r
    return r, c


def decode(src, key, n, order):
    grid = lines(src)
    assert len(grid) == n and all(len(r) == n for r in grid), src
    holes = [(int(x[0]), int(x[1])) for x in lines(key)]
    out = []
    for step, k in enumerate(order):
        out.append('## step %d (turn %d)' % (step, k))
        rows = {}
        for r, c in sorted(rot(r, c, k, n) for r, c in holes):
            rows.setdefault(r, []).append(grid[r][c])
        out += ['r%02d: %s' % (r, ' '.join(v)) for r, v in sorted(rows.items())]
    return '\n'.join(out) + '\n'


bad = 0
for src, key, n, order, dst in JOBS:
    text, path = decode(src, key, n, order), os.path.join(HERE, dst)
    if '--check' in sys.argv:
        with open(path, encoding='utf-8') as f:
            same = f.read() == text
        print(dst, 'same' if same else 'DIFFERENT')
        bad += not same
    else:
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
sys.exit(1 if bad else 0)
