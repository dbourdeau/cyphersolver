"""Rebuild the whole ciphertext and grid, verify the reading and measure its read share."""
from collections import Counter
from pathlib import Path
import csv
import hashlib
import json
import re

HERE = Path(__file__).resolve().parent
DIVIDED = False
DOCS = {'6238': '', '9475': '9475/'}
SOURCES = {'key': 'key.json', 'transcription': 'ciphertext.txt, 9475/ciphertext.txt',
           'reading': 'reading_ru.md, 9475/reading_ru.md'}

def text(name):
    return (HERE / name).read_text(encoding='utf-8')

def groups(name):
    return [token for line in text(name).splitlines() for token in line.partition('#')[0].split()]

def load_key(doc='6238'):
    key = json.loads(text('key.json'))
    if doc == '9475':
        # The same order, different indicator and unedited station 11 pages.
        key.update(indicator='40660', length=660, alignment={},
                   pages=['9475/page078.txt', '9475/page079.txt'])
    return key

def stream(key):
    raw = [g for page in key['pages'] for g in groups(page)]
    for index, edit in sorted(key['alignment'].items(), key=lambda item: int(item[0]), reverse=True):
        index = int(index)
        assert raw[index] == edit['before'], (index, raw[index], edit)
        raw[index:index+1] = edit['after']
    if key['indicator'] == '40660':
        collation = list(csv.DictReader(text('9475/collation.tsv').splitlines(), delimiter='\t'))
        assert raw == [r['F'] for r in collation]
        hooks = {r['group_letter']: r for r in csv.DictReader(text('9475/loops.tsv').splitlines(), delimiter='\t')}
        assert len(hooks) == sum(c in 'ce' for g in raw for c in g) == 55
        for r in csv.DictReader(text('9475/choices.tsv').splitlines(), delimiter='\t'):
            i, j = int(r['group']) - 1, int(r['position']) - 1
            src = r['source']
            assert collation[i][src] == r['upstream_group']
            assert raw[i][j] == r['former']
            if src == 'F':
                h = hooks[f'{i+1}.{j+1}']
                assert max(int(h[k]) for k in ('hole125', 'hole145', 'hole165')) < 60
                assert r['letter'] == 'c' and r['former'] == 'e'
            else:
                assert len(collation[i][src]) == 5 and collation[i][src][j] == r['letter']
            raw[i] = raw[i][:j] + r['letter'] + raw[i][j+1:]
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

def alignments(prefix):
    return list(csv.DictReader(text(prefix+'alignment.tsv').splitlines(), delimiter='\t'))

def word_rows():
    for doc, prefix in DOCS.items():
        offset = 0
        for i, row in enumerate(alignments(prefix), 1):
            if row['status'] != 'marker':
                label = f'{doc}/{i}' if prefix else str(i)
                yield label, prefix, offset, row
            offset += len(row['received'])

def mechanical():
    for doc in DOCS:
        measure(doc)
    return [(label, [[(prefix+str(offset+j+1), sign) for j, sign in enumerate(row['received'])]])
            for label, prefix, offset, row in word_rows()]

def reading():
    return {label: row['edition'] if row['status'] == 'exact' else '#' * len(row['received'])
            for label, _, _, row in word_rows()}

def russian_body(prefix):
    after = text(prefix+'reading_ru.md').split('## Cipher body\n\n', 1)[1]
    return after.split('\n## ', 1)[0].split()

def measure(doc):
    prefix = DOCS[doc]
    key = load_key(doc)
    ciphertext = stream(key)
    assert ciphertext == ''.join(groups(prefix+'ciphertext.txt'))
    if doc == '9475':
        collation = list(csv.DictReader(text('9475/collation.tsv').splitlines(), delimiter='\t'))
        assert [int(r['group']) for r in collation] == list(range(1,133))
        assert [r['F'] for r in collation] == groups('9475/page078.txt') + groups('9475/page079.txt')
        assert all(len(r['F']) == 5 for r in collation)
        assert collation[-1]['F'] == 'sstog' and collation[-1]['T'] == 'sstop'
    grid = decrypt(ciphertext, key['order'])
    assert grid == ''.join(groups(prefix+'decryption.txt'))
    rows = alignments(prefix)
    assert grid == ''.join(row['received'] for row in rows)
    assert russian_body(prefix) == [row['russian'] for row in rows if row['russian']]
    for row in rows:
        raw, proposed = row['received'], row['edition']
        state = row['status']
        bare = proposed.strip('[]')
        assert state in {'exact', 'corrected', 'doubtful', 'marker'}
        if state == 'exact':
            assert raw == proposed and '[' not in row['russian'] and '?' not in raw
        if state in {'corrected', 'doubtful'}:
            assert proposed.startswith('[') and proposed.endswith(']')
            assert row['russian'].lstrip('(').startswith('[') and ']' in row['russian']
        if state == 'corrected':
            assert raw != bare
            if len(raw) != len(bare):
                assert doc == '9475' and (raw, bare) in {
                    ('pianadcatoe', 'piatnadcatoe'), ('raonah', 'raionah')}
        if state == 'marker':
            assert raw == proposed or row['russian'] == '[x]' and raw == 'g' and proposed == '[x]'
    if doc == '6238':
        supplied = sum(a != b for row in rows if row['status'] == 'corrected'
                       for a, b in zip(row['received'], row['edition'].strip('[]')))
        assert supplied == 35
    counts = Counter(row['status'] for row in rows)
    return counts, ciphertext

def check_hashes():
    for line in text('SHA256SUMS.txt').splitlines():
        expected, filename = line.split(maxsplit=1)
        encoded = (HERE / filename).read_bytes().replace(b'\r\n', b'\n')
        assert hashlib.sha256(encoded).hexdigest() == expected, filename

def main():
    check_hashes()
    outcome = json.loads(text('profile.json'))['outcome']
    entries = {entry['doc']: entry for entry in outcome['texts']}
    assert entries.keys() == DOCS.keys()
    all_words = all_exact = 0
    for doc, entry in entries.items():
        counts, ciphertext = measure(doc)
        exact = counts['exact']
        sense = exact + counts['corrected']
        total = sense + counts['doubtful']
        assert (entry['cipher_words'], entry['holes']) == (total, total-exact)
        assert entry['read_share'] == round(exact/total, 6)
        print(f"{doc}: {len(ciphertext)} slots, {ciphertext.count('?')} unknown, "
              f"{exact} exact, {counts['corrected']} corrected, {counts['doubtful']} doubtful "
              f"of {total} cipher words, {sense} by sense.")
        all_words += total
        all_exact += exact
    assert outcome['fraction_read'] == round(all_exact/all_words, 6)

if __name__ == '__main__':
    main()
