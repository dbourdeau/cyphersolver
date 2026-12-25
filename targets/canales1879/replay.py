"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, against reading.md. Clear words are anchors."""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def sections(name):
    for t in (H / name).read_text(encoding='utf8').split('\n## ')[1:]:
        head, body = t.split('\n', 1)
        yield head.split(':')[0], body


def mechanical():
    key = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf8').splitlines()[1:])
    out = []
    for label, body in sections('transcription.txt'):
        words = []
        for part in re.split(r'(\{[^}]*\})', re.sub(r'\[p\. \d+\]', ' ', body)):
            if part.startswith('{'):
                # p. 33 has a clear "á" inside the cipher word ron (76 77 á 74); the reading leaves it out
                words.append([(x, key.get(x)) for x in part[1:-1].split() if x.isdigit()])
            else:
                words += [[(None, w)] for w in part.split()]
        out.append((label, words))
    return out


def reading():
    return {label: re.sub(r'\(p\. \d+\)', ' ', body).replace('**', '').replace('[?]', ' # ')
            for label, body in sections('reading.md')}
