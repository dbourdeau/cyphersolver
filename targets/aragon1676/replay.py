"""Replay for docs/_replay.py: medellin_key.tsv over the twelve letters of 1675-1677 and f. 660r, against medellin_reading_4.md.

P. 0496 and papers 1-5 are not replayed here; medellin_count_3.py checks paper 5. Clear text is left out on both sides.
A hole { } is passed as the letters that the key gives at that place (medellin_words_4.tsv) with a w (not in the key), so that it counts as marked and the words beside it stay in step.
The words outside { } are the ones tested. medellin_count_4.py checks the same words with its own alignment.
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
    return [(('paper' if n == '6' else 'letter') + n, [[(s, v) for _, row in rows for s, v, _sure in row if s and v != '']]) for n, rows in dec.letters()]


def reading():
    holes = {}
    for l in (HERE / 'medellin_words_4.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        n, k, _ = l.split('\t')
        holes.setdefault(n, []).append(k.replace('?', '').replace('…', ''))
    out = {}
    for sec in (HERE / 'medellin_reading_4.md').read_text(encoding='utf-8').split('\n## ')[1:]:
        name = sec.split('.')[0]
        s = '\n'.join(l[1:] for l in sec.splitlines() if l.startswith('>'))
        s = re.sub(r'\*[^*]*\*', ' ', s).replace('V.E.', 'VE ')
        h = iter(holes[name.split(' ')[1]])
        out[name.replace(' ', '').lower()] = re.sub(r'\{[^}]*\}', lambda m: '[' + next(h) + 'w]', s)
    return out
