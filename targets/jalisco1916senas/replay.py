"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, against reading.md (accents and capitals are not in the cipher)."""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    k = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf8').splitlines()[1:])
    words = [l.split() for l in (H / 'transcription.txt').read_text(encoding='utf8').splitlines() if re.match(r'\d\d ', l)]
    return [('m1', [[(g, k.get(g)) for g in w] for w in words])]


def reading():
    s = (H / 'reading.md').read_text(encoding='utf8').split('\n\n', 2)[2]
    return {'m1': ' '.join(re.findall('\u27e6([^\u27e7]*)\u27e7', s))}
