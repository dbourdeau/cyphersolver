"""Adapter for docs/_replay.py: key.tsv on the letter, compared with words.txt (words in clear are left out on both sides)."""
import importlib.util, pathlib
H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('colonna_decode', H / 'scripts' / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'words.txt'}


def mechanical():
    return [('letter', [[(s, v.replace(' ', ''))] for _, row in D.lines() for s, v, k, _ in row if k in ('sign', 'code word')])]


def reading():
    t = (H / 'words.txt').read_text(encoding='utf-8').splitlines()
    return {'letter': ' '.join(l.split(' ', 1)[1] for l in t if l and l[0] != '#')}
