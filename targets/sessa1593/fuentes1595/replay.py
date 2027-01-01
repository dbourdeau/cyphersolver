"""Adapter for docs/_replay.py: key.tsv on transcription.txt, compared with the Spanish of reading.md. Reads data files only."""
import importlib.util, pathlib, re
H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('fuentes_decode', H / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    return [('letter', [[(t, None if '?' in t else D.value(t))] for _, ts in D.lines() for t in ts])]


def reading():
    t = (H / 'reading.md').read_text(encoding='utf-8').split('<!-- texto -->')[1].split('<!-- /texto -->')[0]
    return {'letter': re.sub(r'\*\[.*?\]\*', '', t).replace('ñ', 'nn')}
