"""Key replay adapter (docs/_replay.py): key.tsv applied to cipher.txt against reading.md."""
import importlib.util, os, re
D = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('fermoy_decode', os.path.join(D, 'decode.py'))
dec = importlib.util.module_from_spec(_s); _s.loader.exec_module(dec)
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'cipher.txt', 'reading': 'reading.md'}


def mechanical():
    return [(l, [[(s, dec.value(s)) for s in w if s != '[..]'] for w in ws]) for l, ws in dec.lines()]


def reading():
    return {m[1]: m[2] for m in re.finditer(r'^(L\d)  (.*)$', open(os.path.join(D, 'reading.md'), encoding='utf-8').read(), re.M)}
