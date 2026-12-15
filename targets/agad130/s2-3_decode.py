#!/usr/bin/env python3
"""Turning grille (Fleissner) 17 x 17 of AGAD 1/338/0/1/130, scans 2-3: decode the block with s2-3_key.tsv.

    python3 s2-3_decode.py            write s2-3_decryption.txt next to this script
    python3 s2-3_decode.py --check    compare with s2-3_decryption.txt and check the grille; exit 1 on a difference

Reads s2-3_transcription.txt (and s2-3_passes.txt for the A|B view) and s2-3_key.tsv from the folder of this script.
Nothing is edited: each cell under a hole is output as transcribed ('?' kept).

Grid layout: scan 2 holds rows 0-13 of grid 1 (its blank cell at row 8, col 8 is the unused centre); scan 3 left
holds grid 2 (blank centre likewise); scan 3 right holds rows 0-6 of grid 3 (the writer used only those rows of the
last grid). Step s uses the step-0 holes turned clockwise k times, k = (0, 3, 2, 1)[s]; within a step the holes
are read row by row, left to right. Same grille and same order as the three grids of letter no. 129, which carry a
period plaintext (see NOTES.md).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
N = 17
ORDER = (0, 3, 2, 1)
BLOCKS = ('[v2]', '[v3 left]', '[v3 right]')


def rot(rc, k):
    r, c = rc
    for _ in range(k % 4):
        r, c = c, N - 1 - r
    return r, c


def read_key():
    H = []
    for line in open(os.path.join(HERE, 's2-3_key.tsv'), encoding='utf-8'):
        if line.startswith('#') or line.startswith('row'):
            continue
        r, c = map(int, line.split())
        H.append((r, c))
    return H


def check_key(H):
    assert len(H) == 72 and len(set(H)) == 72, 'need 72 distinct holes'
    cover = [rot(h, k) for h in H for k in range(4)]
    assert len(set(cover)) == 288 and (N // 2, N // 2) not in cover, 'holes must cover every cell but the centre once'


def read_blocks(path, section=None):
    blocks, cur, on = {}, None, section is None
    for line in open(os.path.join(HERE, path), encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('## pass '):
            on = (line[8:].strip() == section); continue
        if not on or not line or line.startswith('#'):
            continue
        if line in BLOCKS:
            cur = line; blocks[cur] = []; continue
        label, *cells = line.split()
        assert label == 'r%02d' % len(blocks[cur]) and len(cells) == N, line
        blocks[cur].append(cells)
    return blocks


def decode(blocks, H):
    out = []
    for gi, b in enumerate(BLOCKS):
        rows = blocks[b]
        for s in range(4):
            cells = sorted(rot(h, ORDER[s]) for h in H)
            toks = [rows[r][c] for r, c in cells if r < len(rows) and rows[r][c] != '_']
            out.append(('grid %d (%s), step %d' % (gi + 1, b[1:-1], s), toks))
    return out


def render(H):
    cons = decode(read_blocks('s2-3_transcription.txt'), H)
    A = decode(read_blocks('s2-3_passes.txt', 'A'), H)
    B = decode(read_blocks('s2-3_passes.txt', 'B'), H)
    lines = ['# Decryption of AGAD 1/338/0/1/130 scans 2-3 with s2-3_key.tsv (written by s2-3_decode.py; do not edit).',
             '# For each step: the merged transcription, then the A|B view ((a|b) where the two blind passes differ).']
    for (lab, c), (_, a), (_, b) in zip(cons, A, B):
        lines.append('[%s]' % lab)
        lines.append(''.join(c))
        lines.append(''.join(x if x == y else '(%s|%s)' % (x, y) for x, y in zip(a, b)))
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    H = read_key(); check_key(H)
    text = render(H)
    target = os.path.join(HERE, 's2-3_decryption.txt')
    if '--check' in sys.argv:
        ok = open(target, encoding='utf-8').read() == text
        print('s2-3_decryption.txt', 'OK' if ok else 'DIFFERS'); sys.exit(0 if ok else 1)
    open(target, 'w', encoding='utf-8').write(text); print('wrote', target)
