"""Adapter for docs/_replay.py: the block order of key.json on transcription.txt, against reading.md."""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def rows(name):
    return [l for l in (HERE / name).read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#']


def mechanical():
    order = json.loads((HERE / 'key.json').read_text(encoding='utf-8'))['order']
    label, t = rows('transcription.txt')[0].split('\t')
    return [(label, [[(t[r + c], t[r + c])] for r in range(0, len(t), len(order)) for c in order])]


def reading():
    # {clear words} and (completions of cut words) are left out: they are not output of the key
    text = rows('reading.md')[-1].replace('œ', 'oe')
    return {rows('transcription.txt')[0].split('\t')[0]: re.sub(r'\{[^}]*\}|\([^)]*\)', '', text)}
