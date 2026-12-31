"""Adapter for docs/_replay.py: key.json applied by check.py to transcription.txt, against reading.md."""
import importlib.util, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('check_' + HERE.name, HERE / 'check.py')
check = importlib.util.module_from_spec(_s)
_s.loader.exec_module(check)
DIVIDED = True                                    # kept
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
clear = lambda t: re.sub(r'\{[^}]*\}', ' ', t)


def mechanical():
    return [(a, [[x for t, v in check.units(q) for x in ([(t, None)] if v is None else [(t, c) for c in v])]
                 for q in check.words(b)]) for a, b in check.rows('transcription.txt')]


def reading():
    return {a: clear(b) for a, b in check.readings().items()}
