"""Adapter for docs/_replay.py: key.tsv on transcription/, compared with the Spanish of reading/. Reads data files only."""
import importlib.util, pathlib, re
H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('mendoza78_decode', H / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', **{f'transcription {d}': f'transcription/{d}.txt' for d in sorted(set(D.DOCS.values()))}, **{f'reading {d}': f'reading/{d}.md' for d in sorted(set(D.DOCS.values()))}}
NAMES = {'R': '#######', 'W': '#######', 'M': '##########'}      # the queen, La Motte, Gravelines: holes


def mechanical():
    out = {d: [] for d in D.DOCS.values()}
    for n, r in D.rows('transcription'):
        for t in r.split():
            if t in D.CLEAR or D.value(t) == '': continue
            out[D.DOCS[n[:2]]].append([(t, NAMES.get(t, D.value(t)))])
    return list(out.items())


def reading():
    out = {}
    for d in sorted(set(D.DOCS.values())):
        b = (H / 'reading' / f'{d}.md').read_text(encoding='utf-8').split('punctuation are the reader\'s.', 1)[1]
        b = re.sub(r'\*.*?\*', '', b, flags=re.S)
        b = re.sub(r'\[(la reina|La Motte|Gravelinas)\]', lambda m: '[' + m[1].replace(' ', '') + ']', b)
        b = re.sub(r'[\w]*\[\w+\]\w*', lambda m: '[' + re.sub(r'[\[\]]', '', m[0]) + ']', b)   # a word with a bracket is a hole
        out[d] = b
    return out
