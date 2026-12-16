"""Reconstruct both tape streams, every raw letter, the selected words and both denominators."""
import csv
import hashlib
import json
from pathlib import Path
import re

D = Path(__file__).resolve().parent
SOURCES = dict(key='kiwer_sealed_key.json', transcription='tape.txt', reading='words.tsv')
DIVIDED, POLYPHONY = False, {}
PAGES = range(54, 59)
# Inferred alignment breaks after (strip, field). Only 56.5.8 is followed by
# printed interference. Count short fields too, but skip the repeated tail.
CUTS = {55: {(9, 7)}, 56: {(1, 7), (5, 8), (6, 7), (7, 3), (7, 10), (8, 8), (9, 5)},
        57: {(10, 11)}, 58: {(3, 12)}}


def read(name):
    return (D / name).read_text(encoding='utf-8')


def rows(name):
    return list(csv.DictReader(read(name).splitlines(), delimiter='\t'))


def digest(name):
    return hashlib.sha256((D / name).read_bytes().replace(b'\r', b'')).hexdigest()


assert digest(SOURCES['key']) == '3f1b6f0e257ebee985d7579470f595758e442964481bd693f1959973612ed39f'
SEAL = json.loads(read(SOURCES['key']))
KEY = SEAL['key']


def tapes(locked=False, simple=False):
    pages, counts, dup = {}, [], []
    for line in read('locked_tapes.txt' if locked else 'tape.txt').splitlines():
        if not line or line.startswith('#'):
            continue
        if line.startswith('>'):
            page = int(re.search(r'p(\d+)', line)[1])
            pages[page] = [[]]
            strip = 0
            counts.append(0)
            continue
        strip += 1
        main, sep, tail = line.partition('|dup:')
        if sep:
            dup.append((page, strip, tail.split()))
        field = 0
        for token in main.split():
            if token in ('[splice]', '|'):
                continue
            runs = pages[page]
            if token in ('/', '(przeszkoda)'):
                if runs[-1]:
                    runs.append([])
                continue
            assert re.fullmatch('[0-9?]{1,5}', token)
            field += 1
            counts[-1] += 1
            runs[-1].append((f'{strip}.{field}', token))
            if not locked and not simple and (strip, field) in CUTS.get(page, ()):
                runs.append([])
    assert counts == ([7, 113, 113, 130, 66] if locked else [7, 115, 114, 130, 66])
    assert dup == ([] if locked else [(56, 7, '3990 45046 1340 340'.split())])
    return pages


def decode(fields):
    digits = ''.join(t for _, t in fields)
    trials = [[digits[i:i+3] for i in range(p, len(digits)-2, 3)] for p in range(3)]
    hits = [sum(t[:2] in KEY for t in trial) for trial in trials]
    p = hits.index(max(hits))
    triples = trials[p]
    values = [(t[:2], KEY.get(t[:2])) for t in triples]
    return p, hits, triples, values, ''.join(v or '?' for _, v in values)


def products():
    lines = ['page\trun\tstrip.field_from\tthrough\tfields\thits_0_1_2\tphase\tleft\ttriplets\tright\tliteral']
    val = ['# model: ru-caw', '# source: tape.txt and kiwer_sealed_key.json',
           '# note: ? is unmapped. BREAK isolates runs. The third digit is a null.']
    for page, runs in tapes().items():
        for i, fields in enumerate(runs):
            p, hits, triples, values, literal = decode(fields)
            digits = ''.join(t for _, t in fields)
            lines.append('\t'.join([str(page), str(i), fields[0][0], fields[-1][0],
                                    ' '.join(t for _, t in fields), ' '.join(map(str, hits)), str(p),
                                    digits[:p] or '-', ' '.join(triples), digits[p+3*len(triples):] or '-', literal]))
            if (page, i) != (54, 0):
                val.append('BREAK\t?')
            val.extend(k + '\t' + (v or '?') for k, v in values)
    return {'decryption.tsv': '\n'.join(lines) + '\n', 'validation.tsv': '\n'.join(val) + '\n'}


