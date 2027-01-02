"""Adapter for docs/_replay.py: key.json applied by check.py to transcription.txt, against reading.md; then the same for
the three notices of 1902 in supplement1902affine/, with the key file of that folder (the same table)."""
import importlib.util, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('check_' + HERE.name, HERE / 'check.py')
check = importlib.util.module_from_spec(_s)
_s.loader.exec_module(check)
SUB = HERE / 'supplement1902affine'
_s2 = importlib.util.spec_from_file_location('check_' + SUB.name, SUB / 'check.py')
check2 = importlib.util.module_from_spec(_s2)
_s2.loader.exec_module(check2)
assert all(check.K['map'][c] == p for c, p in check2.KEY['key'].items()), 'the two key files differ'
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': ['transcription.txt', 'supplement1902affine/transcription.txt'],
           'reading': ['reading.md', 'supplement1902affine/reading.md']}
clear = lambda t: re.sub(r'\{[^}]*\}', ' ', t)


def mechanical():                                  # a number that is still there after the key has no value
    return [(a, [[(c.lower(), None if c.isdigit() else c.lower()) for c in re.findall(r'\d+|[^\W\d_]', w)]
                 for w in clear(b).split() if re.search(r'[^\W_]', w)]) for a, b in check.run() + check2.run()]


def reading():                                     # (completions) carry no sign; [80] is an open number
    return {a: re.sub(r'\[\d+\]', '[..]', re.sub(r'\([^)]*\)', '', clear(b))) for a, b in [*check.readings().items(), *check2.rows('reading.md')]}
