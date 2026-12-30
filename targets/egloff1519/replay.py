"""Adapter for docs/_replay.py: München, BSB, Cgm 4200, f. 23r (Jacob Egloff calligraphic cipher)."""
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {'i': ['i', 'j']}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.txt',
    'reading': 'reading.md',
}

_spec = importlib.util.spec_from_file_location('egloff1519_decode', HERE / 'decode.py')
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    T = _d.texts('transcription.txt', '@ ')
    out = []
    for k, lines in T.items():
        words = []
        for line in lines:
            for grp in line.split(' / '):
                toks = grp.split()
                if not toks:
                    continue
                words.append([(t, _d.KEY.get(t, '?')) for t in toks])
        out.append((k, words))
    return out


def reading():
    R = _d.texts('reading.md', '## ')
    return {k: ' '.join(v) for k, v in R.items()}
