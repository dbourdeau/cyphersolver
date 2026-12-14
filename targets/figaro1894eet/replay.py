"""Replay the unpadded M.L. transposition, including the numeral and the apparent initials."""
import csv
import itertools
from pathlib import Path
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'notices/7219/transcription.txt',
           'reading': 'notices/7219/reading.txt'}


def text(name):
    return (ROOT / SOURCES[name]).read_text(encoding='utf-8').strip()


def reading():
    return {'7219': text('reading')}


def decode(cipher, order):
    """Each column receives as many signs as there are cells in that column."""
    width = len(order)
    positions = [i for c in order for i in range(c, len(cipher), width)]
    locations = sorted(range(len(cipher)), key=positions.__getitem__)
    return [(i + 1, cipher[i]) for i in locations]


def source():
    rule, = csv.DictReader(text('key').splitlines(), delimiter='\t')
    assert rule['fill'] == 'rows left to right' and rule['padding'] == 'none'
    assert rule['take'] == 'columns top to bottom from left to right'
    raw = re.fullmatch(r'⟦([A-Za-z0-9.]+)⟧\.', text('transcription'))[1]
    return raw.lower().replace('.', ''), int(rule['width'])


def mechanical():
    cipher, width = source()
    pairs = decode(cipher, range(width))
    return [('7219', [[(f'{i}/{letter}', letter) for i, letter in pairs]])]


def check(write=False):
    cipher, width = source()
    pairs = decode(cipher, range(width))
    plain = ''.join(c for i, c in pairs)
    assert ''.join(plain[j::width] for j in range(width)) == cipher
    # Preserve all 32 signs even though the shared replay compares letters only.
    label = 'plain_position\tprint_position\tprinted_sign'
    rows = [f'{p}\t{i}\t{c}' for p, (i, c) in enumerate(pairs, 1)]
    table = '\n'.join([label, *rows, 'literal\t\t' + plain]) + '\n'
    path = ROOT / 'notices/7219/decryption.tsv'
    if write:
        path.write_text(table, encoding='utf-8')
    assert path.read_text(encoding='utf-8') == table
    norm = unicodedata.normalize('NFD', text('reading').lower())
    restored = re.sub('[^a-z0-9]', '', norm)
    changes = [(i, a, b) for (i, a), b in zip(pairs, restored, strict=True) if a != b]
    assert changes == [(4, 'u', 'n'), (19, 'u', 'n'), (25, 'e', 'c')]
    words = [w for w in text('reading').split() if any(c.isalpha() for c in w)]
    holes = sum('[' in w for w in words)
    assert (len(words), holes) == (5, 2)
    # Retrospective comparison. Both phrases are taken from the reading.
    def ends(s):
        return s.startswith('envoie2cents') and s.endswith('ennuyee')
    def read(s, order):
        return ''.join(c for _, c in decode(s, order))
    matches = [order for order in itertools.permutations(range(width)) if ends(read(cipher, order))]
    assert matches == [tuple(range(width))]
    variants = []
    for start, omit in itertools.product(range(4), (True, False)):
        s = cipher[start:]
        if omit:
            s = s.replace('2', '')
        for t in (s, s[::-1]):
            for w in range(2, len(t)):
                variants.extend([read(t, range(w)), ''.join(t[j::w] for j in range(w))])
    assert [v for v in variants if ends(v)] == [plain]
    print(plain, changes, len(words), 'words,', holes, 'marked,', len(variants), 'route trials')


if __name__ == '__main__':
    check('--write' in sys.argv)
