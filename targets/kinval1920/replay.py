"""Reproduce catalogue 9539 from three receptions and the Bureau's Kinval I glosses."""
import csv
import hashlib
import json
import math
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': ['A.txt', 'W2.txt', 'W3.txt'],
           'reading': ['reading.md', 'alignment.tsv']}


def read(name):
    return (HERE / name).read_text(encoding='utf-8')


def rows(name):
    return list(csv.DictReader(read(name).splitlines(), delimiter='\t'))


key = json.loads(read('key.json'))
table = {int(k): v for k, v in key['alphabet'].items()}
inverse = {v: k for k, v in table.items()}
gamma = key['gamma']


def pairs(group):
    assert re.fullmatch('[0-9]{6}', group)
    return [int(group[i:i+2]) for i in (0, 2, 4)]


def alphabet():
    evidence = {}
    for r in rows('glosses.tsv'):
        assert r['additive'] in ('164320', '023461')
        for c, g, p, ch in zip(pairs(r['cipher']), pairs(r['additive']),
                               pairs(r['codes']), r['letters'], strict=True):
            assert c - g == p and evidence.setdefault(p, ch) == ch, r
    # 26 values from the worked sheets of Kinval I; the other three from the bureau's own table (631/1 p. 39).
    assert len(evidence) == 26 and {n: ch for n, ch in table.items() if n not in evidence} == {5: 'щ', 13: 'ф', 26: 'ц'}
    assert all(table[n] == ch for n, ch in evidence.items()) and len(inverse) == len(table) == 29
    assert keyword_table(key['keyword']) == table
    return evidence


def keyword_table(word):
    """The bureau's rule (631/1 p. 80): keyword, then the other letters, in rows as wide as the keyword; columns numbered
    in turn from the left downwards and from the right upwards."""
    letters = list(word) + [ch for ch in 'абвгдежзиклмнопрстуфхцчшщьыюя' if ch not in word]
    width = len(word)
    left, right, order = 0, width - 1, []
    while left <= right:
        order += letters[left::width]
        if left < right:
            order += letters[right::width][::-1]
        left, right = left + 1, right - 1
    return dict(enumerate(order, 1))


def groups(name):
    return [g for line in read(name).splitlines() if not line.startswith('#') for g in line.split()]


def recover(training):
    # Relative Russian letter frequencies per 10,000. Equal penalty for all unknown codes.
    freq = dict(zip('оеаинтсрвлкмдпуягызбчьхжшю',
                    [1097,845,801,735,670,626,547,473,454,440,349,321,298,
                     281,262,201,170,190,165,159,144,174,97,94,73,64], strict=True))
    weights = {n: math.log(freq[ch]/10000) for n, ch in alphabet().items()}
    stream = [c for group in training for c in pairs(group)]
    def fit(period):
        return [max((sum(weights.get(c-g, -9) for c in stream[j::period]), g)
                    for g in range(80)) for j in range(period)]
    fits = {p: fit(p) for p in (1, 2, 3, 4, 5, 6, 9, 12)}
    scores = {p: sum(v for v, _ in fit) for p, fit in fits.items()}
    assert max(scores[p] for p in scores if p not in (6, 12)) < scores[6]
    assert [g for _, g in fits[12]] == [24, 51, 13, 31, 5, 42] + gamma
    assert 0 < scores[12] - scores[6] < 0.23
    return [g for _, g in fits[6]]


def decode(i, group):
    if not group:
        return [], '-'
    stripped = [c - gamma[(3*i+j) % 6] for j, c in enumerate(pairs(group))]
    return stripped, ''.join(table.get(n, '?') for n in stripped)


def products():
    alphabet()
    a, b, c = (groups(f) for f in SOURCES['transcription'])
    assert (len(a), len(b), len(c)) == (179, 170, 37)
    assert recover(a[:125]) == gamma
    b[66:66] = [''] * 9
    c = [''] * 142 + c
    ledger = ['g\tA\tA_codes\tA_text\tW2\tW2_text\tW3\tW3_text']
    validation = ['# model: ru-kinval', '# source: A.txt, all 537 pairs after subtraction. Unknowns are gaps.']
    for i, (x, y, z) in enumerate(zip(a, b, c, strict=True)):
        codes, plain = decode(i, x)
        fields = [str(i), x, ' '.join(f'{n:02}' for n in codes), plain, y or '-',
                  decode(i, y)[1], z or '-', decode(i, z)[1]]
        ledger.append('\t'.join(fields))
        validation.extend(f'{n:02}\t{ch}' for n, ch in zip(codes, plain, strict=True))
    return {'decryption.tsv': '\n'.join(ledger)+'\n', 'validation.tsv': '\n'.join(validation)+'\n'}