def division(locked=False):
    if locked:
        return {p: s.split() for p, s in zip(PAGES, read('locked_division.txt').splitlines()[1:], strict=True)}
    out = {p: [] for p in PAGES}
    for r in rows('words.tsv'):
        mark = {'sure': '', 'hole': '!', 'punct_excl': '/', 'fragment_excl': '~'}[r['status']]
        out[int(r['page'])].append(mark + r['token'])
    return out


def check():
    for line in read('SHA256SUMS.txt').splitlines():
        sha, name = line.split('  ')
        assert digest(name) == sha, name
    for name, data in products().items():
        assert data == read(name), name
    assert len(rows('disagreements.tsv')) == 101
    for locked in (True, False):
        runs = {p: [decode(f)[-1] for f in fs] for p, fs in tapes(locked).items()}
        if locked:
            original = runs
            assert original[55] == [SEAL['train_decode']]
        sure = {}
        counts = []
        for p, words in division(locked).items():
            assert ''.join(w.lstrip('!/~') for w in words) == ''.join(runs[p]), p
            sure[p] = [w for w in words if w[0] not in '!/~']
            assert all('?' not in w for w in sure[p])
            n = len(sure[p])
            counts.append((n, n + sum(w.startswith('!') for w in words)))
        assert counts == [(0, 1), (12, 27), (6, 23 if locked else 24), (11, 31), (8, 16)]
        # A selected substring counts only as a whole, accepted word at that location.
        accepted, tested = [], []
        for r in rows('ledger.tsv'):
            page = int(r['zone'][1:3])
            i = int(r['run'].split('_r')[-1])
            start, end = int(r['first'])-1, int(r['last'])
            word = r['literal']
            assert original[page][i][start:end] == word
            if r['kind'] == 'punct':
                continue
            tested.append(page)
            offset = sum(map(len, original[page][:i])) + start
            for w in division(True)[page]:
                if offset == 0 and w == word:
                    assert word in sure[page]
                    accepted.append((page, word))
                offset -= len(w.lstrip('!/~'))
        assert accepted == [(int(r['page']), r['token']) for r in rows('words.tsv') if r['in_orig_ledger'] == 'yes']
        assert [len(accepted), len(tested), tested.count(55), sum(p == 55 for p, w in accepted)] == [24, 31, 11, 7]
        total = sum(n for _, n in counts)
        n = sum(a for a, _ in counts)
        if __name__ == '__main__':
            print('Locked' if locked else 'Reconciled', counts, f'{n}/{total} ({n/total:.1%}), {total-n} holes')
            print('Selected words, p. 55: 7/11, pp. 56–58: 17/20', ' '.join(w for p, w in accepted if p >= 56))
    outcome = json.loads(read('profile.json'))['outcome']
    text, = outcome['texts']
    assert (text['cipher_words'], text['holes'], text['state']) == (total, total-n, 'decoded, not read')
    assert outcome['fraction_read'] == text['read_share'] == round(n / total, 6)


# The shared comparator folds Latin letters only. Use an injective, fold-safe
# encoding for it. The assertions above compare the original Cyrillic directly.
ABC = 'абвгдежзиклмнопрстуфхцчшщьыэюя'


def latin(c):
    i = ABC.index(c)
    return 'ab'[i // 15] + 'abcdefghklmnopq'[i % 15]


def mechanical():
    check()
    return [(str(p), [[(unit, latin(v) if v else None) for f in fields for unit, v in decode(f)[3]]])
            for p, fields in tapes().items()]


def reading():
    return {str(p): ' '.join(''.join(latin(c) if c != '?' else '#' for c in w.lstrip('!/~'))
                              for w in words) for p, words in division().items()}


if __name__ == '__main__':
    check()
