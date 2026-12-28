"""Adapter for docs/_replay.py: the route and code list of key.json applied to transcription.txt, against reading.md.

The route is the one key.json describes (grid 1: 8 rows, tokens 1-54; grid 2: 7 rows, tokens 55-107; columns 6 up,
1 down, 5 up, 2 down, 4 up, 3 down; the nulls and the commencement word are the token numbers key.json lists).
A plain word's value is the word itself ("+" = and). The code words get the meanings key.json gives them (taken from
the printed Official Records text only; the reading marks every one of them as a hole); rig, which key.json leaves
undecided, gets no value.
"""
import pathlib, re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt', 'reading': 'reading.md'}

CODES = {'ink': 'Nashville', 'muscle': 'Sherman', 'maxim': 'Maj Gen Schofield', 'was': 'forces', 'rig.': None}
GRIDS = [
    ('dispatch 1 (Sherman, relayed)', 8, [(6, 'up', 1, 10, {1, 10}), (1, 'down', 11, 18, set()), (5, 'up', 19, 27, {27}),
                                          (2, 'down', 28, 36, {36}), (4, 'up', 37, 45, {45}), (3, 'down', 46, 54, {54})]),
    ('dispatch 2 (Schofield)', 7, [(6, 'up', 55, 63, {55, 63}), (1, 'down', 64, 72, {71, 72}), (5, 'up', 73, 81, {73, 81}),
                                   (2, 'down', 82, 90, {89, 90}), (4, 'up', 91, 99, {91, 99}), (3, 'down', 100, 107, {107})]),
]


def tokens():
    out = []
    for line in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('L'):
            out += line.split()[1:]
    return out


def grid(toks, rows, blocks):
    g = [[None] * 6 for _ in range(rows)]
    for col, way, a, b, nulls in blocks:
        words = [toks[i - 1] for i in range(a, b + 1) if i not in nulls]
        assert len(words) == rows, (col, len(words))
        order = range(rows) if way == 'down' else range(rows - 1, -1, -1)
        for r, w in zip(order, words):
            g[r][col - 1] = w
    return [w for row in g for w in row]


def value(w):
    if w.lower() in CODES:
        return CODES[w.lower()]
    return 'and' if w == '+' else w


def mechanical():
    toks = tokens()
    return [(label, [[(w, value(w))] for w in grid(toks, rows, blocks)]) for label, rows, blocks in GRIDS]


def reading():
    text = (H / 'reading.md').read_text(encoding='utf-8')
    paras = re.findall(r'^\d\. "(.*)"\s*$', text, re.M)
    out = {}
    for (label, _, _), p in zip(GRIDS, paras):
        p = re.sub(r'\s*\([^)]*\)', '', p)          # the word on the sheet, given in ( ) after an emendation
        p = re.sub(r'\{([^}]*)\}', r'[\1]', p)      # probable words are marked like emendations
        p = re.sub(r'\[([^]]*)\]', lambda m: '[' + m.group(1).replace(' ', '') + ']', p)  # one code word, one bracket
        out[label] = p
    return out
