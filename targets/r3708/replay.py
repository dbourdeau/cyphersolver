"""Adapter for docs/_replay.py: decode.py's key applied to ciphertext.txt and ciphertext_f139.txt, against the
letters column of reading.tsv and reading_f139.tsv, run by run.

The decode rule is decode.py's: the signs are polyphonic and the key gives each sign a set of candidate letters
(KEY, plus the values this letter added, ADDED); the first candidate is the value here and the others are declared as
polyphony. 'S^t' (Saint, written in clear) is left out on both sides, as decode.py does. The signs decode.py reads
from context only (CONTEXT: '+' and '1o'; CONTEXT_PAIRS: the pair '2 t' read 'et' in R08) have no key value. An
underlined code number <n> inside a run has no value (the reading's letters column leaves it out). The runs are names
and phrases with no word division, so words are counted over the reading (the letters column, where a space is only
sometimes written). In the letters column [x] marks letters the reading gives where the key gives other letters or none.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode  # noqa: E402

DIVIDED = False
SOURCES = {'key': 'decode.py (KEY, ADDED; from targets/nevers1588/key.md)',
           'transcription': 'ciphertext.txt, ciphertext_f139.txt',
           'reading': 'reading.tsv, reading_f139.tsv (letters column)'}


def _cands(s):
    c = decode.KEY.get(s, '') + ''.join(x for x in decode.ADDED.get(s, '') if x not in decode.KEY.get(s, ''))
    return c


POLYPHONY = {s: list(_cands(s)[1:]) for s in set(decode.KEY) | set(decode.ADDED) if len(_cands(s)) > 1}


def mechanical():
    out = []
    for part in ('', 'f139'):
        ct, _ = decode.runs(part)
        for rid, signs in ct.items():
            word, i = [], 0
            for s in signs:
                if s.startswith('<'):
                    word.append((s, None)); continue
                ctx = s in decode.CONTEXT or (rid, i) in decode.CONTEXT_PAIRS
                i += 1
                c = _cands(s)
                word.append((s, None if ctx or not c else c[0]))
            out.append((rid, [word]))
    return out


def reading():
    out = {}
    for part in ('', 'f139'):
        _, rd = decode.runs(part)
        for rid, (letters, _) in rd.items():
            out[rid] = letters
    return out
