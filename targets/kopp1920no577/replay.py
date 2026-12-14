"""Replay the complete columnar transposition and audit the Russian edition."""
from collections import Counter
from pathlib import Path
import csv
import hashlib
import json
import re

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {'key': 'key.json', 'transcription': 'ciphertext.txt', 'reading': 'reading_ru.md'}


def text(name):
    return (HERE / name).read_text(encoding='utf-8')


def groups(name):
    return [t for line in text(name).splitlines() for t in line.partition('#')[0].split()]


def load_key():
    return json.loads(text('key.json'))


def stream(key):
    # Rebuild the working ciphertext from the sheets, with no emendations from the edition.
    raw = [g for page in key['pages'] for g in groups(page)]
    for index, edit in sorted(key['alignment'].items(), key=lambda p: -int(p[0])):
        i = int(index)
        assert raw[i:i+len(edit['before'])] == edit['before']
        raw[i:i+len(edit['before'])] = edit['after']
    initial = ''.join(raw).replace('.', '?')
    neon, sol = (''.join(groups(name)) for name in key['aligned_transcriptions'])
    assert len(initial) == len(neon) == len(sol) == key['length']
    ciphertext = ''.join(n if n == s and n != '?' else a for a, n, s in zip(initial, neon, sol))
    assert len(ciphertext) == key['length'] and re.fullmatch('[a-z?]+', ciphertext)
    return ciphertext


def decrypt(ciphertext, order):
    width = len(order)
    assert sorted(order) == list(range(width))
    grid = [''] * len(ciphertext)
    offset = 0
    for column in order:
        size = len(grid[column::width])
        grid[column::width] = ciphertext[offset:offset + size]
        offset += size
    assert ''.join(''.join(grid[column::width]) for column in order) == ciphertext
    return ''.join(grid)


def measure():
    key = load_key()
    ciphertext = stream(key)
    assert ciphertext == ''.join(groups('ciphertext.txt'))
    grid = decrypt(ciphertext, key['order'])
    assert grid == ''.join(groups('decryption.txt'))
    rows = list(csv.DictReader(text('alignment.tsv').splitlines(), delimiter='\t'))
    russian = text('reading_ru.md').split('## Cipher body\n\n')[1].split('\n## ')[0].split()
    assert [word for word in russian if word != '—'] == [row['russian'] for row in rows if row['russian']]
    offset = 0
    counts = Counter()
    for row in rows:
        raw, status, ru = row['received'], row['status'], row['russian']
        assert int(row['offset']) == offset
        assert grid[offset:offset + len(raw)] == raw
        offset += len(raw)
        marked = row['letters']
        parts = re.findall(r'\[[a-z]+\]|\{[a-z]+\}|[a-z?]', marked)
        assert ''.join(parts) == marked
        cells = [(part[0], c) for part in parts for c in part.strip('[]{}')]
        assert len(cells) == len(raw)
        for (kind, c), r in zip(cells, raw):
            assert (kind == '[') == (c != r)
        clean = ''.join(c for k, c in cells if k != '{')
        if status == 'marker':
            assert clean == 'x' and ru == ('[x]' if raw != 'x' else '')
        elif status == 'doubtful':
            assert ru.startswith(('[?', '[…]'))
        elif status == 'corrected':
            assert raw != clean and ru.startswith('[') and ']' in ru
        else:
            assert status == 'exact' and ru and '[' not in ru and '?' not in raw and raw == clean
        counts[status] += 1
    assert offset == len(grid)
    assert len(key["order"]) == key["width"]
    outcome = json.loads(text('profile.json'))['outcome']
    entry, = outcome['texts']
    holes = counts['corrected'] + counts['doubtful']
    total = counts['exact'] + holes
    assert (entry['cipher_words'], entry['holes']) == (total, holes)
    assert entry['read_share'] == outcome['fraction_read'] == round(counts['exact']/total, 6)
    return rows, counts


def mechanical():
    for row in measure()[0]:
        if row['status'] != 'marker':
            i = int(row['offset'])
            yield str(i), [[(str(i+j+1), sign) for j, sign in enumerate(row['received'])]]


def reading():
    result = {}
    for row in measure()[0]:
        status = row['status']
        if status == 'marker':
            continue
        value = re.sub(r'\{[a-z]+\}', '', row['letters']).replace('[', '').replace(']', '')
        result[row['offset']] = ('[…]' if status == 'doubtful' else
                                 '[' + value + ']' if status == 'corrected' else value)
    return result


if __name__ == '__main__':
    for line in text('SHA256SUMS.txt').splitlines():
        expected, name = line.split(maxsplit=1)
        assert hashlib.sha256(text(name).encode('utf-8')).hexdigest() == expected, name
    _, counts = measure()
    print(f"{load_key()['length']} cells re-enciphered. {counts['exact']} exact, "
          f"{counts['corrected']} corrected, {counts['doubtful']} doubtful, "
          f"{counts['marker']} markers. Checksums match.")
