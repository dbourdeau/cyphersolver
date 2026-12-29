"""Adapter for docs/_replay.py: key.json applied by check.py to transcription.txt, against reading.md."""
import importlib.util, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('check_' + HERE.name, HERE / 'check.py')
check = importlib.util.module_from_spec(_s)
_s.loader.exec_module(check)
DIVIDED = False
POLYPHONY = {'b': ['a'], 'f': ['e'], 'j': ['i'], 'p': ['o'], 'v': ['u']}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
clear = lambda t: re.sub(r'\{[^}]*\}|\([^)]*\)', ' ', t)


def mechanical():
    return [(a, [[(c.lower(), c.lower()) for c in w if c.isalnum()] for w in clear(b).split() if any(c.isalnum() for c in w)]) for a, b in check.run()]


def reading():
    # {clear words} and (completions of cut words) are left out: they are not output of the key
    return {a: clear(b).replace('œ', 'oe') for a, b in check.rows('reading.md') }
