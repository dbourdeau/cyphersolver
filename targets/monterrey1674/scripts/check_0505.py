"""Check the two independent copies, settlement, and word spans on f. 332r."""
import csv
from pathlib import Path

root = Path(__file__).resolve().parent.parent


def groups(filename):
    rows = (root / filename).read_text().splitlines()
    return [row.split('\t')[3].split() for row in rows]


first = groups('transcription/raw/0505_A.tsv')
second = groups('transcription/raw/0505_B.tsv')
settled = groups('transcription/0505_cipher_settled.tsv')
assert [len(line) for line in first] == [7, 17, 16, 16, 13]
assert [len(line) for line in second] == [len(line) for line in first]
assert first[4][6] == 'x?'
first[4][6] = 'x'
assert settled == first
assert [(i, j) for i, (a, b) in enumerate(zip(first, second), 1)
        for j, (x, y) in enumerate(zip(a, b), 1) if x != y] == [(2, 6), (5, 4)]

with (root / 'key.tsv').open() as stream:
    key = {r[0]: r[1] for r in csv.reader(stream, delimiter='\t') if r and not r[0].startswith('#')}
values = [key.get(group, '[unknown]') for line in settled for group in line]
assert values.count('') == 2 and values.count('[unknown]') == 1
cursor = 0
strict = 0
restored = []
with (root / 'transcription/settling/0505_words.tsv').open() as stream:
    for word in csv.DictReader(stream, delimiter='\t'):
        start, end = int(word['first']) - 1, int(word['last'])
        assert start == cursor and end > start
        literal = ''.join(values[start:end])
        if word['status'] == 'strict':
            assert word['word'] == literal, (start, literal, word)
            strict += 1
        else:
            assert word['status'] == 'restored'
            restored.append((literal, word['word']))
        cursor = end
assert cursor == len(values) == 69 and strict == 28
assert restored == [('arrita', 'arrime'), ('nr[unknown]', 'parte')]
print('f. 332r: two readers agreed on 67/69 preferred groups; 28/30 strict words.')
