"""Replay adapter for docs/_replay.py: telegram 331 in the Hong code book (one group = one character).

Each body group is one unit and one word (Chinese is written without word division, so words are counted over
groups). The reading is the Chinese text of reading.md, one character per group, holes […] as '#'.
"""
import os, re, csv
H = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _groups():
    lines = [l for l in open(os.path.join(H, 'transcription.txt'), encoding='utf8') if not l.startswith('#')]
    return re.findall(r'\b\d{4}\b', ''.join(lines))[9:]   # first 9: address and marker in public code


def mechanical():
    key = {r['code']: r for r in csv.DictReader(open(os.path.join(H, 'key.tsv'), encoding='utf8'), delimiter='\t')}
    words = []
    for g in _groups():
        r = key.get(g)
        v = r['reading'] if r and r['grade'] != 'U' else None
        words.append([(g, v)])
    return [('telegram 331', words)]


def reading():
    txt = open(os.path.join(H, 'reading.md'), encoding='utf8').read()
    line = next(l for l in txt.splitlines() if l.startswith('各國'))
    line = line.replace('[…]', '#').replace('{', '').replace('}', '')   # {x}: probable value, still the key's output
    chars = [c for c in line if c == '#' or '一' <= c <= '鿿']
    return {'telegram 331': ' '.join(chars)}
