"""Adapter for docs/_replay.py: medieval next-consonant vowel rule (key.tsv) on transcription.txt."""
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {
    'b': ['a', 'b'],
    'f': ['e', 'f'],
    'k': ['i', 'k'],
    'p': ['o', 'p'],
    'x': ['u', 'x'],
}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.txt',
    'reading': 'reading.md',
}

_spec = importlib.util.spec_from_file_location('mainz1330_decode', HERE / 'decode.py')
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    T = _d.texts('transcription.txt', '@ ')
    out = []
    for k, lines in T.items():
        words = []
        for raw_w in ' '.join(lines).split():
            w = ''.join(ch for ch in raw_w if ch.isalpha())
            if not w:
                continue
            units = [(ch.lower(), _d.KEY.get(ch.lower(), ch.lower())) for ch in w]
            words.append(units)
        out.append((k, words))
    return out


def reading():
    R = _d.texts('reading.md', '## ')
    return {k: ' '.join(v) for k, v in R.items()}
