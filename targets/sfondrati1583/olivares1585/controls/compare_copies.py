#!/usr/bin/env python3
"""python compare_copies.py [NNN FILE] -> sets each blind second copy (second_copy_NNN.txt, first cipher page) beside the frozen first copy (first_copy_NNN.txt)
and writes COPIES.txt; with a letter and a file, prints that comparison only. Copies: L01<TAB>signs, clear words between < >, notation of targets/genova1418/SIGNS.md.
The signs are aligned over the whole page (difflib on the base signs), so the two copies may number their lines differently.
Taken as the same notation: ? is dropped; the order of the marks above and below is free; p as right mark after a number or after a, r, v is e (the copyist of 79, 80
and 83 names two drawings of one mark); a ring, or a wavy bar over a sign that has any other mark, means cancelled (a plain number under a bar has none).
Not folded, so counted as differences: Jim / sim, Si / 8|, 2@ / 26, Hem / hem."""
import collections, difflib, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent)); sys.dont_write_bytecode = True
from decode import dec


def fold(t):
    c = '°' if '°' in t or '~' in t and re.search(r"[|e+.@p,;'^:*]", t) else ''
    t = re.sub('[?~°]' if c else '[?]', '', t)
    t = re.sub(r'^(\d+|[arv])p', r'\1e', t)
    m = re.fullmatch(r"(.*?)([*:'^,;=]*)", t)
    return m[1] + ''.join(sorted(m[2])) + c


def base(t):
    return re.match(r'\d+|[A-Za-zΔ{]+|.', re.sub(r'^([a-z])[e]', r'\1', t)).group()


def val(t):
    v = dec(t.rstrip('~'))[0]
    return v


def load(f, page1):
    out = []
    for l in open(f, encoding='utf-8'):
        l = l.rstrip('\n')
        if '\t' in l and l[0] != '#':
            n, b = l.split('\t', 1)
            if not page1 or '.' not in n or n.startswith('1.'):
                out += [(n, t) for t in re.sub(r'<[^>]*>', '', b).split() if t != '/']
    return out


def places(L):
    "word of each sign of the first copy, cancelled signs included"
    flat, k, w = [], 0, []
    for l in (H.parent / f'words_{L}.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        c = l.split('\t')
        w += [c[1]] * len(c[2].split())
    for l in (H.parent / f'transcription_{L}.txt').read_text(encoding='utf-8').splitlines():
        if l[0] != '#':
            for t in re.sub(r'<[^>]*>|\[\[.*?\]\]', '', l.split(None, 1)[1]).split():
                flat.append('(cancelled)' if '°' in t else w[k]); k += '°' not in t
    return flat


def compare(L, f):
    A, B, W = load(H / f'first_copy_{L}.txt', True), load(f, False), places(L)
    x, y = [fold(t) for _, t in A], [fold(t) for _, t in B]
    pairs, only = [], []
    for op, a, b, c, d in difflib.SequenceMatcher(None, [base(t) for t in x], [base(t) for t in y], autojunk=False).get_opcodes():
        k = min(b - a, d - c)
        pairs += [(a + i, c + i) for i in range(k)]
        only += [('first', i) for i in range(a + k, b)] + [('second', j) for j in range(c + k, d)]
    n = len(A)
    sb = sum(base(x[i]) == base(y[j]) for i, j in pairs)
    st = sum(x[i] == y[j] for i, j in pairs)
    same = lambda i, j: x[i] == y[j] or ('?' != val(x[i]) == val(y[j]) and '°' not in x[i] + y[j])
    sv = sum(same(i, j) for i, j in pairs)
    o = [f'1418,{L}: first copy {n} signs, second copy {len(B)}; same base {sb} ({100 * sb / n:.1f} %); same sign {st} ({100 * st / n:.1f} %); same sign or same value {sv} ({100 * sv / n:.1f} %)']
    o += [f'    {A[i][0]} {W[i]}: {A[i][1]} [{val(x[i]) or "cancelled"}] | {B[j][0]} {B[j][1]} [{val(y[j]) or "cancelled"}]' for i, j in pairs if not same(i, j)]
    o += [f'    only in the {s} copy: ' + (f'{A[i][0]} {W[i]}: {A[i][1]}' if s == 'first' else f'{B[i][0]} {B[i][1]}') for s, i in only]
    return o


if __name__ == '__main__':
    if len(sys.argv) == 3:
        print('\n'.join(compare(sys.argv[1], sys.argv[2])))
    else:
        o = []
        for L in ('46', '145', '79', '80', '83'):
            f = H / f'second_copy_{L}.txt'
            o += compare(L, f) if f.exists() else [f'1418,{L}: no second copy']
        (H / 'COPIES.txt').write_text('\n'.join(o) + '\n', encoding='utf-8', newline='\n')
        print('\n'.join(o))
