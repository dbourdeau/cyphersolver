"""Partial, auditable alignment for Cyphersolver 5464. Python 3, no downloads.
Each integer below is 10 * row + column on the museum's IIIF 180-degree view.
Two parts of the same inscription are compared. No attempt is made to turn
uncertain word identifications into filled cells.
"""
from itertools import product
from pathlib import Path
import csv

# Only the positions are assumed. Read the actual strings, including uncertainty
# marks, from the working inventory. Geometry cannot certify those readings.
cells = {}
anchor = (62, 71, 73, 75)
def transform(k, flip):
    r, c = divmod(k, 10)
    return 10 * (9-r if flip & 2 else r) + (7-c if flip & 1 else c)

def pass_cells(mask, flip):
    return tuple(sorted(transform(k, flip) for k in mask))

def read(path):
    return ' '.join(cells.get(k, f'[{k}]') for k in path)

def masks():
    # An 8 x 6 grille flipped about its two axes covers every position once
    # iff the base mask contains exactly one point of every four-point orbit.
    orbits = [pass_cells((10*r+c,), 0) for r in range(1,5) for c in range(1,4)]
    options = []
    for (p,) in orbits:
        orbit = {transform(p,t) for t in range(4)}
        forced = orbit.intersection(anchor)
        assert len(forced) <= 1
        options.append(sorted(forced or orbit))
    yield from product(*options)

def contains(seq, run):
    return any(seq[i:i+len(run)] == run for i in range(len(seq)-len(run)+1))

if __name__ == '__main__':
    here = Path(__file__).parent
    with (here/'grid.tsv').open(encoding='utf-8') as f:
        rows = list(csv.reader(f, delimiter='\t'))
    assert len(rows)==9 and all(len(r)==7 for r in rows)
    assert rows[0] == ['row'] + ['c'+str(i) for i in range(1,7)]
    for r, row in enumerate(rows[1:], 1):
        assert row[0] == str(r)
        for c, value in enumerate(row[1:], 1):
            k = 10*r + c
            assert value and (not value.startswith('[') or value==f'[{k}]')
            cells[k] = value
    with (here/'alignment.tsv').open(encoding='utf-8') as f:
        tests = list(csv.DictReader(f, delimiter='\t'))
    assert tuple(int(t['grid_180']) for t in tests) == anchor
    assert all(t['dark_group']==rows[k//10][k%10] for k,t in zip(anchor,tests))
    with (here/'instruction.tsv').open(encoding='utf-8') as f:
        lines = list(csv.DictReader(f, delimiter='\t'))
    assert all(t['light_phrase'] in lines[int(t['line_270'])-1]['working_German'] for t in tests)
    assert [t['status'] for t in tests] == ['proposed','uncertain','disputed','disputed']
    assert all('[?]' in t['dark_group'] for t in tests[1:])
    assert '[?]' in tests[1]['light_phrase'] and '[?]' in cells[65]
    print('Inventory and line references checked. Conditional slots:',len(anchor),'of',len(cells))
    print('No automatic handwriting comparison or word-match count.')
    for flip, label in enumerate(['anchor','left-right','top-bottom','half-turn']):
        path = pass_cells(anchor, flip)
        print(label, path, read(path))
    opening, middle, sign = (21,23,25,32), (11,13,15,33,36,42,54), (65,72)
    counts = [0]*6
    other = [0,0]
    for m in masks():
        counts[0] += 1
        a = pass_cells(m, 0)
        if not contains(a, anchor): continue
        counts[1] += 1
        if pass_cells(m, 2)[:len(opening)] != opening: continue
        counts[2] += 1
        if not contains(pass_cells(m,1), sign): continue
        counts[3] += 1
        paths = [pass_cells(m, f) for f in range(4)]
        if any(path[:3] == (11,13,15) for path in paths):
            other[0] += 1
            if any(path[-2:] == (82,84) for path in paths): other[1] += 1
            assert any(path[-3:] == (82,84,86) for path in paths)
        if a[:len(middle)] != middle: continue
        counts[4] += 1
        if contains(a, middle + anchor): counts[5] += 1
        print('Candidate', a, read(a))
    print('Successive mask counts:', *counts)
    print('Additional first/last row test:', *other)
    assert counts==[65536,24576,2048,2048,1,0] and other==[512,0]
