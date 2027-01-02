"""Replay the thirteen cipher runs across both sheets and count the marked words."""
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


def lines(sheet=None):
    out = []
    cur = 1
    for s in text('transcription.txt').splitlines():
        if s.startswith('# Sheet 2'):
            cur = 2
            continue
        if s.startswith('#'):
            continue
        if sheet is None or cur == sheet:
            out.append(s)
    return out


def runs(sheet=None):
    joined = re.sub(r'⟧\s*⟦', ' ', ' '.join(lines(sheet)))
    return [s.replace('?', '').replace('/', ' ').split() for s in BRACKETS.findall(joined)]


def mechanical():
    key = table()
    for i, run in enumerate(runs(), 1):
        yield f'R{i}', [[(s, key.get(s)) for s in run]]


def passages():
    return {f'R{i}': re.sub(r'\[\.\.\. (\d+)\]', lambda m: ' '.join(['[…]']*int(m[1])), s)
            for i, s in enumerate(BRACKETS.findall(text('reading.md')), 1)}


# The unread eight-group stretch on sheet 2 is in R10 (third run of sheet 2): one # per
# group keeps the aligner from dropping the word that follows it.
def reading():
    out = passages()
    assert out['R10'].split() == ['[…]', 'para']
    out['R10'] = '#' * 8 + ' para'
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
    all_r = runs()
    s1_r, s2_r = runs(1), runs(2)
    assert all_r == s1_r + s2_r
    assert [len(r) for r in s1_r] == [38, 18, 43, 32, 13, 16, 25]
    assert [len(r) for r in s2_r] == [16, 7, 12, 39, 7, 34]
    assert s2_r[4] == ['44', '55', '25', '11', '15', '77', '69']
    for name in ('conjectures.tsv', 'runs.tsv', 'runs_rechecked.tsv'):
        data = [s.split('\t') for s in text(name).splitlines() if not s.startswith('#')]
        assert all(key.get(c, '?') == value for c, value in data)
        assert len([c for c, _ in data if c != 'CLEAR']) == 115
    pairs = [s.split('\t') for s in text('validation.tsv').splitlines() if not s.startswith('#')]
    assert [[c, key.get(c, '?')] for run in all_r for c in run] == pairs
    assert len(pairs) == 300
    assert len(reading()) == len(all_r) == 13
    s1_words = s1_holes = s2_words = s2_holes = 0
    for idx, (label, blocks) in enumerate(mechanical(), 1):
        ws = passages()[label].split()
        n = sum(w.startswith('[') for w in ws)
        if idx <= 7:
            s1_words += len(ws); s1_holes += n
        else:
            s2_words += len(ws); s2_holes += n
        print(label, len(blocks[0]), 'groups,', len(ws), 'words,', n, 'holes')
        if label in ('R12', 'R13'):
            folded = ''.join(ch for ch in unicodedata.normalize('NFD', ''.join(ws).upper()) if 'A' <= ch <= 'Z')
            assert folded == ''.join(v for _, v in blocks[0])
    assert (s1_words, s1_holes) == (39, 14)
    assert (s2_words, s2_holes) == (25, 4)
    words, holes = s1_words + s2_words, s1_holes + s2_holes
    assert (words, holes) == (64, 18)
    share = round(1 - holes / words, 4)
    print(f'sheet 1: {s1_words - s1_holes}/{s1_words}, sheet 2: {s2_words - s2_holes}/{s2_words}, total: {words - holes}/{words} ({share})')
    gaps = list(csv.DictReader(text('gaps.tsv').splitlines(), delimiter='\t'))
    assert len(gaps) == holes == 18
    profile = json.loads(text('profile.json'))['outcome']
    entry = profile['texts'][0]
    assert (entry['cipher_words'], entry['holes']) == (words, holes)
    assert entry['read_share'] == profile['fraction_read'] == share
    for line in text('SHA256SUMS.txt').splitlines():
        digest, name = line.split('  ')
        assert sha256((ROOT / name).read_bytes().replace(b'\r', b'')).hexdigest() == digest, name


if __name__ == '__main__':
    check()
