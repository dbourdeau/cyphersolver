"""Adapter for docs/_replay.py: key.tsv applied to transcription_5519/5517/5518.txt, against reading_*.txt.

Numbers 6-179 are letters or letter groups (key.tsv). Clear passages ([PLAIN: ...] in the transcription, ⟨...⟩ in the
reading) are left out; codes 189 and 207 and the figure 2000 have no key value. No word division.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_5519.txt, transcription_5517.txt, transcription_5518.txt, '
                                               'transcription_16780708.txt, transcription_16780710.txt, transcription_16780717.txt, transcription_16780812.txt, transcription_16780814.txt, transcription_16780821.txt',
           'reading': 'reading_5519.txt, reading_5517.txt, reading_5518.txt, '
                      'reading_16780708.txt, reading_16780710.txt, reading_16780717.txt, reading_16780812.txt, reading_16780814.txt, reading_16780821.txt'}
DOCS = ('5519', '5517', '5518', '16780708', '16780710', '16780717', '16780812', '16780814', '16780821')


def _key():
    K = {}
    for l in open(os.path.join(HERE, 'key.tsv'), encoding='utf8'):
        if l.startswith('#'):
            continue
        c, v, kind, _ = l.rstrip('\n').split('\t')
        K[c] = v
    return K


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
                word.append((t, K.get(t)))
        out.append((d, [word]))
    return out


def reading():
    res = {}
    for d in DOCS:
        txt = open(os.path.join(HERE, f'reading_{d}.txt'), encoding='utf8').read()
        txt = '\n'.join(l for l in txt.splitlines() if not l.startswith('#') and not l.startswith('<!--'))
        txt = re.sub(r'⟨[^⟩]*⟩', ' ', txt)
        txt = re.sub(r'\[\?([^\]]*)\]', lambda m: '[' + m.group(1) + ']', txt)
        res[d] = txt
    return res
