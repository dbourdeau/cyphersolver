"""Replay the PEREKOP telegram: Joffe (Soviet peace delegation, Riga) to Chicherin, 4 February 1921, no. 761
(Polish intercept, CAW-WBH I.301.8.663/1, PDF p. 21; catalogue 6784).

Run from the repository root:   python3 targets/perekop1921/replay.py
It is also the adapter for       python3 docs/_replay.py perekop1921 --check

The cipher is a single incomplete columnar transposition of Russian in Cyrillic letters: 558 letters written in rows of
26, read off down the columns in the order of frozen/key.json (zero-based plaintext column read at each successive
position of the wire). The first 12 columns have 22 letters and the other 14 have 21. The script
  1. checks the frozen files against frozen/SHA256SUMS (carriage returns removed before hashing);
  2. checks the transcription: 111 groups of five and a final group of three, 558 letters, the length the clear
     "50558" before the signature gives; frozen/ciphertext_6784.txt is the working copy (first/working_copy.txt) with
     the initial six cells of telegrams/6784/corrections.tsv changed, telegrams/6784/transcription.txt adds three more
     scan-verified cells from corrections.tsv (9 total), and collation.tsv lists every cell where the three copies
     differ;
  3. applies the key, compares telegrams/6784/decryption.txt and re-enciphers the decryption back to the wire;
  4. checks the reading cell by cell (words.tsv, reading_ru.md): every letter outside [ ] is the key output, every
     letter inside [ ] differs from it (the doubtful [?а] excepted), and the words cover the 558 cells exactly once;
     then counts cipher words and holes by the bracket rule (a word with any bracketed letter is a hole; the
     transmitted signs х, тчк and зпт are not counted) and compares them with profile.json;
  5. scores the decryption with a Russian letter-trigram model built from the Russian Wikipedia corpus of
     targets/stomoniakov1921 and compares the frozen order with 2,000 random orders of the same width and with the
     frozen order applied to 200 shuffles of the wire's letters.
For docs/_replay.py the Cyrillic letters are written one-to-one in ASCII (LATIN below: a prefix-free code with no
j, v or y, which that script folds), because its comparison keeps ASCII letters only.
"""
import csv
import gzip
import hashlib
import json
import math
import random
import re
import sys
from pathlib import Path

TARGET = Path(__file__).resolve().parent
FROZEN = TARGET / 'frozen'
DOC = TARGET / 'telegrams' / '6784'
CORPUS = TARGET.parent / 'stomoniakov1921' / 'ru_wiki_corpus.txt.gz'
ALPHABET = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
MARKERS = ('х', 'тчк', 'зпт')

DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'frozen/key.json', 'transcription': 'telegrams/6784/transcription.txt',
           'reading': 'telegrams/6784/reading_ru.md'}
LATIN = dict(zip(ALPHABET, ['a', 'b', 'w', 'g', 'd', 'e', 'qa', 'z', 'i', 'qi', 'k', 'l', 'm', 'n', 'o', 'p', 'r', 's',
                            't', 'u', 'f', 'h', 'c', 'qc', 'qs', 'qt', 'qb', 'qe', 'qr', 'qd', 'qu', 'qk']))
LATIN['ё'] = 'e'


def read(path):
    return Path(path).read_text(encoding='utf-8')


def groups(path):
    return [g for line in read(path).splitlines() if line.strip() and not line.startswith('#') for g in line.split()]


def key():
    return json.loads(read(FROZEN / 'key.json'))


def decrypt(wire, order):
    out, x = [''] * len(wire), 0
    for col in order:
        n = len(range(col, len(wire), len(order)))
        out[col::len(order)] = wire[x:x + n]
        x += n
    return ''.join(out)


def encrypt(plain, order):
    return ''.join(plain[col::len(order)] for col in order)


def wire_index(n, order):
    """wire position (0-based) of each plaintext position."""
    pos = [i for col in order for i in range(col, n, len(order))]
    ix = [0] * n
    for j, i in enumerate(pos):
        ix[i] = j
    return ix


def body_words():
    return [w for line in read(DOC / 'reading_ru.md').splitlines() if line.startswith('> ') for w in line[2:].split()]


def lat(text):
    return ''.join(LATIN.get(c, c) for c in text.lower())


