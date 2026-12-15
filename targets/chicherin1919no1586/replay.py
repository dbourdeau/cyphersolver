"""Rebuild the whole ciphertext and grid, verify the reading and measure its read share."""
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
    return [token for line in text(name).splitlines() for token in line.partition('#')[0].split()]

def load_key():
    return json.loads(text('key.json'))

def stream(key):
    raw = [g for page in key['pages'] for g in groups(page)]
    for index, edit in sorted(key['alignment'].items(), key=lambda item: int(item[0]), reverse=True):
        index = int(index)
        assert raw[index] == edit['before'], (index, raw[index], edit)
        raw[index:index+1] = edit['after']
    ciphertext = ''.join(raw).replace('.', '?')
    assert len(ciphertext) == key['length']
    assert re.fullmatch('[a-z?]+', ciphertext)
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
    assert offset == len(ciphertext)
    assert ''.join(''.join(grid[column::width]) for column in order) == ciphertext
    return ''.join(grid)

def alignments():
    return list(csv.DictReader(text('alignment.tsv').splitlines(), delimiter='\t'))

def mechanical():
    offset = 0
    lines = []
    for i, row in enumerate(alignments(), 1):
        raw = row['received']
        if row['status'] != 'marker':
            lines.append((str(i), [[(str(offset+j+1), sign) for j, sign in enumerate(raw)]]))
        offset += len(raw)
    return lines

def reading():
    return {str(i): row['edition'] for i, row in enumerate(alignments(), 1)
            if row['status'] != 'marker'}

def russian_body():
    after = text('reading_ru.md').split('## Cipher body\n\n', 1)[1]
    return after.split('\n## ', 1)[0].split()

def measure():
    key = load_key()
    ciphertext = stream(key)
    assert ciphertext == ''.join(groups('ciphertext.txt'))
    grid = decrypt(ciphertext, key['order'])
    assert grid == ''.join(groups('decryption.txt'))
    rows = alignments()
    assert grid == ''.join(row['received'] for row in rows)
    assert russian_body() == [row['russian'] for row in rows if row['russian']]
    for row in rows:
        raw, proposed = row['received'], row['edition']
        state = row['status']
        bare = proposed.strip('[]')
        assert state in {'exact', 'corrected', 'doubtful', 'marker'}
        if state == 'exact':
            assert raw == proposed and '[' not in row['russian'] and '?' not in raw
        if state in {'corrected', 'doubtful'}:
            assert proposed.startswith('[') and proposed.endswith(']')
            assert row['russian'].startswith('[') and ']' in row['russian']
        if state == 'corrected':
            assert raw != bare and len(raw) == len(bare)
        if state == 'marker':
            assert raw == proposed or row['russian'] == '[x]' and raw == 'g' and proposed == '[x]'
    counts = Counter(row['status'] for row in rows)
    supplied = sum(a != b for row in rows if row['status'] == 'corrected'
                   for a, b in zip(row['received'], row['edition'].strip('[]')))
    return counts, supplied, ciphertext

def check_hashes():
    for line in text('SHA256SUMS.txt').splitlines():
        expected, filename = line.split(maxsplit=1)
        encoded = (HERE / filename).read_bytes().replace(b'\r\n', b'\n')
        assert hashlib.sha256(encoded).hexdigest() == expected, filename

def main():
    check_hashes()
    counts, supplied, ciphertext = measure()
    total = sum(counts[state] for state in ('exact', 'corrected', 'doubtful'))
    holes = counts['corrected'] + counts['doubtful']
    outcome = json.loads(text('profile.json'))['outcome']
    entry, = outcome['texts']
    assert (entry['cipher_words'], entry['holes']) == (total, holes)
    assert (outcome['fraction_read'], entry['read_share']) == (round(counts['exact']/total, 6),) * 2
    print(f"{entry['doc']}: {len(ciphertext)} slots, {ciphertext.count('?')} unknown; "
          f"{counts['exact']} exact, {counts['corrected']} corrected, {counts['doubtful']} doubtful "
          f"of {total} cipher words; {supplied} changed cells in corrected words.")

if __name__ == '__main__':
    main()