def collate():
    for name, text in products().items():
        assert read(name) == text, name
    return rows('decryption.tsv')


def clean(word):
    return re.sub('[^а-я]', '', word.lower().replace('й', 'и'))


def words():
    ledger = collate()
    primary = ''.join(r['A_text'] for r in ledger)
    relay = ''.join(r['W3_text'] for r in ledger[142:])
    codes = [int(c) for r in ledger for c in r['A_codes'].split()]
    alternative = ''.join(table.get(n - (j % 12 == 1), '?') for j, n in enumerate(codes))
    assert (primary[375:].count('?'), alternative[375:].count('?')) == (1, 1)
    body = read('reading.md').split('## Cipher body')[1].split('## Service')[0]
    alignment = rows('alignment.tsv')
    cursor = 0
    for r, token in zip(alignment, body.replace(' … ', ' ').split(), strict=True):
        i, j = int(r['start']), int(r['end'])
        assert i == cursor < j and token == r['edition'] and primary[i:j] == r['A']
        assert r['W3'] == (relay[i-426:j-426] if i >= 426 else '-')
        assert r['status'] == ('gap' if token == '[…]' else 'supplied' if token.startswith('[') else 'exact')
        if r['status'] == 'exact':
            assert clean(token) == r['A']
        if 26 in codes[i:j]:
            assert 'ц' in clean(token)
        cursor = j
    assert cursor == len(primary) == 537
    return alignment, codes


# The shared replay accepts ASCII. Keep the Cyrillic comparison above as the strict test.
roman = dict(zip('абвгдежзиклмнопрстуфхцчшщыьюя',
                 'a b v g d e zh z i k l m n o p r s t u f kh ts ch sh w y q yu ya'.split(), strict=True))


def mechanical():
    alignment, codes = words()
    yield '9539', [[(str(n), roman.get(table.get(n))) for n in codes[int(r['start']):int(r['end'])]]
                   for r in alignment]


def reading():
    result = []
    for r in words()[0]:
        text = ''.join(roman[c] for c in clean(r['edition']))
        if r['status'] == 'gap':
            text = '#' * len(r['A'])
        elif r['status'] != 'exact':
            text = '[' + text + ']'
        result.append(text)
    return {'9539': ' '.join(result)}


if __name__ == '__main__':
    for line in read('SHA256SUMS.txt').splitlines():
        digest, name = line.split('  ', 1)
        if name in ('NOTES.md', 'profile.json'):
            continue  # records edited at write-up; their figures are checked below
        assert hashlib.sha256((HERE/name).read_bytes().replace(b'\r', b'')).hexdigest() == digest, name
    alignment, codes = words()
    exact = [r for r in alignment if r['status'] == 'exact']
    extra = [r for r in alignment if r['status'] == 'supplied' and r['W3'] == clean(r['edition']) != r['A']]
    assert [r['W3'] for r in extra] == ['триста']
    assert (codes[:375].count(26), codes[375:].count(26)) == (10, 3)
    out = json.loads(read('profile.json'))['outcome']
    doc = out['texts'][0]  # 9539; no. 37 has its own replay in no37_1920-11-30
    assert (doc['cipher_words'], doc['holes']) == (len(alignment), len(alignment)-len(exact))
    assert doc['read_share'] == round(len(exact)/len(alignment), 6)
    print(f"A {len(exact)}/{len(alignment)}, with W3 {len(exact)+len(extra)}/{len(alignment)}")
    print('Exact beyond pair 374:', ' '.join(r['A'] for r in exact if int(r['start']) >= 375))
    print('W3 agrees throughout:', ' '.join(r['A'] for r in exact if r['W3'] == r['A']))
    print('Code 26, zero-based positions:', [i for i, v in enumerate(codes) if v == 26])
