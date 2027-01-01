"""Adapter for docs/_replay.py: key.tsv on transcription.txt, compared with the cipher passages (bold) of reading.md. Reads data files only."""
import importlib.util, pathlib, re
H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('champagney_decode', H / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
PASSAGE = {'138r.1': 1, '138r.2': 1, '138r.3': 1, '138r.4': 1, '138v.1': 2, '138v.2': 2, '138v.3': 2, '138v.4': 2}


def mechanical():
    out = {1: [], 2: [], 3: []}
    for n, ws in D.lines():
        out[PASSAGE.get(n, 3)] += [[(t, D.value(t)) for t in w] for w in ws]
    return [(f'passage {k}', v) for k, v in out.items()]


def reading():
    t = (H / 'reading.md').read_text(encoding='utf-8').split('\n## ')[1:]
    return {f'passage {k}': ' '.join(re.findall(r'\*\*(.*?)\*\*', s, re.S)) for k, s in enumerate(t, 1)}
