"""Key replay for docs/_replay.py: key.tsv applied to transcription.txt, compared with decryption.txt (base forms).

Groups that read as they stand carry a value. 24 of the 25 holes (changed number, guess, no value, [797] and 139.[28])
have none here and stand as open places in the reading, so the replay cannot hide them.
The 25th, [1225] in line 8, has the value "me" in the key; the reading leaves it open there (sense: "my"), so it shows as unread.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'decryption.txt'}
CODE = re.compile(r'(?:[\d?]+\.)?\[[\d?]+\][-=]?$')


def _lines(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return [l.rstrip('\n') for l in f if l.strip() and not l.startswith('#')]


def _key():
    return {r[0]: (r[2] if r[3] == 'read' else None) for r in (l.split('\t') for l in _lines('key.tsv')[1:])}


def mechanical():
    key, out = _key(), []
    for line in _lines('transcription.txt'):
        label, *toks = line.split()
        out.append((label, [[(t, key[t])] if CODE.match(t) else [(None, t)] for t in toks]))
    return out


def reading():
    out = {}
    for line in _lines('decryption.txt'):
        label, text = line.split(' ', 1)
        out[label] = re.sub(r'\{[^}]*\}|\[\?[^\]]*\]', '[...]', text)
    return out
