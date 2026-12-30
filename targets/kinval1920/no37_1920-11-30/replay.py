"""Adapter for docs/_replay.py: does the key give the words that reading.md shows without brackets?

    python docs/_replay.py kinval1920/no37_1920-11-30 --check

docs/_replay.py folds text to ASCII, so each Cyrillic letter is sent as two Latin letters."""
import csv
import importlib.util
import pathlib
import re

D = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.tsv', 'reading': 'reading.md, alignment.tsv'}
C2L = {c: 'abcdef'[i % 6] + 'klmnop'[(i + i // 6) % 6] for i, c in enumerate('оеаинтсрвлкмдпуяыьгзбчхжшюцщфэъй')}
HOLE = re.compile(r'\[…(?: (\d+))?\]')


def decode():
    spec = importlib.util.spec_from_file_location('decode_kinval1920/no37_1920-11-30', D / 'decode.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.segments()


def rows():
    """alignment.tsv, checked: its spans cover the key output and its words are the words of reading.md."""
    with (D / 'alignment.tsv').open(encoding='utf-8') as f:
        table = list(csv.DictReader(f, delimiter='\t'))
    text, out = passages(), []
    for name, units in decode():
        units = [x for x in units if len(x[0]) != 1]  # a single figure carries no letter
        mine = [r for r in table if r['passage'] == name]
        at = 0
        for r in mine:
            assert int(r['start']) == at <= int(r['end']), r
            at = int(r['end'])
            assert r['key_output'] == ''.join(v or '·' for _, v in units[int(r['start']):at]), r
            out.append((name, r['reading'], units[int(r['start']):at]))
        assert not mine or at == len(units), name
        assert ' '.join(r['reading'] for r in mine) == text.get(name, ''), name
    return out


def mechanical():
    """One line per word of the reading, so that a word is compared with its own signs only."""
    return [(f'{n} word {i}', [[(u, C2L[v] if v else '##') for u, v in units]]) for i, (n, _, units) in enumerate(rows(), 1) if units]


def passages():
    """{name: marked Russian text}: the quoted lines under each ### heading of reading.md."""
    out, name = {}, None
    for line in (D / 'reading.md').read_text(encoding='utf-8').splitlines():
        if line.startswith('### '):
            name = line[4:].strip()
        elif name and line.startswith('> '):
            out[name] = (out.get(name, '') + ' ' + line[2:]).strip()
    return out


def words(text):
    text = HOLE.sub(lambda m: ' […] ' * int(m[1] or 1), text)
    return [w for w in text.split() if '…' in w or re.search('[а-яё]', w.lower())]


def reading():
    out = {}
    for i, (name, word, units) in enumerate(rows(), 1):
        if '…' in word:
            size, count = 2 * len(units), int(HOLE.fullmatch(word)[1] or 1)
            text = ' '.join('#' * max(1, size // count + (k < size % count)) for k in range(count))
        else:
            text = ''.join(c if c in '[]' else C2L.get(c, '') for c in word.lower().replace('й', 'и').replace('‹', '[').replace('›', ']'))
        if units:
            out[f'{name} word {i}'] = text
    return out


if __name__ == '__main__':
    total = exact = 0
    for n, t in passages().items():
        w = words(t)
        e = sum(not re.search('[][‹›]', x) for x in w)
        total, exact = total + len(w), exact + e
        print(f'{n}: {e} of {len(w)} words')
    print(f'all: {exact} of {total} words')
