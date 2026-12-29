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
    out = []
    for row in rows('transcription.txt'):
        label, text = row.split('\t')
        text = text.replace('Xzneqhujh', 'Xzneqhu jh').replace('mzxruh', 'mz xruh').replace('kl-lung', 'kllung')
        # Caluire / pr and ma / cher are printed as one group each; two words of the reading
        text = re.sub(r'\{[^}]*\}', '', text)          # printed in clear
        out.append((label, [[(c, key.get(c.lower(), c)) for c in w] for w in re.findall(r'[A-Za-z]+', text)]))
    return out


def reading():
    # {clear words} and (completions of cut words) are left out: they are not output of the key
    lines = [l for l in rows('reading.md') if not l.startswith('By ')]
    labels = [l.split('\t')[0] for l in rows('transcription.txt')]
    return {a: re.sub(r'\{[^}]*\}|\([^)]*\)', '', t.replace('œ', 'oe')) for a, t in zip(labels, lines)}
