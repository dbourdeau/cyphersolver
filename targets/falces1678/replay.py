"""Adapter for docs/_replay.py: key_v2.tsv on Don Juan Jose's letter of 23 October 1677, compared with its reading.
The six Vienna dispatches are decoded, not read, and have no reading to compare."""
import importlib.util, pathlib, re
_s = importlib.util.spec_from_file_location('falces_letter1677', pathlib.Path(__file__).resolve().parent / 'letter1677.py')
L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key_v2.tsv', 'transcription': 'texts/1677-10-23/cipher.txt', 'reading': 'texts/1677-10-23/reading.txt'}


def mechanical():
    out = []
    for _, ts in L.lines():
        for t in ts:
            if t[0] == '«': continue          # clear passages are left out on both sides
            v = L.value(t)
            if v != '': out.append([(t, v)])
    return [('1677-10-23', out)]


def reading():
    return {'1677-10-23': L.joined().replace('⟨?⟩', ' [..] ').replace('[... 2]', '[..] [..]')}
