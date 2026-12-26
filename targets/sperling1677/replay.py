"""Adapter for docs/_replay.py: key.tsv applied to transcription_5665/5666/5704.txt, against reading_*.txt.

Numbers 27-131 are letters, 1 or a written I is och, 170-198 word codes, the rest nulls (key.tsv). Clear passages
([PLAIN: ...] in the transcription, ⟨...⟩ in the reading), stray clear letters (M, E, H) and the group the writer
struck through ([STRUCK: n]) are left out. The key's u stands for u, v and w (declared polyphony). No word division.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_5665.txt, transcription_5666.txt, transcription_5704.txt, transcription_16770822.txt',
           'reading': 'reading_5665.txt, reading_5666.txt, reading_5704.txt, reading_16770822.txt'}
DOCS = ('5665', '5666', '5704', '16770822')


def _key():
    K = {}
    for l in open(os.path.join(HERE, 'key.tsv'), encoding='utf8'):
        if l.startswith('#'):
            continue
        c, v, kind, _ = l.rstrip('\n').split('\t')
        K[c] = None if kind == 'null' else v
    return K


POLYPHONY = {c: ['w'] for c, v in _key().items() if v == 'u'}


def mechanical():
    K = _key()
    out = []
    for d in DOCS:
        word = []
        for line in open(os.path.join(HERE, f'transcription_{d}.txt'), encoding='utf8'):
            if line.startswith('#'):
                continue
            body = line.rstrip('\n').split('\t', 1)[1]
            body = re.sub(r'\[[A-Z]+:[^\]]*\]', ' ', body)
            for t in body.split():
                if t in ('M', 'E', 'H'):
                    continue
                if t in K:
                    if K[t] is None:
                        continue                  # a null reads as nothing
                    word.append((t, K[t]))
                else:
                    word.append((t, None))
        out.append((d, [word]))
    return out


def reading():
    res = {}
    for d in DOCS:
        txt = open(os.path.join(HERE, f'reading_{d}.txt'), encoding='utf8').read()
        txt = '\n'.join(l for l in txt.splitlines() if not l.startswith('#') and not l.startswith('<!--'))
        txt = re.sub(r'⟨[^⟩]*⟩', ' ', txt)
        txt = txt.replace('[underd]', ' ')        # 16770822: the sign E, not a number, glossed underd(ånig)
        txt = re.sub(r'\[\?([^\]]*)\]', lambda m: '[' + m.group(1) + ']', txt)
        res[d] = txt
    return res
