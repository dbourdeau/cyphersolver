"""Adapter for docs/_replay.py: does the key give the words that reading.md shows without brackets?

    python docs/_replay.py kaspij1920/more_2026-12 --check

docs/_replay.py folds text to ASCII, so each Cyrillic letter is sent as two Latin letters."""
import csv
import importlib.util
import pathlib
import re

D = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': '../key.tsv, ../key_additions.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md, alignment.tsv'}
C2L = {c: 'abcdef'[i % 6] + 'klmnop'[(i + i // 6) % 6] for i, c in enumerate('оеаинтсрвлкмдпуяыьгзбчхжшюцщфэъй')}


def decode():
    spec = importlib.util.spec_from_file_location('decode_kaspij_more', D / 'decode.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.segments()


def passages():
    out, name = {}, None
    for line in (D / 'reading.md').read_text(encoding='utf-8').splitlines():
        if line.startswith('### '):
            name = line[4:].strip()
        elif name and line.startswith('> '):
            out[name] = (out.get(name, '') + ' ' + line[2:]).strip()
    return {n: [w for w in (x.strip('.,:;') for x in t.split()) if w] for n, t in out.items()}


def rows():
    """alignment.tsv, checked: its spans cover the key output and its words are the words of reading.md. '-' is between words."""
    with (D / 'alignment.tsv').open(encoding='utf-8') as f:
        table = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    text, out = passages(), []
    for name, units in decode():
        mine, at = [r for r in table if r['passage'] == name], 0
        for r in mine:
            assert int(r['start']) == at <= int(r['end']), r
            at = int(r['end'])
            span = units[int(r['start']):at]
            assert r['key_output'] == ''.join(v for _, v in span), r
            if r['reading'] != '-':
                if '[' not in r['reading']:
                    assert r['key_output'] == r['reading'].lower(), r
                out.append((name, r['reading'], span))
        assert at == len(units), name
        assert [r['reading'] for r in mine if r['reading'] != '-'] == text[name], name
    return out


def mechanical():
    return [(f'{n} word {i}', [[(u, C2L.get(v)) for u, v in span]]) for i, (n, _, span) in enumerate(rows(), 1) if span]


def reading():
    out = {}
    for i, (name, word, span) in enumerate(rows(), 1):
        if span:
            hole = '…' in word or not any(c in C2L for c in word.lower())
            if any(v == '|' for _, v in span) and word[0] != '[':  # letters lost at an unpaired figure: a hole, not a corrected letter
                word = re.sub(r'\[[^]]*\]', '#', word)
            out[f'{name} word {i}'] = '#' * 2 * len(span) if hole else ''.join(c if c in '[]#' else C2L.get(c, '##') for c in word.lower())
    return out


if __name__ == '__main__':
    total = exact = 0
    for n, w in passages().items():
        e = sum('[' not in x for x in w)
        total, exact = total + len(w), exact + e
        print(f'{n}: {e} of {len(w)} words')
    print(f'all: {exact} of {total} words')
