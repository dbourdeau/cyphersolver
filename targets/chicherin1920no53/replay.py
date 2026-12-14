"""Replay every cipher cell, check the marked reading, and measure the word count."""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import json
import re

HERE = Path(__file__).resolve().parent
DIVIDED = False
DOCUMENTS = {'6242': '', '10616': '_k1', '10614': '_184'}
SOURCES = {'key': 'key.json', 'transcription': ['ciphertext.txt', 'ciphertext_k1.txt', 'ciphertext_184.txt'],
           'reading': ['alignment.tsv', 'alignment_k1.tsv', 'alignment_184.tsv']}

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
    block = framing['block']
    first = source.copy()
    for i, original, replacement in framing.get('edits', []):
        assert source[i - 1] == original, (i, original)
        source[i - 1] = replacement
    seen = set()
    for row in entries('sample_collation.tsv'):
        if row['block'] == block:
            i = int(row['group']) - 1
            assert first[i] == row['earlier'] and source[i] == row['sample']
            seen.add(i)
    assert len(seen) == 27
    for row in entries(framing['second_pass']):
        if row['block'] == block:
            i = int(row['group']) - 1
            assert i not in seen and first[i] == source[i] == row['first']
            source[i] = row['adopted']
            seen.add(i)
    assert seen == set(range(len(source)))
    ciphertext = ''.join(source)
    assert len(ciphertext) == framing['length'] and re.fullmatch('[a-z?]+', ciphertext)
    return ciphertext

def continuation(page, right=False):
    """Preserve ten-letter runs. Erase unmatched fields unless testing alignment."""
    fields = groups(page)
    assert len(fields) == 161
    for i in (7, 17, 137):
        pair = fields[i] + fields[i + 1]
        assert len(pair) == 10
        fields[i:i + 2] = [pair[:5], pair[5:]]
    assert [i + 1 for i, f in enumerate(fields) if len(f) not in (5, 10)] == [42, 45, 61, 135, 142]
    def field(f):
        if len(f) in (5, 10):
            return f
        return f.rjust(5, '?')[-5:] if right else '?????'
    text = ''.join(map(field, fields))
    assert len(text) == 810 and text.count('?') == (6 if right else 25)
    return text

def radio184(gap=610, first=5, second=7):
    """Zero-based source fields and insertion offset in the de-duplicated tape."""
    raw = groups('pages005_037.txt')
    assert len(raw) == 193 and all(re.fullmatch('[a-z?]{5}', g) for g in raw)
    assert raw[1:3] == ['ianla'] * 2 and raw[8:12] == ['potla'] * 2 + ['vvpae'] * 2
    assert raw[4:8] == ['gtaps', 'ftaps', 'ainre', 'tinre']
    skip = {2, 4, 5, 6, 7, 9, 11} - {first, second}
    tape = ''.join(g for i, g in enumerate(raw) if i not in skip)
    assert len(tape) == 940 and tape.count('?') == 35
    return tape[:gap] + '?????' + tape[gap:]

def variants184(order):
    return {decrypt(radio184(gap, a, b), order)
            for gap in (610, 615, 620, 625) for a in (4, 5) for b in (6, 7)}

def replay(suffix):
    key = json_file('key.json')
    blocks = ([radio184()] if suffix == '_184' else
              [continuation('page121.txt')] if suffix == '_k1' else
              [stream(block) for block in key['blocks']])
    ciphertext = ''.join(blocks)
    assert ciphertext == ''.join(groups(f'ciphertext{suffix}.txt'))
    primary = ''.join(decrypt(s, key['order']) for s in blocks)
    assert primary == ''.join(groups(f'decryption{suffix}.txt'))
    return ciphertext, primary

def agreement(right):
    order = json_file('key.json')['order']
    left, tape = (decrypt(continuation(p, right), order) for p in ('page121.txt', 'page091_092.txt'))
    common = ''.join(a if a == b else '?' for a, b in zip(left, tape, strict=True))
    return sum(row['status'] in ('exact', 'corrected')
               and common[int(row['start']):int(row['end'])] == row['latin']
               for row in entries('alignment_k1.tsv'))

