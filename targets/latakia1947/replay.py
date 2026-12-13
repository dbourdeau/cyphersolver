"""Replay the Exeter figures directly against the marked Arabic in reading.md."""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POLYPHONY = {}
SOURCES = dict(key='KEY.tsv', transcription='TRANSCRIPTION.txt', reading='reading.md')


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


table = list(csv.DictReader(read('KEY.tsv').splitlines(), delimiter='\t'))
key = {r['pair']: r['plain'] for r in table if r['plain'] != '?'}
assert len({r['pair'] for r in table}) == len(table)

DIVIDED = False
groups = {}
for line in read('TRANSCRIPTION.txt').splitlines():
    if re.match(r'# [A-E] after', line):
        label = line[2]
        groups[label] = []
    elif line and not line.startswith('#'):
        groups[label].extend(line.split())
assert ''.join(groups) == 'ABCDE'


def cut(seq, rtl=True, shift=0):
    assert all(re.fullmatch(r'[0-9?]{5}\??', token) for token in seq)
    digits = ''.join(token[:5][::-1] if rtl else token[:5] for token in seq)
    assert len(digits) % 2 == 0
    return [digits[i:i+2][::-1] for i in range(shift, len(digits)-1, 2)]


rows = {k: cut(seq) for k, seq in groups.items()}


def restore(label, text):
    # Compare in Arabic, reversing only the three marked editorial decisions.
    if label == 'A':
        text = text.replace('لت[ك]', 'لتك')
    elif label == 'C':
        text = text.replace('باعما[ل]', 'باعما')
    elif label == 'D':
        text = text.replace('حوا[د]ث', 'حوا[…]ث')
    return text.replace(' ', '')


# docs/_replay keeps ASCII letters only, merging j/i and v/u. Give each
# Arabic character a distinct prefix-free code. Keep brackets and holes.
alphabet = 'ابتجحدرسشصطعفقكلمنهويءةثخذزضظغ'
letters = 'abcdefghiklmnopqrstuwyz'
codes = {c: letters[i] if i < len(letters) else 'x' + letters[i - len(letters)]
         for i, c in enumerate(alphabet)}
assert len(set(codes)) == 30


def encode(s):
    return ''.join(c if c in ' []…' else codes[c] for c in s)


def reading():
    spans = re.findall(r'⟦([^⟧]+)⟧', read('reading.md'))
    assert len(spans) == len(rows)
    return {k: encode(s) for k, s in zip(rows, spans)}


def mechanical():
    for label, seq in rows.items():
        words = [[]]
        for k in seq:
            if key.get(k) == 'SPACE':
                assert words[-1]
                words.append([])
            else:
                words[-1].append((k, encode(key[k]) if k in key else None))
        yield label, [word for word in words if word]


def products():
    lines = ['run\tpair_number\tpair\toutput']
    pairs = ['# model: ar-jahiz', '# source: TRANSCRIPTION.txt and KEY.tsv, all runs in reading order']
    pairs.append('# note: CLEAR breaks the score at intervening plain Arabic. It is not a cipher pair.')
    for label, seq in rows.items():
        if label != 'A':
            pairs.append('CLEAR\t?')
        for i, k in enumerate(seq, 1):
            v = key.get(k, '?')
            lines.append(f'{label}\t{i}\t{k}\t{v}')
            # The model scores unspaced letters. Keep dividers as zero letters.
            pairs.append(k + '\t' + ('-' if v == 'SPACE' else v))
    return {'decryption.tsv': '\n'.join(lines) + '\n', 'validation.tsv': '\n'.join(pairs) + '\n'}


def check():
    for name, expected in products().items():
        assert read(name) == expected, name
    spans = re.findall(r'⟦([^⟧]+)⟧', read('reading.md'))
    assert len(spans) == len(rows)
    assert len(re.findall(r'⟦([^⟧]+)⟧', read('translation.md'))) == len(rows)
    words = holes = 0
    for label, s in zip(rows, spans):
        literal = ''.join(key.get(k, '[…]') for k in rows[label]).replace('SPACE', ' ').strip()
        assert restore(label, s) == literal, (label, literal, s)
        words += len(s.split())
        holes += sum('[' in w for w in s.split())
        print(label, len(rows[label]), literal)
    profile = json.loads(read('profile.json'))
    out = profile['outcome']
    item = out['texts'][0]
    pairs = sum(rows.values(), [])
    assert len(pairs) == profile['documents'][0]['length']['tokens']
    assert set(pairs) == {r['pair'] for r in table}
    assert (words, holes) == (item['cipher_words'], item['holes'])
    assert round((words - holes) / words, 6) == item['read_share'] == out['fraction_read']
    print('Assigned pairs', sum(k in key for k in pairs), '/', len(pairs))
    print('Strict words', words - holes, '/', words, 'with', holes, 'holes')


if __name__ == '__main__':
    if sys.argv[1:] == ['--build']:
        for name, data in products().items():
            (ROOT / name).write_text(data, encoding='utf-8', newline='\n')
    else:
        check()
