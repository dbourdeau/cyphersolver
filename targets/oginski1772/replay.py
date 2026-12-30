"""Replay for docs/_replay.py: key/key_v5.tsv over the two whole Polish letters No 5 and No 6 of 1772.

The clear passages (< > in the reading) are left out on both sides; nulls are left out. The French block s70R has its
own frozen decoder (plr/freeze/freeze6/dec.py) and is not replayed here.
"""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_letters', HERE / 'code/decode_letters.py')
dl = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dl)
DIVIDED = False
POLYPHONY = {'407': ['się']}
SOURCES = {'key': 'key/key_v5.tsv', 'transcription': 'transcription/TX_no*.txt', 'reading': 'reading/reading_no*.txt'}


def flat(s):
    return s.replace('ł', 'l').replace('Ł', 'L')


def mechanical():
    return [(l, [[(g, None if v is None else flat(v)) for _, _, row in dl.decode(l) for g, v in row if g and v != '']]) for l in dl.LETTERS]


def reading():
    out = {}
    for l in dl.LETTERS:
        s = (HERE / f'reading/reading_{l}.txt').read_text(encoding='utf-8').split('----', 1)[1]
        s = re.sub(r'<[^>]*>', ' ', s)
        s = flat(s).replace('{', '[').replace('}', ']')
        # a word with a supplied letter counts as marked as a whole
        out[l] = ' '.join('[' + re.sub(r'[\[\]]', '', w) + ']' if '[' in w and re.search(r'[A-Za-z]', w) else w for w in s.split())
    return out
