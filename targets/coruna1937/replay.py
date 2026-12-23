"""Replay adapter for docs/_replay.py: key.tsv applied to transcription.txt number by number, compared with reading.md.

Number sent = base + (place of the letter in the key word - 1), counted round from 96 to 10. The key word has 7 letters; the first number has place 7 (the clerk numbers from the second)."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
PERIOD, START = 7, 6


def key():
    k = {}
    for r in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        c = r.split('\t'); k.update({int(b): c[1] for b in (c[2], c[4], c[6])})
    return k


def items():
    """('clear', word) or ('cipher', number, place 0-6), in order."""
    t = ' '.join(l for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l[0] != '#').replace('?', '')
    i = START
    for part in re.split(r'(\{.*?\})', t):
        if part.startswith('{'):
            for w in part.strip('{}').split(): yield 'clear', w, None
        else:
            d = part.replace(' ', '')
            for j in range(0, len(d), 2): yield 'cipher', int(d[j:j + 2]), i % PERIOD; i += 1


def value(n, p, k):
    return k[(n - 10 - p) % 87 + 10]


def mechanical():
    k = key(); out = []; run = []
    for kind, a, p in items():
        if kind == 'clear':
            if run: out.append(run); run = []
            if re.search('[A-Z]', a): out.append([(None, a)])
        else: run.append((f'{a:02d}@{p + 1}', value(a, p, k)))
    return [('text', out + ([run] if run else []))]


def reading():
    return {'text': (HERE / 'reading.md').read_text(encoding='utf-8').split('## Text\n')[1]}
