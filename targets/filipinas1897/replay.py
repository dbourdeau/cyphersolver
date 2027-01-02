"""Adapter for docs/_replay.py: the two number tables and the headings applied to transcription.txt, against the cipher
passages of reading.md. The cipher runs on without word division, so words are counted over the reading."""
import re
import sys
import pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import importlib.util
H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_' + H.name, H / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)

DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    T = D.tables()
    return [(i, [[(g.rstrip('?'), D.value(T, t, s, g)) for g in r] for r in D.runs(b)]) for i, k, t, s, b in D.telegrams()]


def reading():
    out = {}
    for b in re.split(r'^## ', (H / 'reading.md').read_text(encoding='utf8'), flags=re.M)[1:]:
        out[b.split(' ', 1)[0]] = ' '.join(re.findall('⟦([^⟧]*)⟧', b))
    return out
