"""Adapter for docs/_replay.py: key_full.tsv applied by decode.py to transcription_full.txt, against the cipher words (bold) of reading_full.md."""
import importlib.util, re
from pathlib import Path
H = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_' + H.name, H / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key_full.tsv', 'transcription': 'transcription_full.txt', 'reading': 'reading_full.md'}


def mechanical():
    return [(k, [w for a, w in P if a == 'word']) for k, P in D.run().items()]


def reading():
    out = {}
    for b in re.split(r'\n(?=## )', (H / 'reading_full.md').read_text(encoding='utf-8'))[1:]:
        k = re.search(r'<!-- (\S+) -->', b)[1]
        out[k] = re.sub(r'\[[^\]]*\?\]', ' [..] ', ' '.join(re.findall(r'\*\*(.+?)\*\*', b, re.S)))   # [...?] = a hole
    return out
