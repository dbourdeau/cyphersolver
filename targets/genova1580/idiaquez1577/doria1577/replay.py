"""Replay for docs/_replay.py: key.tsv over the three transcriptions, against the words of the readings (words_NNN.tsv, written by decode.py count, which
checks them against reading_NNN.md). A hole is passed as the letters that the key gives there and a w, so that it counts as marked and the words beside it
stay in step."""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_' + HERE.name, HERE / 'decode.py')
dec = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dec)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_137.txt, transcription_138.txt, transcription_139.txt',
           'reading': 'reading_137.md, reading_138.md, reading_139.md'}
NUMBERS = str.maketrans('0123456789', 'abcdefghkl')


def mechanical():
    out = []
    for n in dec.LETTERS:
        signs = [t for _, b in dec.lines(f'transcription_{n}.txt') for t in re.sub(r'\{[^}]*\}', '', b).split()]
        row = [(t, dec.dec(t)[0].translate(NUMBERS)) for t in signs]
        out.append((n, [[(t, None if v == '?' else v) for t, v in row if v]]))
    return out


def reading():
    out = {}
    for n in dec.LETTERS:
        ws = [l.split('\t') for l in (HERE / f'words_{n}.tsv').read_text(encoding='utf-8').splitlines()[1:]]
        out[n] = ' '.join('[…]' if c == 'not read' else w.translate(NUMBERS) if c.startswith('sure') else f'[{g}w]' for _, w, _, g, c in ws)
    return out
