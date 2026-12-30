"""Apply the kaspij1920 table to both receptions and check every generated file. --write regenerates them.

With --validate (needs numpy), repeat the recorded test on station 14, using the Russian adapter of kaspij1920.
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

D = Path(__file__).resolve().parent
DOCS = ('s14', 's11')
SOURCES = dict(key='key.tsv', transcription='s14.txt, s11.txt', reading='s14-ru.txt, s11-ru.txt')
DIVIDED = False
POLYPHONY = {}
# Pair values of George Lasry (ww1ciphers m/15216) verified on 30 Dec 2026, see lasry_verification.tsv. They fill
# letters only: the pair alignment (unpaired) and the raw files still use key.tsv alone.
LASRY = {'08': 'ч', '48': 'ш', '65': 'ь', '69': 'е'}
# Reversible ASCII for docs/_replay.py, as in targets/kaspij1920.
LATIN = dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюя',
                 'a b w g d e qa z i qi k l m n o p r s t u f h c qc qs qt qb qe qr qd qu qk'.split()))


def read(name):
    return (D / name).read_text(encoding='utf-8')


def table():
    rows = [r.split('\t') for r in read('key.tsv').splitlines()[1:]]
    return {r[0]: r[1] for r in rows if r[1] != '?'}


def fields(doc):
    return [g for l in read(doc + '.txt').splitlines() if not l.startswith('#') for g in l.split()]


def unpaired(digits, known):
    """Copied from targets/kaspij1920/replay.py. Pair membership only, no letters."""
    best, widths = [0.0], [0]
    for end in range(1, len(digits) + 1):
        single = best[-1] - 2.5
        pair = best[-2] + (1.0 if digits[end-2:end] in known else -0.3) if end >= 2 else -float('inf')
        best.append(max(single, pair))
        widths.append(2 if pair >= single else 1)
    end, singles = len(digits), set()
    while end:
        if widths[end] == 1:
            singles.add(end)
        end -= widths[end]
    return singles


def units(doc):
    """(first field, pair or single digit, letter or None)"""
    k, gs = table(), fields(doc)
    digits = ''.join(gs)
    owner = [i for i, g in enumerate(gs, 1) for _ in g]
    alone, i = unpaired(digits, set(k) | {'14'}), 0
    while i < len(digits):
        p = digits[i:i + (1 if i + 1 in alone else 2)]
        yield owner[i], p, k.get(p)
        i += len(p)


def raw(doc):
    gs = fields(doc)
    yield '# Pairs belong to the field where they start. · = no letter in the table, single digit or illegible figure.'
    yield '# field\tgroup\tpairs\toutput'
    us = list(units(doc))
    for i, g in enumerate(gs, 1):
        mine = [(p, v or '·') for f, p, v in us if f == i]
        yield '\t'.join([str(i), g, ' '.join(p for p, _ in mine) or '-', ''.join(v for _, v in mine) or '-'])


def validation(doc):
    yield '# source: s14.txt and key.tsv. Pairs in order.'
    for _, p, v in units(doc):
        yield p + '\t' + (v or '?')


def ledger(doc):
    return [r.split('\t') for r in read(doc + '-words.tsv').splitlines()[1:]]


def segments(doc):
    """Editorial words with their cipher units. The ledger must cover the raw output without a gap."""
    us, pos = [(p, v) for _, p, v in units(doc)], 0
    for rawword, word in ledger(doc):
        span = us[pos:pos + len(rawword)]
        assert rawword == ''.join(v or '·' for _, v in span), (doc, pos, rawword, span)
        if word != '-' and '[' not in word:
            assert word.lower() == ''.join(v or LASRY.get(p, '·') for p, v in span), (doc, word)
        pos += len(rawword)
        yield span, word
    assert pos == len(us), (doc, pos, len(us))


def count(doc):
    words = [w for _, w in segments(doc) if w != '-']
    exact = [w for w in words if '[' not in w]
    return words, exact


def mechanical():
    for doc in DOCS:
        for i, (span, word) in enumerate(segments(doc), 1):
            if word != '-':
                yield f'{doc}.{i}', [[(p, LATIN.get(v or LASRY.get(p))) for p, v in span]]


def reading():
    out = {}
    for doc in DOCS:
        for i, (span, word) in enumerate(segments(doc), 1):
            if word == '[…]':
                out[f'{doc}.{i}'] = '#' * sum(len(LATIN[v]) if v else 1 for _, v in span)
            elif word != '-':
                out[f'{doc}.{i}'] = ''.join(LATIN.get(c, c) for c in word.lower())
    return out


def main(write=False):
    def check(name, lines):
        data = '\n'.join(lines) + '\n'
        if write:
            (D / name).write_text(data, encoding='utf-8')
        assert read(name) == data, name
    original = D.parent / 'kaspij1920' / 'key.tsv'
    if original.exists():
        assert original.read_bytes() == (D / 'key.tsv').read_bytes(), 'table differs from kaspij1920'
    for doc in DOCS:
        check(doc + '-raw.tsv', raw(doc))
        words, exact = count(doc)
        got = re.sub(r'\s+', ' ', re.sub(r'^#.*$', '', read(doc + '-ru.txt'), flags=re.M))
        flat = re.sub(r'[.,:;]', '', got).split()
        assert flat == words, [(a, b) for a, b in zip(flat, words) if a != b][:3]
        print(doc, len(exact), '/', len(words), 'words exact:', *exact)
    check('validation.tsv', validation('s14'))
    if not write:
        texts = {t['doc']: t for t in json.loads(read('profile.json'))['outcome']['texts']}
        for doc in DOCS:
            words, exact = count(doc)
            t = texts[doc]
            assert (t['cipher_words'], t['holes']) == (len(words), len(words) - len(exact))
            assert t['read_share'] == round(len(exact) / len(words), 6) and t['state'] == 'decoded, not read'
        for line in read('SHA256SUMS.txt').splitlines():
            digest, name = line.split()
            assert hashlib.sha256((D / name).read_bytes()).hexdigest() == digest, name
        print('All generated files and hashes agree.')


def validate():
    import gzip
    sys.path[:0] = [str(D.parents[1] / 'docs'), str(D.parent / 'kaspij1920')]
    sys.modules.pop('replay', None)
    import validate_ru as ru
    v = ru.validator
    with gzip.open(D.parent / 'stomoniakov1921/ru_wiki_corpus.txt.gz', 'rt', encoding='utf-8') as f:
        ru.model = v.lm.DenseLM.build(ru.norm(f.read()), v.ORDER, ru.ALPHABET)
    v.Scorer, v.default_model = ru.Russian, lambda language, year: ru.MODEL
    for control in (False, True):
        r = v.validate(D.name, pairs=D / 'validation.tsv', control=control)
        v.show('station 14' + (' control' if control else ''), r)
        assert (r['verdict'] == 'pass') != control


if __name__ == '__main__':
    main('--write' in sys.argv)
    if '--validate' in sys.argv:
        validate()
