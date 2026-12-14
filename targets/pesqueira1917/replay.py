"""Replay the six cipher runs across physical lines and count the marked words."""
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.tsv', transcription='transcription.txt', reading='reading.md')
BRACKETS = re.compile('⟦([^⟧]+)⟧')


def text(name):
    return (ROOT / name).read_text(encoding='utf-8')


def table():
    rows = csv.DictReader(text('key.tsv').splitlines(), delimiter='\t')
    return {r['code']: r['letter'] for r in rows}


def lines():
    return [s for s in text('transcription.txt').splitlines() if not s.startswith('#')]


def runs():
    joined = re.sub(r'⟧\s*⟦', ' ', ' '.join(lines()))
    return [s.replace('?', '').replace('/', ' ').split() for s in BRACKETS.findall(joined)]


def mechanical():
    key = table()
    for i, run in enumerate(runs(), 1):
        yield f'R{i}', [[(s, key.get(s)) for s in run]]


def passages():
    # The replay aligner takes one hole per missing word. Expand the sized marks.
    return {f'R{i}': re.sub(r'\[\.\.\. (\d+)\]', lambda m: ' '.join(['[…]']*int(m[1])), s)
            for i, s in enumerate(BRACKETS.findall(text('reading.md')), 1)}


# Editorial lengths of the holes in the upper, unspaced runs, in groups.
# One # per obscured letter keeps the aligner from dropping the surviving
# letters on either side of incomplete figures. A row still has one word per hole.
SPANS = {'R1': [2, 5, 2, 4, 3], 'R2': [7], 'R3': [8, 4],
         'R4': [8, 1, 1, 2, 8, 2, 2, 2, 13]}


def reading():
    out = passages()
    for label, sizes in SPANS.items():
        assert out[label].split() == ['[…]'] * len(sizes)
        assert sum(sizes) == len(runs()[int(label[1:]) - 1])
        out[label] = ' '.join('#' * size for size in sizes)
    return out


def decrypt():
    key = table()
    def emit(m):
        body = re.sub(r'[0-9_]{2}', lambda c: key.get(c[0], '_'), m[1])
        return '⟦' + body + '⟧'
    return ''.join(BRACKETS.sub(emit, s) + '\n' for s in lines())


def check():
    key = table()
    for n in range(1, 100):
        row, col = divmod(n - 1, 26)
        assert key[f'{n:02}'] == chr(65 + (ord('EMCK'[row])-65 + col) % 26)
    assert text('decryption.txt') == decrypt()
    assert runs()[4] == ['44', '55', '25', '11', '15', '77', '69']
    for name in ('validation.tsv', 'conjectures.tsv', 'runs.tsv', 'runs_rechecked.tsv'):
        data = [s.split('\t') for s in text(name).splitlines() if not s.startswith('#')]
        assert all(key.get(c, '?') == value for c, value in data)
        assert len([c for c, _ in data if c != 'CLEAR']) == 115
    pairs = [s.split('\t') for s in text('validation.tsv').splitlines() if not s.startswith('#')]
    assert [[c, key.get(c, '?')] for run in runs() for c in run] == pairs
    assert [len(r) for r in runs()] == [16, 7, 12, 39, 7, 34]
    assert len(reading()) == len(runs()) == 6
    words = holes = 0
    for label, blocks in mechanical():
        ws = passages()[label].split()
        n = sum(w.startswith('[') for w in ws)
        words += len(ws)
        holes += n
        print(label, len(blocks[0]), 'groups,', len(ws), 'words,', n, 'holes')
        if label in ('R5', 'R6'):
            folded = ''.join(ch for ch in unicodedata.normalize('NFD', ''.join(ws).upper()) if 'A' <= ch <= 'Z')
            assert folded == ''.join(v for _, v in blocks[0])
        else:
            assert n == len(ws)
    assert (words, holes) == (27, 18)
    print('cipher words', words, 'holes', holes, 'share', round(1 - holes / words, 4))
    profile = json.loads(text('profile.json'))['outcome']
    entry = profile['texts'][0]
    assert (entry['cipher_words'], entry['holes']) == (words, holes)
    assert entry['read_share'] == profile['fraction_read'] == round(1 - holes / words, 4)
    for line in text('SHA256SUMS.txt').splitlines():
        digest, name = line.split('  ')
        assert sha256((ROOT / name).read_bytes().replace(b'\r', b'')).hexdigest() == digest, name


if __name__ == '__main__':
    check()
