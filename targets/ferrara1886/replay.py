"""Adapter for docs/_replay.py: key.json applied by check.py to transcription.txt, against reading.md."""
import importlib.util, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('check_' + HERE.name, HERE / 'check.py')
check = importlib.util.module_from_spec(_s)
_s.loader.exec_module(check)
DIVIDED = False                                    # some words run together in the print
POLYPHONY = check.K.get('polyphony', {})
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
clear = lambda t: re.sub(r'\{[^}]*\}', ' ', t)


def same(t):                                       # letters that share one sign with another letter
    for a, b in check.K.get('same_sign', {}).items():
        t = t.replace(a, b).replace(a.upper(), b.upper())
    return t


def mechanical():                                  # a number that is still there after the key has no value
    return [(a, [[(c.lower(), None if c.isdigit() else c.lower()) for c in re.findall(r'\d+|[^\W\d_]', w)]
                 for w in clear(b).split() if re.search(r'[^\W_]', w)]) for a, b in check.run()]


def reading():                                     # (completions) carry no sign; [80] is an open number
    return {a: re.sub(r'\[\d+\]', '[..]', re.sub(r'\([^)]*\)', '', clear(same(b)))) for a, b in check.readings().items()}
