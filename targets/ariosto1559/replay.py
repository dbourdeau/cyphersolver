"""Replay both Ariosto 1559 letters against the original frozen files and the revised parallel edition.
Run directly to regenerate the validation pairs and report word counts.
"""
import csv
import hashlib
import json
from pathlib import Path
import re
import unicodedata

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
LEGACY = dict(key='key.tsv', transcription='july_transcription.txt', reading='july_reading.md')
SOURCES = dict(key='review_key.tsv', transcription='review.tsv',
               reading='review_april.md', july='review_july.md')


def lines(name):
    return [s for s in (HERE / name).read_text(encoding='utf-8').splitlines()
            if s and not s.startswith('#')]


def decode(prefix):
    key = {r['token']: r for r in csv.DictReader(lines('key.tsv'), delimiter='\t')}
    expected = dict(s.split('\t') for s in lines(prefix + 'decryption.txt'))
    for row in lines(prefix + 'transcription.txt'):
        label, *signs = row.split()
        text, units = '', []
        for raw in signs:
            sign = raw.rstrip('?')
            if sign.startswith('='):
                text += ' [' + raw[1:] + '] '
                units.append((None, raw[1:]))
                continue
            if sign.startswith('{'):
                text += ' ' + sign + ' '
                units.append((sign, None))
                continue
            if prefix and key[sign]['value_measured'] != key[sign]['value_reading']:
                raise ValueError('Key columns differ on ' + sign)
            value = key.get(sign, {}).get('value_reading')
            if value == '(double)':
                value = units[-1][1]
            elif value == '(null)':
                value = ''
            units.append((sign, value))
            text += '?' if value is None else value
        if ' '.join(text.split()) != expected.pop(label):
            raise ValueError(f'{label}: {text} differs from the decryption')
        yield label, units
    if expected:
        raise ValueError('Extra lines in decryption')


def prior_reading():
    run, = re.findall(r'\*\*(.*?)\*\*', (HERE / LEGACY['reading']).read_text(encoding='utf-8'), re.S)
    return {'1r': run}


def prior_counts():
    april = (HERE / 'reading.md').read_text(encoding='utf-8').split('```')[1]
    words = [(line.split()[0], w) for line in april.splitlines()
             for w in line.split()[1:] if w != '(H)' and not w.endswith('-')]
    codes = sum(s is not None and s.startswith('{') for _, row in decode('') for s, _ in row)
    doubtful = {('39r:05', 'satisfare'), ('39r:08', 'se'), ('39r:14', 'consorte'),
                ('40r:11', "ch'ella"), ('40v:04', 'i'), ('40vB:02', "ch'ella")}
    if not doubtful.issubset(words):
        raise ValueError('Check the April word list')
    sure = sum(not w.endswith(('~', '!')) and '[' not in w and (label, w) not in doubtful
               for label, w in words)
    july = prior_reading()['1r'].split()
    return [(sure, len(words) + codes), (sum('[' not in w for w in july), len(july))]


def verify_files():
    for line in lines('SHA256SUMS.txt'):
        digest, name = line.split('  ', 1)
        data = (HERE / name).read_bytes().replace(b'\r\n', b'\n')
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f'Hash mismatch for {name}')


def revised():
    table = {r['token']: r['value'] for r in csv.DictReader(lines(SOURCES['key']), delimiter='\t')}
    original = {l: [s for s, _ in units if s is not None] for p in ('', 'july_') for l, units in decode(p)}
    result = []
    for row in csv.DictReader(lines(SOURCES['transcription']), delimiter='\t'):
        label = row['line']
        assert original.pop(label) == [s.rstrip('?') for s in row['before'].split()], label
        blocks = row['after'].split(' / ')
        words = row['words'].split()
        decoded = []
        assert len(blocks) == len(words), label
        for i, (marks, word) in enumerate(zip(blocks, words), 1):
            pos = label + '.' + str(i)
            units = []
            for token in marks.split():
                sign = token.rstrip('?')
                val = table[sign]
                if val == '*':
                    val = units[-1][1]
                elif val == '-':
                    val = ''
                elif val == '#':
                    val = None
                units.append((sign, val))
            decoded.append(''.join('#' if val is None else val for _, val in units))
            if result and result[-1][2].endswith('-'):
                pos, first, half, old = result.pop()
                word, units, marks = half[:-1] + word, old + units, first + ' ' + marks
            result.append((pos, marks, word, units))
        assert row['literal'] == ' '.join(decoded), (label, row['literal'], ' '.join(decoded))
    assert not original and not result[-1][2].endswith('-')
    assert len(result) == len({pos for pos, _, _, _ in result})
    for july, source in enumerate(('reading', 'july')):
        text = (HERE / SOURCES[source]).read_text(encoding='utf-8')
        printed = ' '.join(re.findall(r'\*\*(.*?)\*\*', text, re.S)).split()
        words = [word for pos, _, word, _ in result if pos.startswith('1r:') == bool(july)]
        assert [w.casefold() for w in printed] == [w.casefold() for w in words], source
    return result


def reading():
    return {l: w for l, g, w, u in revised()}


def mechanical():
    return [(l, [u]) for l, g, w, u in revised()]


def normal(s):
    return re.sub('[^a-z]', '', unicodedata.normalize('NFD', s.lower())).replace('v', 'u').replace('j', 'i')


def word_counts():
    counts = [[0, 0], [0, 0]]
    for label, marks, word, units in revised():
        count = counts[int(label.startswith('1r:'))]
        count[1] += 1
        if word.startswith('[?'):
            assert word.endswith(']'), word
            continue
        assert '?' not in marks and all(v is not None for _, v in units), (label, marks)
        assert normal(word) == normal(''.join(v for _, v in units)), (label, word, units)
        count[0] += 1
    return list(map(tuple, counts))


def pairs(only_july=False):
    rows = []
    for pos, marks, word, units in revised():
        if only_july and not pos.startswith('1r:'):
            continue
        for sign, value in units:
            rows.append(sign + '\t' + ('?' if value is None else value or '-'))
    return '\n'.join(rows) + '\n'


if __name__ == '__main__':
    verify_files()
    assert prior_counts() == [(257, 408), (8, 12)], prior_counts()
    header = ('# model: it-cinquecento\n# source: review_key.tsv on review.tsv, '
              'cipher tokens only, raised rings repeat the preceding value\n')
    (HERE / 'july_validation.tsv').write_text(header + pairs(only_july=True), encoding='utf-8')
    (HERE / 'validation.tsv').write_text(header + pairs(only_july=False), encoding='utf-8')
    counts = word_counts()
    outcome = json.loads((HERE / 'profile.json').read_text(encoding='utf-8'))['outcome']
    for t, (sure, n) in zip(outcome['texts'], counts, strict=True):
        assert (t['cipher_words'], t['holes'], t['read_share']) == (n, n - sure, round(sure / n, 4)), (t, sure, n)
        print(f"{t['doc']}: {sure}/{n} unmarked, {n - sure} holes ({t['state']})")
    assert outcome['texts'][1]['state'] == 'decoded, not read'
    assert outcome['fraction_read'] == outcome['texts'][0]['read_share']
