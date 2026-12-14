"""Replay the July addition. Check both letters against the published mechanical files.
Run directly to regenerate the validation pairs and report word counts.
"""
import csv
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.tsv', transcription='july_transcription.txt', reading='july_reading.md')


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


def mechanical():
    # The April reading is a prior edition with its own grading conventions.
    # This adapter compares the entire July passage, joined across line breaks.
    return [('1r', [[(s, v) for _, row in decode('july_') for s, v in row if s is not None]])]


def reading():
    run, = re.findall(r'\*\*(.*?)\*\*', (HERE / SOURCES['reading']).read_text(encoding='utf-8'), re.S)
    return {'1r': run}


def pairs(prefix):
    rows = []
    for label, units in decode(prefix):
        rows.append('# ' + label)
        for sign, value in units:
            if sign is None:
                continue
            rows.append(sign + '\t' + ('?' if value is None else value or '-'))
    return '\n'.join(rows) + '\n'


def word_counts():
    # Retain the published April word divisions. Include the code groups
    # left out of that list, one hole per occurrence (minimum extent).
    april = (HERE / 'reading.md').read_text(encoding='utf-8').split('```')[1]
    words = [(line.split()[0], w) for line in april.splitlines()
             for w in line.split()[1:] if w != '(H)' and not w.endswith('-')]
    codes = sum(s is not None and s.startswith('{') for _, row in decode('') for s, _ in row)
    # The April notes flag satisfare. At these other bare words the
    # mechanical file has an extra letter or a different spelling.
    doubtful = {('39r:05', 'satisfare'), ('39r:08', 'se'), ('39r:14', 'consorte'),
                ('40r:11', "ch'ella"), ('40v:04', 'i'), ('40vB:02', "ch'ella")}
    if not doubtful.issubset(words):
        raise ValueError('Check the April word list')
    sure = sum(not w.endswith(('~', '!')) and '[' not in w and (label, w) not in doubtful
               for label, w in words)
    july = reading()['1r'].split()
    return [(sure, len(words) + codes), (sum('[' not in w for w in july), len(july))]


def verify_files():
    for line in lines('SHA256SUMS.txt'):
        digest, name = line.split('  ', 1)
        data = (HERE / name).read_bytes().replace(b'\r\n', b'\n')
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f'Hash mismatch for {name}')


if __name__ == '__main__':
    verify_files()
    header = ('# model: it-cinquecento\n# source: key.tsv (value_reading), '
              'cipher tokens only, raised rings repeat the preceding value\n')
    july = pairs('july_')
    for name, body in [('july_validation.tsv', july), ('validation.tsv', pairs('') + july)]:
        (HERE / name).write_text(header + body, encoding='utf-8')
    print('July cipher tokens', len(mechanical()[0][1][0]))
    counts = word_counts()
    outcome = json.loads((HERE / 'profile.json').read_text(encoding='utf-8'))['outcome']
    for entry, (sure, total) in zip(outcome['texts'], counts, strict=True):
        assert (entry['cipher_words'], entry['holes']) == (total, total - sure)
        assert entry['read_share'] == round(sure / total, 4)
        print(f"{entry['doc']}: {sure}/{total} unmarked, {total - sure} holes ({entry['state']})")
    april, july = outcome['texts']
    assert july['state'] == 'decoded, not read'
    assert outcome['fraction_read'] == april['read_share']
