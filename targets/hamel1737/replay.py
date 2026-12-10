"""Adapter for docs/_replay.py: David Oranchak's key (contributor_oranchak/key.txt) applied to transcription.txt, against
reading.txt.

The cipher runs on without word division, so words are counted over the reading. Clear French written in the letter
({...} in the transcription, ⟨...⟩ in the reading) is passed through as anchor text and not counted. Partly lost groups
(1_, ?0, 7_) carry no value; whole groups lost in a hole (#) are left out. Pencil glosses (<x>) are dropped.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'contributor_oranchak/key.txt', 'transcription': 'transcription.txt', 'reading': 'reading.txt'}
POLYPHONY = {}
LABEL = 'scan114'


def _key():
    k = {}
    for line in open(os.path.join(HERE, 'contributor_oranchak', 'key.txt'), encoding='utf8'):
        m = re.match(r'\s*(\d+) = ([a-z])\b', line)
        if m:
            k[m.group(1)] = m.group(2)
    return k


def mechanical():
    key = _key()
    word = []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf8'):
        if not re.match(r'[LR]\d\d ', line):
            continue
        body = re.sub(r'<[^>]*>', '', line[4:].strip())
        for part in re.split(r'(\{[^}]*\})', body):
            if part.startswith('{'):
                word.append((None, re.sub(r'[\[\]]', '', part[1:-1])))
                continue
            for t in part.split():
                if re.fullmatch(r'\d+\??', t):
                    u = t.rstrip('?')
                    word.append((u, key.get(u)))
                elif re.fullmatch(r'[\d?_]+', t) and t != '?':
                    word.append((t, None))          # partly lost group: no value
    return [(LABEL, [word])]


def reading():
    lines = open(os.path.join(HERE, 'reading.txt'), encoding='utf8').read().split('\n')
    txt = ' '.join(l for l in lines if not l.startswith(('#', '<!--')))
    # the cipher passage only: the clear text before "ne seroit" and after "chez nous." has no groups to align with
    txt = txt[txt.index('⟩ ne seroit') + 1:txt.index('chez nous.') + len('chez nous.')]
    txt = re.sub(r'⟨([^⟩]*)⟩', lambda m: ' ' + re.sub(r'[\[\]]', '', m.group(1)) + ' ', txt)
    return {LABEL: txt}
