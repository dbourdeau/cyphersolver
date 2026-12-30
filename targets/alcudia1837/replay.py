"""Replay for docs/_replay.py: the two keywords over letters_transcription.tsv, against letters_reading.md (six letters).
A hole [ ] is passed as the letters that the key gives at that place (letters_words.tsv) with a w, which is not in the alphabet, so that it
counts as marked and the words beside it stay in step. A word the writer left out [+ ] has no signs and is skipped.
letters_count.py checks the same words with its own alignment. The triplicate of no. 728 has no separate reading and is not replayed."""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('alcudia_letters_decode', HERE / 'letters_decode.py')
dec = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dec)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'letters_decode.py', 'transcription': 'letters_transcription.tsv', 'reading': 'letters_reading.md'}


def mechanical():
    out = []
    for n, ls in dec.letters().items():
        if n == '728t':
            continue
        kw = dec.KEYWORD.get(n, 'amabilisimo')
        out.append((n, [[(f'{s}/{kw[:1]}{dec.A[(dec.A.index(s) - dec.A.index(v)) % 25]}', v) for _, _, l in ls for s, v, _x in l if v not in '+?']]))
    return out


def reading():
    out = {}
    rows = [l.split('\t') for l in (HERE / 'letters_words.tsv').read_text(encoding='utf8').splitlines()[1:]]
    for n, k, w, s in rows:
        if s == '+':
            continue
        out.setdefault(n, []).append(w if s == '=' else '[' + k.replace('+', '') + 'w]')
    return {n: ' '.join(ws) for n, ws in out.items()}
