"""Adapter for docs/_replay.py. One unit per sign; words that are not counted as read stand in [ ] and are passed as holes.
A word of the code's Dutch list stands in the reading as the French word it means (french.tsv)."""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as D
sys.path.remove(str(HERE))

DIVIDED = True
POLYPHONY = {}
FILES = list(D.LETTERS)
SOURCES = {'key': ['key.tsv', 'french.tsv'], 'transcription': [f'{x}/transcription.txt' for x in FILES], 'reading': [f'{x}/reading.md' for x in FILES]}


def mechanical():
    french = {r['dutch']: r['french'] for r in D.table('french.tsv')}
    res = []
    for k in FILES:
        key, out = D.load_key(D.LETTERS[k]), []
        for row, _, sg, _ in D.words(k):
            if row is None:
                continue
            if row['status'] != 'read':
                out.append([(s, None) for s in sg][:1])
                continue
            unit, seen = [], ''
            for s in sg:
                v = key[s]
                v = v if D.spelled(s, v) == v else french.get(v, v)
                # the list has "l'Empire", "la Silesie": an article already spelled before it is not written twice
                if seen and re.match(r"l'", v) and seen.endswith('l'):
                    v = v[2:]
                if v:
                    unit.append((s, v))
                seen += v
            if unit:
                out.append(unit)
        res.append((f'gebler-{k}', out))
    return res


def reading():
    res = {}
    for k in FILES:
        text = ' '.join(re.findall(r'⟦(.*?)⟧', (HERE / k / 'reading.md').read_text(encoding='utf-8'), flags=re.S))
        res[f'gebler-{k}'] = re.sub(r'\[[^\]]*\]', '[...]', text)
    return res
