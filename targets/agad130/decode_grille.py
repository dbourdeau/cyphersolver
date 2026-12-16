#!/usr/bin/env python3
"""Turning grille (Fleissner) of AGAD 1/338/0/1/130, scans 5-6: decode the grid with the grille in key.tsv.

    python3 decode_grille.py            write decryption.txt next to this script
    python3 decode_grille.py --check    compare with decryption.txt and check the grille; exit 1 on a difference

Reads transcription.txt and key.tsv from the folder of this script. Nothing is edited: each cell under a hole is
output as transcribed ('?' kept, a blank hole shown as '·').

The grille (key.tsv) is the set of 81 holes, one per orbit of the 18 x 18 square under rotation by 90 degrees.
Position k is the grille turned k times by 90 degrees clockwise ((r, c) -> (c, 17 - r)). Within a position the holes
are read row by row, left to right. The recto was written in the order 0, 2, 1, 3 (found by the measurement as the
cycle [2, 1, 3, 0]; not a simple rotation sequence, see NOTES.md); the verso through position 0 only.
The check also rebuilds the grille from the verso: its filled cells, less six marks outside the grille (all in
position 3), plus (15,15), a hole with no visible letter on the verso.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
N = 18
OFF_GRID = {(0, 17), (1, 16), (2, 15), (3, 2), (11, 16), (15, 11)}   # verso marks outside the grille
FAINT_HOLE = (15, 15)                                                # hole with no visible letter on the verso
ORDER = (0, 2, 1, 3)


def read_grids(path):
    grids, cur = {}, None
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line or line.startswith('#'):
            continue
        if line in ('[recto]', '[verso]'):
            cur = line[1:-1]; grids[cur] = []; continue
        label, *cells = line.split()
        assert label == 'r%02d' % len(grids[cur]) and len(cells) == N, line
        grids[cur].append(cells)
    assert all(len(grids[k]) == N for k in ('recto', 'verso'))
    return grids


def read_key(path):
    rows = [l.split('\t') for l in open(path, encoding='utf-8').read().split('\n') if l and not l.startswith('#')]
    assert rows[0] == ['row', 'col'], rows[0]
    return {(int(r), int(c)) for r, c in rows[1:]}


def turn(P):
    return {(c, N - 1 - r) for r, c in P}


def orbit(p):
    o = [p]
    for _ in range(3):
        o.append((o[-1][1], N - 1 - o[-1][0]))
    return frozenset(o)


def decode():
    g = read_grids(os.path.join(HERE, 'transcription.txt'))
    G0 = read_key(os.path.join(HERE, 'key.tsv'))
    assert len(G0) == 81 and len({orbit(p) for p in G0}) == 81, 'not a turning grille: 81 holes, one per orbit'
    from_verso = {(r, c) for r in range(N) for c in range(N) if g['verso'][r][c] != '·'} - OFF_GRID | {FAINT_HOLE}
    assert from_verso == G0, 'key.tsv differs from the grille rebuilt from the verso'
    pos = [G0]
    for _ in range(3):
        pos.append(turn(pos[-1]))
    assert set().union(*pos) == {(r, c) for r in range(N) for c in range(N)}, 'the four positions must cover the square'
    out = ['# Decryption of transcription.txt with the grille of key.tsv (decode_grille.py), unedited.',
           '# One line per grille position: the cells under the holes, row by row, one cell per token.',
           '# The joined line after each block removes the spaces. "·" = a hole with nothing written (verso (15,15)).']
    for side, order in (('recto', ORDER), ('verso', (0,))):
        joined = []
        for k in order:
            cells = [g[side][r][c] for r, c in sorted(pos[k])]
            out.append('%s position %d: %s' % (side, k, ' '.join(cells)))
            joined.append(''.join(cells))
        out.append('%s joined: %s' % (side, ''.join(joined)))
    off = ' '.join('(%d,%d)=%s' % (r, c, g['verso'][r][c]) for r, c in sorted(OFF_GRID))
    out.append('# Verso marks outside the grille (not decoded): ' + off)
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    text = decode()
    path = os.path.join(HERE, 'decryption.txt')
    if '--check' in sys.argv:
        ok = open(path, encoding='utf-8').read() == text
        print('decryption.txt matches' if ok else 'decryption.txt DIFFERS')
        sys.exit(0 if ok else 1)
    open(path, 'w', encoding='utf-8').write(text)
    print(text, end='')
