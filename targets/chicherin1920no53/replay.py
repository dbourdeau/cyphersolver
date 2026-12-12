"""Replay every cipher cell, check the marked reading, and measure the word count."""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import json
import re

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {'key': 'key.json', 'transcription': 'ciphertext.txt', 'reading': 'alignment.tsv'}

def read(name):
    return (HERE / name).read_text(encoding='utf-8')

def json_file(name):
    return json.loads(read(name))

def groups(name):
    return [unit for line in read(name).splitlines() for unit in line.partition('#')[0].split()]

def entries(name):
    return list(csv.DictReader(read(name).splitlines(), delimiter='\t'))

def decrypt(ciphertext, order):
    width = len(order)
    assert sorted(order) == list(range(width))
    plaintext = [''] * len(ciphertext)
    offset = 0
    for column in order:
        size = len(plaintext[column::width])
        plaintext[column::width] = ciphertext[offset:offset + size]
        offset += size
    assert ''.join(''.join(plaintext[c::width]) for c in order) == ciphertext
    return ''.join(plaintext)

def stream(framing):
    source = [group for page in framing['pages'] for group in groups(page)]
    for i, original, replacement in framing.get('edits', []):
        assert source[i - 1] == original, (i, original)
        source[i - 1] = replacement
    ciphertext = ''.join(source)
    assert len(ciphertext) == framing['length'] and re.fullmatch('[a-z?]+', ciphertext)
    return ciphertext

def replay():
    key = json_file('key.json')
    blocks = [stream(block) for block in key['blocks']]
    ciphertext = ''.join(blocks)
    assert ciphertext == ''.join(groups('ciphertext.txt'))
    primary = ''.join(decrypt(s, key['order']) for s in blocks)
    assert primary == ''.join(groups('decryption.txt'))
    if 'second_copy' in key:
        other = stream(key['second_copy'])
        assert len(other) == len(ciphertext) and other == ''.join(groups('ciphertext_manuscript.txt'))
        secondary = decrypt(other, key['order'])
        assert secondary == ''.join(groups('decryption_manuscript.txt'))
    else:
        secondary = '?' * len(primary)
    return ciphertext, primary, secondary

def measure():
    ciphertext, primary, secondary = replay()
    alignment = entries('alignment.tsv')
    body = read('reading_ru.md').split('## Cipher body\n\n', 1)[1].split('\n## ', 1)[0]
    tokens = re.findall(r'\[[^\]]*\]|\S+', body)
    assert tokens == [row['edition'] for row in alignment if row['edition']]
    cursor = 0
    count = Counter()
    for row in alignment:
        start, end = int(row['start']), int(row['end'])
        raw, alt = primary[start:end], secondary[start:end]
        assert start == cursor and end > start and raw == row['raw'] and alt == row['raw_b'], row
        cursor = end
        status = row['status']
        latin = row['latin']
        if status == 'marker':
            assert not row['edition'] and raw == latin == 'x'
            continue
        if status == 'unread':
            assert not latin and row['edition'].startswith('[…')
            count['holes'] += int(row['edition'][2:-1].strip() or 1)
            continue
        supported = len(latin) == len(raw) and all(c in (a, b) for c, a, b in zip(latin, raw, alt))
        if status == 'exact':
            assert supported and not row['edition'].startswith('['), row
            count['read'] += 1
        else:
            assert status in ('corrected', 'doubtful') and row['edition'].startswith('['), row
            assert status == 'doubtful' or not supported
            count['holes'] += 1
    assert cursor == len(primary)
    return ciphertext, count['read'], count['holes']

def mechanical():
    document, = json_file('profile.json')['outcome']['texts']
    _, primary, secondary = replay()
    words = []
    for row in entries('alignment.tsv'):
        a, b = int(row['start']), int(row['end'])
        words.append([(str(i + 1), primary[i] if primary[i] != '?' else
                       secondary[i] if secondary[i] != '?' else None) for i in range(a, b)])
    return [(document['doc'], words)]

def alternatives():
    key = json_file('key.json')
    if 'second_copy' not in key:
        return {}
    _, primary, secondary = replay()
    return {str(i): [b] for i, (a, b) in enumerate(zip(primary, secondary), 1)
            if a != '?' and b not in ('?', a)}

POLYPHONY = alternatives()

def reading():
    document, = json_file('profile.json')['outcome']['texts']
    words = []
    for row in entries('alignment.tsv'):
        latin, raw, alt = row['latin'], row['raw'], row['raw_b']
        if row['status'] == 'unread':
            words.append('#' * len(raw))
        elif row['status'] == 'exact':
            words.append(latin)
        else:
            # A whole-word bracket also marks changed word lengths and conjectures.
            words.append('[' + latin + ']')
    return {document['doc']: ' '.join(words)}

def main():
    for line in read('SHA256SUMS.txt').splitlines():
        digest, filename = line.split('  ', 1)
        blob = (HERE / filename).read_bytes().replace(b'\r', b'')
        assert hashlib.sha256(blob).hexdigest() == digest, filename
    ciphertext, exact, holes = measure()
    outcome = json_file('profile.json')['outcome']
    entry, = outcome['texts']
    assert (entry['cipher_words'], entry['holes']) == (exact + holes, holes)
    assert entry['read_share'] == outcome['fraction_read'] == round(exact / (exact + holes), 6)
    print(f"{entry['doc']}: {len(ciphertext)} cells, {exact} of {exact + holes} cipher words exact, {holes} holes")

if __name__ == '__main__':
    main()
