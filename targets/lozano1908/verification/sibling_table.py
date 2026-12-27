"""Lozano's numbers read through Noriega's table (targets/noriega1908/key.tsv), escalation pass of 24 Dec 2026.

Noriega's key (same file, exp. 14710, built and tested on Noriega's own telegrams) is a table of three rows of ten
cells; each row has three tens figures and the unit names the cell. If Lozano's key is the same table numbered
another way, a mapping of rows to tens groups (6 ways) and of cells to units (10 shifts x 2 directions) turns
Noriega's key into a key for Lozano. The 120 mappings are scored on Lozano's training telegrams t1-t3 only with the
es-modern model without spaces; the best one is then applied, unchanged, to every telegram, and every cell Noriega's key does not
fill is printed as '·'. Run from the repository root: python targets/lozano1908/verification/sibling_table.py
"""
import itertools, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
sys.path.insert(0, ROOT)
from lang import lm

GROUPS = {1: 0, 2: 0, 3: 0, 4: 1, 5: 1, 6: 1, 7: 2, 8: 2, 9: 2}


def noriega_cells():
    """(row, cell) -> letter, row = tens group of Noriega's key, cell = unit (0 kept as 0)."""
    cells = {}
    for line in open(os.path.join(ROOT, 'targets/noriega1908/key.tsv'), encoding='utf-8'):
        f = line.rstrip('\n').split('\t')
        if not f[0].isdigit():
            continue
        n = int(f[0])
        row, cell = GROUPS[n // 10], n % 10
        old = cells.setdefault((row, cell), f[1])
        assert old == f[1], (n, old, f[1])
    return cells


def telegrams():
    out, cur = {}, None
    for line in open(os.path.join(ROOT, 'targets/lozano1908/transcription.txt'), encoding='utf-8'):
        if line.startswith('#'):
            continue
        if line.startswith('>'):
            cur = 't%d' % ('ABCD'.index(line[1]) + 1)
            out[cur] = []
            continue
        if cur:
            line = re.sub(r'\[[^\]]*\]', ' | ', line)
            out[cur] += [t for t in line.replace('/', ' ').split() if t.isdigit() or t == '|']
    return out


def key_for(cells, perm, direction, shift):
    key = {}
    for n in range(10, 100):
        row = perm[GROUPS[n // 10]]
        cell = (direction * (n % 10) + shift) % 10
        if (row, cell) in cells:
            key[n] = cells[(row, cell)]
    return key


def decode(key, groups):
    return ''.join(' ' if g == '|' else key.get(int(g), '·') for g in groups)


def main():
    cells = noriega_cells()
    tx = telegrams()
    model = lm.load('es-modern', spaces=False)
    train = [g for t in ('t1', 't2', 't3') for g in tx[t] + ['|']]
    ranked = []
    for perm in itertools.permutations(range(3)):
        for direction in (1, -1):
            for shift in range(10):
                key = key_for(cells, perm, direction, shift)
                text = decode(key, train)
                known = re.sub(r'[ ·]', '', text)
                score = model.per_char(lm.norm(known, 'modern')) if known else -99
                cover = len(known) / max(1, len(re.sub(' ', '', text)))
                ranked.append((score, cover, perm, direction, shift))
    ranked.sort(reverse=True)
    print('mappings tried:', len(ranked))
    for r in ranked[:5]:
        print('  score %.3f  cover %.2f  rows %s  direction %+d  shift %d' % r)
    best = ranked[0]
    key = key_for(cells, best[2], best[3], best[4])
    print('margin over second mapping: %.3f' % (best[0] - ranked[1][0]))
    own = {}
    for line in open(os.path.join(ROOT, 'targets/lozano1908/key.tsv'), encoding='utf-8'):
        f = line.rstrip('\n').split('\t')
        if f[0].isdigit():
            own[int(f[0])] = f[1]
    agree = [n for n in own if n in key and key[n] == own[n]]
    differ = [(n, own[n], key[n]) for n in own if n in key and key[n] != own[n]]
    missing = [(n, own[n]) for n in own if n not in key]
    print('Lozano key.tsv values: %d; same cell in Noriega: %d; differ: %s; cell empty in Noriega: %s'
          % (len(own), len(agree), differ, missing))
    for t in sorted(tx):
        print(t, decode(key, tx[t]))


if __name__ == '__main__':
    main()
