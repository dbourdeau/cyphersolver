#!/usr/bin/env python3
"""Decrypt our transcription of Y. Ledón's two letters of Nov. 1922 with the grid held in targets/ledon1925.

ledon1925 is a three-block grid: tens figure 1-3 = block 1, 4-6 = block 2, 7-9 = block 3; the units figure is the
column; every number of a cell has the same letter. A number of a cell ../ledon1925/key.tsv holds is decoded by its
cell even when that number is not listed there (e.g. 25 = a, cell B1_5 of 15). Cells it does not hold are '·' in the
held-key column; key_gloss.tsv gives them from the period glosses, in a second column, marked [..].
Writes decryption.txt and words_<item>.txt.   python decode.py [--check]
"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
KEY = HERE.parent / 'ledon1925' / 'key.tsv'


def cell(n):
    t, u = divmod(int(n), 10)
    return f'B{(t - 1) // 3 + 1}_{u}' if 1 <= t <= 9 else None


def load(path, col):
    k = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            f = line.split('\t')
            k[f[0].strip() if col == 0 else f[2].strip()] = f[1].strip()
    return k


def load_cells():
    byn = load(KEY, 0)
    cells = {}
    for n, v in byn.items():
        c = cell(n)
        if c in cells and cells[c] != v: raise SystemExit(f'cell conflict in held key: {c}')
        cells[c] = v
    return byn, cells


def load_gloss():
    return load(HERE / 'key_gloss.tsv', 0)


def load_words():
    out = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            item, wid, units, typed, ctx = line.split('\t')
            out.append((item, wid, units.split(), typed, ctx))
    return out


def value(u, cells, gloss=None):
    if u == '=': return '='
    c = cell(u.rstrip('?'))
    if c in cells: return cells[c]
    if gloss is not None and c in gloss: return f'[{gloss[c]}]'
    return '·'


def build():
    _, cells = load_cells(); gloss = load_gloss(); words = load_words()
    files = {}
    dec = ['# Mechanical decryption of transcription.txt by the cells of ../ledon1925/key.tsv (· = cell not held)',
           '# letter TAB word id TAB units TAB value (held key) TAB value with key_gloss.tsv ([..] = period gloss) TAB doubtful units']
    for item, wid, units, typed, ctx in words:
        a = ''.join(value(u, cells) for u in units)
        b = ''.join(value(u, cells, gloss) for u in units)
        dec.append(f'{item}\t{wid}\t{" ".join(units)}\t{a}\t{b}\t{" ".join(u for u in units if u.endswith("?"))}')
        files.setdefault(f'words_{item}.txt', [f'# cipher words of {item}, one per line (from transcription.txt)']).append(typed.replace('/', '-').replace('--', '-'))
    files['decryption.txt'] = dec
    return {k: '\n'.join(v) + '\n' for k, v in files.items()}


if __name__ == '__main__':
    out = build()
    if '--check' in sys.argv:
        bad = [k for k, v in out.items() if not (HERE / k).exists() or (HERE / k).read_text(encoding='utf-8') != v]
        print('OK' if not bad else f'stale: {bad}'); sys.exit(1 if bad else 0)
    for k, v in out.items(): (HERE / k).write_text(v, encoding='utf-8')
    print('wrote', ', '.join(out))
