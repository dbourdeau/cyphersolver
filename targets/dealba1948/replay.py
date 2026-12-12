"""Offline replay of telegram 126. A plus keeps an undivided pair under one gloss."""
from bisect import bisect_left
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

from santiago import collate

HERE = Path(__file__).resolve().parent
SOURCES = dict(key='key.tsv', transcription='transcription.txt', reading='reading_es.md',
               folios='santiago.txt')
DIVIDED = False  # group divisions need not coincide with Spanish word divisions
POLYPHONY = {}


def text(name):
    return (HERE / name).read_text(encoding='utf-8')


def table(name):
    return csv.DictReader(text(name).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE)


def decipher():
    key = {r['group']: r for r in table(SOURCES['key'])}
    gs = []
    for line in text(SOURCES['transcription']).splitlines():
        if not line or line.startswith('#'):
            continue
        for g in line.split():
            assert re.fullmatch(r'[A-Z]{5}\??', g), g
            gs.append(g.rstrip('?'))
    assert len(gs) == 119 and gs[103] == 'BESEX'
    rows = []
    i = 0
    while i < len(gs):
        pair = '+'.join(gs[i:i+2])
        k = pair if pair in key else gs[i]
        end = i + 1 + k.count('+')
        rec = key[k]
        rows.append((i + 1, end, k, rec['value'], rec['grade']))
        i = end
    assert set(key) == {row[2] for row in rows}
    return gs, rows


def mechanical():
    _, rows = decipher()
    assert collate(text(SOURCES['folios']), rows) == text('folio_check.tsv')
    return [('126', [[(k, None if v == '?' else v)] for _, _, k, v, _ in rows])]


def reading():
    body = ' '.join(line[1:].strip() for line in text(SOURCES['reading']).splitlines()
                    if line.startswith('>'))
    return {'126': body}


def order_check():
    """Descriptive check on worksheet types only. No readings of the gaps enter."""
    lex = {r['group']: r['gloss'].replace('_', '') for r in table('worksheets.tsv')
           if r['status'] == 'lexical'}
    def selected(k):
        return int(sha256(('5019-order-v1/' + k).encode('ascii')).hexdigest(), 16) % 5 == 0
    bounds = sorted(k for k in lex if not selected(k))
    scores = Counter()
    for k in sorted(set(lex) - set(bounds)):
        i = bisect_left(bounds, k)
        if i in (0, len(bounds)):
            scores['missing'] += 1
            continue
        lo, hi = lex[bounds[i-1]], lex[bounds[i]]
        if lo > hi:
            scores['reversed'] += 1
        elif lo <= lex[k] <= hi:
            scores['inside'] += 1
        else:
            scores['outside'] += 1
            if lex[k] in {'CREA', 'HACERSE', 'RESUMIENDO', 'DECIDA'}:
                print(k, lex[k], 'outside', lo, hi)
    print('Worksheet order', len(lex), 'types,', sum(scores.values()), 'tested', dict(scores))


def verify(write=False):
    gs, rows = decipher()
    check = collate(text(SOURCES['folios']), rows)
    if write:
        (HERE / 'folio_check.tsv').write_text(check, encoding='utf-8')
    assert check == text('folio_check.tsv')
    grades = []
    alignment = ['first\tlast\tgroup\toutput\tgrade']
    pairs = ['# model: es-modern', '# source: transcription.txt and key.tsv',
             '# note: PEDUS+TAFUR stays together. PAHUY has no literal key value. Punctuation carries no letters.']
    for a, b, k, v, grade in rows:
        grades.extend([grade] * (b - a + 1))
        alignment.append(f'{a}\t{b}\t{k}\t{v}\t{grade}')
        pairs.append(k + '\t' + (v if v == '?' or any(c.isalpha() for c in v) else '-'))
    for name, data in [('decryption.tsv', alignment), ('validation.tsv', pairs)]:
        expected = '\n'.join(data) + '\n'
        if write:
            (HERE / name).write_text(expected, encoding='utf-8')
        assert text(name) == expected, name
    for a, b in [(4, 104), (15, 76), (1, 119)]:
        c = Counter(grades[a-1:b])
        print(a, b, {g: c[g] for g in ('read', 'restored', 'conjectural', 'unread')})
    # A supplied part or an attached pronoun belongs to the same word.
    words = reading()['126'].split()
    holes = sum('[' in w or ']' in w for w in words)
    print(len(set(gs)), 'distinct groups,', len(words)-holes, 'sure words of', len(words), 'holes', holes)
    if not write:
        p = json.loads(text('profile.json'))
        t = p['outcome']['texts'][0]
        size = p['documents'][0]['length']
        assert (len(gs), len(set(gs))) == (size['tokens'], size['distinct'])
        assert (len(words), holes) == (t['cipher_words'], t['holes'])
        assert t['read_share'] == p['outcome']['fraction_read'] == round(1-holes/len(words), 6)
        for line in text('SHA256SUMS.txt').splitlines():
            digest, name = line.split('  ', 1)
            assert sha256(text(name).encode('utf-8')).hexdigest() == digest, name
    order_check()


if __name__ == '__main__':
    verify('--write' in sys.argv)
