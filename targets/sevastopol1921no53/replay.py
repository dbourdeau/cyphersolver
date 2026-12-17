"""Replay of the Niemiedlenno table (both copies) on the 48 groups of Sevastopol radiogram no. 53.

Run directly, or through docs/_replay.py. Sheet 200 gives the value of a pair; where the copy on sheet 202
gives another letter for the same pair, that letter is listed in POLYPHONY, so every choice between the two
copies is counted as such. Cyrillic is written as two ASCII letters per letter, because the common checker
drops Cyrillic.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {'key': 'key.tsv, key202.tsv', 'transcription': 'ciphertext.txt', 'reading': 'reading_ru.md'}

LETTERS = 'оспкмазуфлеибяжтвнрщыцдшюьгхч'
CODE = {c: a + b for c, (a, b) in zip(LETTERS, ((x, y) for x in 'abcdefgh' for y in 'klmn'))}


def tr(s):
    return ''.join(CODE.get(c, c) for c in s.lower().replace('й', 'и'))


def _lines(name):
    return [l for l in (HERE / name).read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.startswith('#')]


def _table(name, offsets):
    t = {int(a): b for a, b in (l.split('\t') for l in _lines(name)[1:])}
    return [{(c + o) % 100: x for c, x in t.items()} for o in offsets]


A = _table('key.tsv', [0, -13, -14, -3, -13, -11])
B = _table('key202.tsv', [0, -13, -13, -3, -13, -10])
# column 3 of sheet 202 writes 34 for р (a slip: 34 is also ю there); the rule value 24 is used
GROUPS = [g for l in _lines('ciphertext.txt') for g in l.split()]


def pairs():
    n = 0
    for g in GROUPS:
        row = []
        for i in range(0, 6, 2):
            p, c = int(g[i:i + 2]), n % 6
            n += 1
            row.append((p, c, A[c].get(p), B[c].get(p)))
        yield g, row


POLYPHONY = {}
for _g, _row in pairs():
    for p, c, a, b in _row:
        if a and b and a != b:
            POLYPHONY['c%d:%02d' % (c + 1, p)] = [tr(b)]


# the text is cut where a group boundary is also a word boundary (or inside the unread stretch), so that the
# common checker cannot slide one stretch of the reading over another
CUTS = [0, 9, 18, 24, 66, 68, 86, 114, 144]
PARTS = ['на один пят',
         'ь [...] [...] [...] скоба',
         'што [...] [...] [...]',
         'настоящее время действии Авангард с показателем',
         'Не',
         '[м]едленно и Баррикада',
         'показателем Пре[с]тупление Точка',
         'По[с]ланный шифр Рекорд является зап[...]']


def mechanical():
    flat = [('c%d:%02d' % (c + 1, p), tr(a or b) if (a or b) else None)
            for _, row in pairs() for p, c, a, b in row]
    return [('s%d' % (i + 1), [flat[a:b]]) for i, (a, b) in enumerate(zip(CUTS, CUTS[1:]))]


def reading():
    return {'s%d' % (i + 1): tr(s) for i, s in enumerate(PARTS)}


if __name__ == '__main__':
    both = [x for _, row in pairs() for x in row]
    print(len(GROUPS), 'groups,', len(both), 'pairs')
    print('value in sheet 200:', sum(a is not None for _, _, a, _ in both))
    print('value in sheet 202:', sum(b is not None for _, _, _, b in both))
    print('value in either:', sum(bool(a or b) for _, _, a, b in both))