def edition_groups():
    page = read(DOC / 'transcription.txt')
    lines = [l.split() for l in page.splitlines() if l.strip() and not l.startswith('#')]
    return [x for l in lines if all(re.fullmatch(r'[а-я]{3,5}', x) for x in l) for x in l]


# ---- adapter for docs/_replay.py ----
def mechanical():
    k = key()
    wire = ''.join(edition_groups())
    plain = decrypt(wire, k['order'])
    ix = wire_index(len(plain), k['order'])
    return [('6784', [[(f'{ix[i] // 5 + 1}.{ix[i] % 5 + 1}', lat(c)) for i, c in enumerate(plain)]])]


def reading():
    return {'6784': lat(' '.join(body_words()))}


# ---- standalone checks ----
def check_hashes():
    n = 0
    for line in read(FROZEN / 'SHA256SUMS').splitlines():
        digest, name = line.split(None, 1)
        data = (FROZEN / name.strip()).read_bytes().replace(b'\r', b'')
        assert hashlib.sha256(data).hexdigest() == digest, name
        n += 1
    return n


def check_transcription(k):
    fg = groups(FROZEN / 'ciphertext_6784.txt')
    assert len(fg) == 112 and all(len(x) == 5 for x in fg[:-1]) and len(fg[-1]) == 3, 'frozen group shape'
    frozen_wire = ''.join(fg)
    assert len(frozen_wire) == k['length'] == 558 and set(frozen_wire) <= set(ALPHABET)
    page = read(DOC / 'transcription.txt')
    assert '50558' in page and 'Перекопъ одинъ ноль пять восемь' in page
    g = edition_groups()
    assert len(g) == 112 and all(len(x) == 5 for x in g[:-1]) and len(g[-1]) == 3, 'edition group shape'
    wire = ''.join(g)
    assert len(wire) == k['length'] == 558 and set(wire) <= set(ALPHABET)
    working = ''.join(groups(DOC / 'first' / 'working_copy.txt'))
    fixed = list(working)
    rows = list(csv.DictReader(open(DOC / 'corrections.tsv', encoding='utf-8'), delimiter='\t'))
    for i, r in enumerate(rows):
        j = (int(r['group']) - 1) * 5 + int(r['cell']) - 1
        assert fixed[j] == r['working_copy'], r
        fixed[j] = r['edition']
        if i == 5:
            assert ''.join(fixed) == frozen_wire, 'frozen = working copy + first 6 corrections'
    assert ''.join(fixed) == wire, 'edition = working copy + corrections'
    first = ''.join(groups(DOC / 'first' / 'catalogue_copy.txt'))
    assert len(first) == 558
    col = list(csv.DictReader(open(DOC / 'collation.tsv', encoding='utf-8'), delimiter='\t'))
    diff = {(int(r['group']), int(r['cell'])) for r in col}
    want = {(j // 5 + 1, j % 5 + 1) for j in range(558) if len({first[j], working[j], wire[j]}) > 1}
    assert diff == want, 'collation.tsv'
    for r in col:
        j = (int(r['group']) - 1) * 5 + int(r['cell']) - 1
        assert (r['catalogue_copy'], r['working_copy'], r['edition']) == (first[j], working[j], wire[j])
    return wire, len(rows), sum(a != b for a, b in zip(first, wire)), sum(a != b for a, b in zip(working, wire))


def check_key(k, wire):
    order = k['order']
    assert sorted(order) == list(range(k['width'])) and k['width'] == 26
    assert sum(1 for c in range(26) if len(range(c, 558, 26)) == 22) == k['first_long_columns'] == 12
    plain = decrypt(wire, order)
    assert encrypt(plain, order) == wire
    assert read(DOC / 'decryption.txt').strip() == plain, 'decryption.txt'
    return plain


def check_reading(plain):
    rows = list(csv.DictReader(open(DOC / 'words.tsv', encoding='utf-8'), delimiter='\t'))
    assert [r['reading'] for r in rows] == body_words(), 'reading_ru.md and words.tsv'
    pos, counts = 0, dict(words=0, exact=0, repaired=0, doubtful=0, markers=0, letters_changed=0)
    for r in rows:
        a, b = int(r['start1']) - 1, int(r['end1'])
        assert a == pos and plain[a:b] == r['decryption'], r
        z = r['reading']
        letters = [(c, inside) for block, c0 in re.findall(r'\[(\??[^\]]+)\]|([^\[\]])', z)
                   for c, inside in ([(x, True) for x in block if x != '?'] if block else [(c0, False)])]
        assert len(letters) == b - a, z
        for (c, inside), d in zip(letters, plain[a:b]):
            same = c.lower().replace('ё', 'е') == d
            if inside and r['class'] != 'doubtful':
                assert not same, z
                counts['letters_changed'] += 1
            elif not inside:
                assert same, z
        kind = r['class']
        expect = 'marker' if z in MARKERS else 'doubtful' if z.startswith('[?') else 'repaired' if '[' in z else 'exact'
        assert kind == expect, (z, kind)
        if kind == 'marker':
            counts['markers'] += 1
        else:
            counts['words'] += 1
            counts[kind] += 1
        pos = b
    assert pos == len(plain) == 558
    return counts


def check_profile(counts):
    prof = json.loads(read(TARGET / 'profile.json'))
    out = prof['outcome']
    t = out['texts'][0]
    holes = counts['repaired'] + counts['doubtful']
    assert (t['cipher_words'], t['holes']) == (counts['words'], holes), (t['cipher_words'], t['holes'], counts)
    assert abs(t['read_share'] - counts['exact'] / counts['words']) < 0.001
    assert abs(out['fraction_read'] - counts['exact'] / counts['words']) < 0.00001
    assert prof['documents'][0]['length']['tokens'] == 558
    return holes


def trigram_model():
    text = gzip.open(CORPUS, 'rt', encoding='utf-8').read().lower().replace('ё', 'е')
    s = ''.join(c for c in text if c in ALPHABET)
    idx = {c: i for i, c in enumerate(ALPHABET)}
    n = len(ALPHABET)
    tri, bi = [0] * n ** 3, [0] * n ** 2
    for x, y, z in zip(s, s[1:], s[2:]):
        tri[(idx[x] * n + idx[y]) * n + idx[z]] += 1
        bi[idx[x] * n + idx[y]] += 1
    logp = [math.log10((tri[i] + 0.5) / (bi[i // n] + 0.5 * n)) for i in range(n ** 3)]

    def score(p):
        v = [idx[c] for c in p]
        return sum(logp[(a * n + b) * n + c] for a, b, c in zip(v, v[1:], v[2:])) / (len(v) - 2)
    return score, len(s)


def control(wire, order):
    score, size = trigram_model()
    rng = random.Random(6784)
    real = score(decrypt(wire, order))
    rand = [score(decrypt(wire, rng.sample(range(26), 26))) for _ in range(2000)]
    letters = list(wire)
    shuf = []
    for _ in range(200):
        rng.shuffle(letters)
        shuf.append(score(decrypt(''.join(letters), order)))
    mean = sum(rand) / len(rand)
    sd = (sum((x - mean) ** 2 for x in rand) / (len(rand) - 1)) ** 0.5
    return real, max(rand), (real - mean) / sd, max(shuf), size


def main():
    k = key()
    n = check_hashes()
    print(f'frozen files: {n} match SHA256SUMS')
    wire, ncorr, dfirst, dwork = check_transcription(k)
    print(f'transcription: 112 groups, 558 letters (clear 50558); edition = working copy + {ncorr} corrected cells; '
          f'differs from the working copy at {dwork} and from the catalogue copy at {dfirst} cells')
    plain = check_key(k, wire)
    print('key: 26 columns (12 of 22 letters, 14 of 21); decryption.txt is the key output; re-encipherment returns the wire')
    c = check_reading(plain)
    holes = check_profile(c)
    print(f"reading: {c['words']} cipher words ({c['markers']} transmitted signs х/тчк/зпт not counted): "
          f"{c['exact']} exact, {c['repaired']} with a bracketed letter, {c['doubtful']} doubtful; {holes} holes; "
          f"read share {c['exact'] / c['words']:.4f}; {c['letters_changed']} of 558 letters bracketed; matches profile.json")
    real, rmax, z, smax, size = control(wire, k['order'])
    print(f'control (letter trigrams, {size:,} letters of Russian Wikipedia, mean log10 per letter): frozen order {real:.3f}; '
          f'best of 2,000 random orders {rmax:.3f} (z = {z:.1f}); best of 200 letter shuffles under the frozen order {smax:.3f}')
    assert real > rmax and real > smax
    print('result: ok')


if __name__ == '__main__':
    main()
