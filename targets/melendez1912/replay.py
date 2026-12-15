"""Reproduce all nine cipher runs, the in-place decryption and the strict count."""
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
SOURCES = dict(key='key.tsv', transcription='transcription.txt', reading='reading.md')
DIVIDED = False
POLYPHONY = {}


def read(name):
    return (HERE / name).read_text(encoding='utf-8')


rows = [line.split('\t') for line in read('alfabeto_21.tsv').splitlines() if line and not line.startswith('#')]
flat = ['token\tvalue\tcolumn\tsheet_transcription']
for value, a, b in rows:
    for column, t in [('I', a), ('II', b)]:
        flat.append(f"{t.rstrip('?')}\t{value}\t{column}\t{t}")
table = '\n'.join(flat) + '\n'
if __name__ == '__main__' and '--write' in sys.argv:
    (HERE / SOURCES['key']).write_text(table, encoding='utf-8')
assert read(SOURCES['key']) == table, 'key.tsv disagrees with alfabeto_21.tsv'
KEY = dict(line.split('\t')[:2] for line in read(SOURCES['key']).splitlines()[1:])
assert len(KEY) == 2 * len(rows) == 80
cipher = re.compile(r'\[\[(.*?)\]\]', re.S)
source = read(SOURCES['transcription'])
runs = [re.split(r'[.\s]+', part) for part in cipher.findall(source)]


def mechanical():
    return [(str(i), [[(t, KEY[t]) for t in run]]) for i, run in enumerate(runs, 1)]


def reading():
    parts = re.findall(r'\*\*(.*?)\*\*', read(SOURCES['reading']), re.S)
    assert len(parts) == len(runs) == 9
    return {str(i): part for i, part in enumerate(parts, 1)}


def plain(s):
    return re.sub('[^a-zñ]', '', s.lower().translate(str.maketrans('áéíóúü', 'aeiouu')))


def derive():
    # Align to the literal decryption before allowing the single marked surname.
    words = ['run\tgroups\tkey_output\treading\tstatus']
    pairs = ['# model: es-modern', '# source: transcription.txt and alfabeto_21.tsv, all nine runs']
    raw = []
    total = exact = 0
    for i, part in reading().items():
        run = runs[int(i) - 1]
        raw.append(''.join(KEY[t] for t in run))
        pairs.extend(f'{t}\t{KEY[t]}' for t in run)
        pos = 0
        for word in part.split():
            value = plain(word)
            status = 'exact'
            if word in ('J.', 'Z.'):
                status = 'initial'
            elif word == '[?Ramírez]':
                value, status = 'ramires', 'hole'
            else:
                assert '[' not in word and '?' not in word
            start = pos
            decoded = ''
            while len(decoded) < len(value):
                decoded += KEY[run[pos]]
                pos += 1
            assert decoded == value and pos > start, (i, value, decoded)
            words.append('\t'.join([i, ' '.join(run[start:pos]), decoded, word, status]))
            total += status != 'initial'
            exact += status == 'exact'
        assert pos == len(run)
    assert (exact, total) == (23, 24)
    tokens = sum(runs, [])
    counts = [sum(t in {row[j] for row in rows} for t in tokens) for j in (1, 2)]
    print(f'{len(tokens)} groups, {len(set(tokens))} distinct, firm I/II {counts}, '
          f'68 x {tokens.count("68")}, 84 x {tokens.count("84")}, {exact}/{total} strict')
    # Retain clear text in place and reproduce the typewritten line breaks.
    def replace(match):
        numbers = match[1]
        return '[[' + re.sub(r'\d+|[. ]+', lambda m: KEY.get(m[0], ''), numbers) + ']]'
    decrypted = cipher.sub(replace, source).replace('Cipher runs', 'Literal key output')
    assert [r.replace('\n', '') for r in cipher.findall(decrypted)] == raw
    return {'decryption.txt': decrypted, 'strict_words.tsv': '\n'.join(words) + '\n',
            'validation.tsv': '\n'.join(pairs) + '\n'}


if __name__ == '__main__':
    for name, text in derive().items():
        if '--write' in sys.argv:
            (HERE / name).write_text(text, encoding='utf-8')
        elif read(name) != text:
            raise SystemExit(f'{name} differs from replay')
