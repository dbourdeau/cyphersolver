"""Adapter for docs/_replay.py: key.json on transcription.txt, word by word, against reading.md."""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def rows(name):
    return [l for l in (HERE / name).read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#']


def mechanical():
    key = json.loads((HERE / 'key.json').read_text(encoding='utf-8'))['map']
    label, text = rows('transcription.txt')[0].split('\t')
    text = text.replace('Xzneqhujh', 'Xzneqhu jh')      # Caluire and pr are printed as one group, two words of the reading
    return [(label, [[(c, key.get(c.lower(), c)) for c in w] for w in re.findall(r'[A-Za-z]+', text)])]


def reading():
    # {clear words} and (completions of cut words) are left out: they are not output of the key
    text = rows('reading.md')[-1].replace('œ', 'oe')
    return {rows('transcription.txt')[0].split('\t')[0]: re.sub(r'\{[^}]*\}|\([^)]*\)', '', text)}
