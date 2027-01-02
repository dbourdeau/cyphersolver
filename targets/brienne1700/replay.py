"""Interface for docs/_replay.py: each cipher letter minus the key letter, against the French reading."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALPHA = 'abcdefghiklmnopqrstuxyz4'
SHIFTS = (12, 20, 5, 19)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _spans(name, section=None):
    text = open(os.path.join(HERE, name), encoding='utf-8').read()
    if section:
        text = text.split(section, 1)[1].split('\n## ', 1)[0]
    else:
        text = '\n'.join(l for l in text.split('\n') if not l.startswith('#'))
    return re.findall('⟦([^⟧]*)⟧', text)


def mechanical():
    out = []
    for n, s in enumerate(_spans('transcription.txt'), 1):
        letters = [c for c in s if c in ALPHA]
        out.append((f'piece {n:02d}', [[(c, ALPHA[((ALPHA.index(c) + 1 - SHIFTS[i % 4]) % 24) - 1]) for i, c in enumerate(letters)]]))
    return out


def reading():
    return {f'piece {n:02d}': s for n, s in enumerate(_spans('reading.md', '## French'), 1)}
