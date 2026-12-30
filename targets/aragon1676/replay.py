"""Replay for docs/_replay.py: medellin_key.tsv over the twelve letters of 1675-1677, against medellin_reading_4.md.

P. 0496 and papers 1-6 are not replayed here; medellin_count_3.py checks papers 5 and 6. Clear text is left out on both sides.
"""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('medellin_decode_4', HERE / 'medellin_decode_4.py')
dec = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dec)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'medellin_key.tsv', 'transcription': 'medellin_transcription_4.txt', 'reading': 'medellin_reading_4.md'}


def mechanical():
    return [('letter' + n, [[(s, v) for _, row in rows for s, v, _sure in row if s and v != '']]) for n, rows in dec.letters()]


def reading():
    out = {}
    for sec in (HERE / 'medellin_reading_4.md').read_text(encoding='utf-8').split('\n## Letter ')[1:]:
        s = '\n'.join(l[1:] for l in sec.splitlines() if l.startswith('>'))
        s = re.sub(r'\*[^*]*\*', ' ', s).replace('V.E.', 'VE ')
        out['letter' + sec.split('.')[0]] = s.replace('{', '[').replace('}', ']')
    return out
