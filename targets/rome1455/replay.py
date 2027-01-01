"""Adapter for docs/_replay.py, letter R5424 only (the four other letters are counted by count_words_strict.py): key_R5424.tsv applied by decode_R5424.py to transcription_R5424.txt, against the cipher words (bold) of reading_R5424.md."""
import importlib.util, re
from pathlib import Path
H = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_' + H.name, H / 'decode_R5424.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key_R5424.tsv', 'transcription': 'transcription_R5424.txt', 'reading': 'reading_R5424.md'}


def mechanical():
    return [(k, [w for a, w in P if a == 'word']) for k, P in D.run().items()]


def reading():
    out = {}
    for b in re.split(r'\n(?=## )', (H / 'reading_R5424.md').read_text(encoding='utf-8'))[1:]:
        k = re.search(r'<!-- (\S+) -->', b)[1]
        out[k] = re.sub(r'\[[^\]]*\?\]', ' [..] ', ' '.join(re.findall(r'\*\*(.+?)\*\*', b, re.S)))   # [...?] = a hole
    return out
