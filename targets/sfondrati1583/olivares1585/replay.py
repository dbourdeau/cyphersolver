"""Replay for docs/_replay.py: key.tsv over the five transcriptions, against the words of the readings (words_NNN.tsv, which decode.py count checks against
reading_NNN.md). A hole is passed as the letters that the key gives there and a w, so that it counts as marked and the words beside it stay in step."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_' + HERE.name, HERE / 'decode.py')
dec = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dec)
DIVIDED = False
_all = {t for n in dec.LETTERS for _, b in dec.lines(f'transcription_{n}.txt') for t in b if not dec.clear(t)}
# base 16 = z or c (note in the published key; decrypt.py prints c). tu = mismo or misma.
POLYPHONY = {t: [dec.dec(t)[0].replace('c', 'z')] for t in sorted(_all) if t.startswith('16') and 'c' in dec.dec(t)[0]}
POLYPHONY.update({'tu': ['misma']})
SOURCES = {'key': 'key.tsv', 'transcription': ', '.join(f'transcription_{n}.txt' for n in dec.LETTERS),
           'reading': ', '.join(f'reading_{n}.md' for n in dec.LETTERS)}
NUMBERS = str.maketrans('0123456789', 'abcdefghkl')


def mechanical():
    out = []
    for n in dec.LETTERS:
        signs = [t for _, b in dec.lines(f'transcription_{n}.txt') for t in b if not dec.clear(t) and '°' not in t]
        out.append((n, [[(t, dec.dec(t)[0].translate(NUMBERS)) for t in signs]]))
    return out


def reading():
    out = {}
    for n in dec.LETTERS:
        ws = [l.split('\t') for l in (HERE / f'words_{n}.tsv').read_text(encoding='utf-8').splitlines()[1:]]
        out[n] = ' '.join(w.rstrip('!').replace('_', ' ').replace('ñ', 'nn').translate(NUMBERS) if c == 'sure'
                          else '[' + g.replace(' ', '').translate(NUMBERS) + 'w]' for _, w, _, g, _, c in ws)
    return out
