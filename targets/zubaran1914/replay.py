"""Input for docs/_replay.py. One line per sheet; the reading is reading.txt."""
import pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import importlib.util
_s = importlib.util.spec_from_file_location('zubaran1914_decode', HERE / 'decode.py')
dec = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dec)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.txt'}


def mechanical():
    return [(k, [dec.cipher(k, t)]) for k, t in dec.lines('transcription.txt').items()]


def reading():
    out = {}
    for k, t in dec.lines('reading.txt').items():
        words = dec.capital(t)
        # a cipher letter left out: the letter before it is marked, so that the gap counts as marked
        out[k] = ' '.join(re.sub(r'\]\[\+\]', ']', re.sub(r'([A-Z])\[\+\]', r'[\1]', w)) for w in words).lower()
    return out
