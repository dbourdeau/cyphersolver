"""Adapter for docs/_replay.py: key.tsv applied to the six transcriptions of July 1676, against the
readings. Same method as targets/fersen1677/replay.py (Kvant's letter key).

Two-digit groups are letters or nulls, three-digit groups nomenclator words (key.tsv). Clear passages of the letter
([PLAIN: ...] in the transcription, ⟨...⟩ in the reading) are left out on both sides. Nulls
mark most word ends but not all, so words are counted over the reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_<doc>.txt', 'reading': 'reading_<doc>.txt'}
POLYPHONY = {}
DOCS = ('0710', '0711', '0711dup', '0713', '0717', '0719', '1676ps')


def _key():
    K = {}
    for l in open(os.path.join(HERE, 'key.tsv'), encoding='utf8'):
        if l.startswith('#'):
            continue
        c, v, kind = l.rstrip('\n').split('\t')[:3]
        K[c] = None if kind == 'null' else v
    return K


def mechanical():
    K = _key()
    out = []
    for d in DOCS:
        word = []
        for line in open(os.path.join(HERE, f'transcription_{d}.txt'), encoding='utf8'):
            if line.startswith('#'):
                continue
            body = line.rstrip('\n').split('\t', 1)[1].strip('`')
            for part in re.split(r'(\[PLAIN:[^\]]*\])', body):
                if part.startswith('[PLAIN:'):
                    continue                      # clear text: left out on both sides
                for t in part.split():
                    t = t.lstrip('?')                 # ?46 = figure partly lost
                    if t.isdigit():
                        v = K.get(str(int(t)), None)
                        if v is None and str(int(t)) in K:      # a null reads as nothing
                            continue
                        word.append((t, v))
        out.append((d, [word]))
    return out


def reading():
    res = {}
    for d in DOCS:
        txt = open(os.path.join(HERE, f'reading_{d}.txt'), encoding='utf8').read()
        txt = '\n'.join(l for l in txt.splitlines() if not l.startswith('#') and not l.startswith('<!--'))
        txt = re.sub(r'⟨[^⟩]*⟩', ' ', txt)               # clear text: left out on both sides
        txt = re.sub(r'\[(?:\d+|\.\.\.(?: \d+)?)\]', ' [..] ', txt)   # unread code, lost words
        txt = re.sub(r'\[\?([^\]]*)\]', lambda m: '[' + m.group(1) + ']', txt)
        res[d] = txt
    return res
