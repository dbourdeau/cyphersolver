"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, compared with the words in cipher of reading.md."""
import re
from pathlib import Path
H = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    key = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
    word = []
    for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('#') or ': ' not in l: continue
        body = re.sub(r'\{[^}]*\}', ' ', l.split(': ', 1)[1])
        word += [(n.rstrip('?'), key.get(n.rstrip('?'))) for n in body.split() if n != '_']
    return [('text', [word])]


def reading():
    text = (H / 'reading.md').read_text(encoding='utf-8').split('-->', 1)[1]
    text = text.split('\n\n', 2)[2]          # leave out the line that explains the marks
    text = ' '.join(re.findall(r'⟦(.*?)⟧', text, re.S))
    text = re.sub(r'\[\d+\]', '[..]', text)  # an open code is an unread hole
    text = text.replace('Se[ ]gundo', 'S[e][g]undo')  # the number left out here is marked in the reading by [ ]
    return {'text': text}
