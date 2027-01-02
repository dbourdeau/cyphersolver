"""Adapter for docs/_replay.py. One unit per word; numbers without a settled value are open signs, and the bracketed words of the readings, which
come from the clear copies, are passed as holes. The replay shows that the readings follow from key.tsv. It is no test of the key, whose
values come mostly from the clear copies of these letters; for that see count.py.
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as D
sys.path.remove(str(HERE))

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': ['key.tsv'], 'transcription': [f'{x}/transcription.txt' for x in D.LETTERS], 'reading': [f'{x}/reading.md' for x in D.LETTERS]}
NAME = {'start': 's', '824^': 'a', "348'": 'b', "821'''": 'c', 'word list': ''}
# numbers that stand where the clear copy has nothing; the reading of 3 April leaves 177 out
SILENT = ('177',)


def mechanical():
    key, res = D.load_key(), []
    for letter in D.LETTERS:
        out = []
        for kind, _, w in D.words(letter):
            if kind == 'open' and w[0][2] not in SILENT:
                out.append([(w[0][2], None)])
            elif kind == 'word' and len(w) == 1:
                _, t, c = w[0]
                out += [[(f'{NAME[t]}{c}#{i}' if i else f'{NAME[t]}{c}', x)] for i, x in enumerate(re.sub(r':(?=\w)', ': ', key[t, c]).split())]
            elif kind == 'word':
                out.append([(f'{NAME[t]}{c}', key[t, c]) for _, t, c in w if key[t, c]])
        res.append((f'gronsveld-{letter}', out))
    return res


def reading():
    res = {}
    for letter in D.LETTERS:
        text = ' '.join(re.findall(r'⟦(.*?)⟧', (HERE / letter / 'reading.md').read_text(encoding='utf-8'), flags=re.S))
        res[f'gronsveld-{letter}'] = re.sub(r'\[[^\]]*\]', '[...]', text)
    return res