def measure(suffix):
    ciphertext, primary = replay(suffix)
    alignment = entries(f'alignment{suffix}.tsv')
    if suffix == '_184':
        alternatives = variants184(json_file('key.json')['order'])
        assert len(alternatives) == 8 and primary in alternatives
        for lo, hi in ((0, 111), (111, 465), (465, 945)):
            selected = [r for r in alignment if lo <= int(r['start']) < hi]
            assert int(selected[-1]['end']) == hi
            exact = [r for r in selected if r['status'] == 'exact']
            contingent = [r for r in selected if r['status'] == 'doubtful']
            assert all(all(t[int(r['start']):int(r['end'])] == r['raw'] for t in alternatives)
                       == (r['status'] == 'exact') for r in exact + contingent)
            assert all(r['raw'] == r['latin'] for r in contingent)
            n = sum(int(r['words']) for r in selected)
            assert all(int(r['words']) == (0 if r['status'] == 'marker' else
                       2 if r['edition'] == '[… 2]' else 1) for r in selected)
            assert (len(exact), len(contingent), n) == {
                0: (9, 0, 18), 111: (41, 1, 62), 465: (48, 5, 82)}[lo]
            print(f'184 [{lo},{hi}): {len(exact)+len(contingent)}/{n} on selected grid, '
                  f'{len(exact)}/{n} stable')
    elif suffix == '_k1':
        relay = decrypt(continuation('page091_092.txt'), json_file('key.json')['order'])
        assert all(row['relay'] == relay[int(row['start']):int(row['end'])] for row in alignment)
    else:
        assert all(row['raw_b'] == '?' * len(row['raw']) for row in alignment)
    body = read(f'reading_ru{suffix}.md').split('## Cipher body\n\n', 1)[1].split('\n## ', 1)[0]
    if suffix == '_k1':
        body = body.replace('Из-за', 'Из- за')
    if suffix == '_184':
        body = body.replace(' — ', ' ')
    tokens = re.findall(r'\[[^\]]*\]|\S+', body)
    assert tokens == [row['edition'] for row in alignment if row['edition']]
    cursor = 0
    count = Counter()
    for row in alignment:
        start, end = int(row['start']), int(row['end'])
        raw = primary[start:end]
        assert start == cursor and end > start and raw == row['raw'], row
        cursor = end
        status = row['status']
        latin = row['latin']
        if status == 'marker':
            # B13 ends at a presumed name marker whose shape is unresolved.
            marker = '?' if not suffix and start == 804 else 'x'
            assert not row['edition'] and raw == latin == marker
            continue
        if status == 'unread':
            assert not latin and row['edition'].startswith('[…')
            count['holes'] += int(row['edition'][2:-1].strip() or 1)
            continue
        supported = raw == latin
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
    for doc, suffix in DOCUMENTS.items():
        _, primary = replay(suffix)
        prefix = {'': '', '_k1': 'K1/', '_184': '184/'}[suffix]
        words = []
        for row in entries(f'alignment{suffix}.tsv'):
            a, b = int(row['start']), int(row['end'])
            words.append([(prefix + str(i + 1), primary[i] if primary[i] != '?' else None)
                          for i in range(a, b)])
        yield doc, words

def reading():
    result = {}
    for doc, suffix in DOCUMENTS.items():
        words = []
        for row in entries(f'alignment{suffix}.tsv'):
            if row['status'] == 'unread' or row['latin'] == '?':
                words.append('#' * len(row['raw']))
            elif row['status'] in ('exact', 'marker'):
                words.append(row['latin'])
            else:
                words.append('[' + row['latin'] + ']')
        result[doc] = ' '.join(words)
    return result

def main():
    for line in read('SHA256SUMS.txt').splitlines():
        digest, filename = line.split('  ', 1)
        blob = (HERE / filename).read_bytes().replace(b'\r', b'')
        assert hashlib.sha256(blob).hexdigest() == digest, filename
    outcome = json_file('profile.json')['outcome']
    total = read_words = 0
    assert [row['doc'] for row in outcome['texts']] == list(DOCUMENTS)
    for entry in outcome['texts']:
        doc = entry['doc']
        ciphertext, exact, holes = measure(DOCUMENTS[doc])
        assert (entry['cipher_words'], entry['holes']) == (exact + holes, holes)
        assert entry['read_share'] == round(exact / (exact + holes), 6)
        total += exact + holes
        read_words += exact
        print(f"{doc}: {len(ciphertext)} cells, {exact} of {exact + holes} cipher words exact, {holes} holes")
    assert outcome['fraction_read'] == round(read_words / total, 6)
    erased, right = agreement(False), agreement(True)
    assert (erased, right) == (56, 62)
    print(f"10616: Lwów and Hughes relay agree on {erased} words with erasures, {right} right-aligned")

if __name__ == '__main__':
    main()
