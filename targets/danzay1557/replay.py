"""Adapter for docs/_replay.py: contributor_vandergalien/key.json applied to transcription.txt, against reading_fr.md.

The cipher runs on without word division, so words are counted over the reading. Clear French in {braces} is passed
through as anchor text and is not counted; fillers (nulls, null-words, clear words used as fillers) carry no letters
and are left out. The reading's cipher passages are the bold stretches of reading_fr.md; its clear prose is kept as
anchor text. [?Il] (the sign gives "le") counts as an unread hole; [à], aiseem[e]nt and [e] are marked as in the file.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, 'contributor_vandergalien')
DIVIDED = False
SOURCES = {'key': 'contributor_vandergalien/key.json', 'transcription': 'contributor_vandergalien/transcription.txt',
           'reading': 'contributor_vandergalien/reading_fr.md'}
POLYPHONY = {}
LABEL = 'ff35r-36r'
NULL_KINDS = {'null', 'null-word', 'filler'}


def mechanical():
    signs = json.load(open(os.path.join(D, 'key.json'), encoding='utf8'))['signs']
    key = {s['code']: s for s in signs}
    word = []
    for line in open(os.path.join(D, 'transcription.txt'), encoding='utf8'):
        if line.startswith('#') or not line.strip():
            continue
        body = line.rstrip('\n').split(' ', 1)[1] if ' ' in line.strip() else ''
        for part in re.split(r'(\{[^}]*\})', body):
            if part.startswith('{'):
                word.append((None, part[1:-1]))
                continue
            for t in part.split():
                s = key.get(t)
                if s is None:
                    word.append((t, None))
                    continue
                kind = s.get('cls') or s.get('kind')
                if kind in NULL_KINDS or not s.get('value'):
                    continue
                word.append((t, s['value']))
    return [(LABEL, [word])]


def reading():
    txt = open(os.path.join(D, 'reading_fr.md'), encoding='utf8').read()
    body = [l for l in txt.splitlines() if l.strip() and not l.startswith('#') and not l.startswith('Read:')
            and not l.startswith('Adresse:')]
    text = ' '.join(body).replace('**', ' ')
    text = text.replace('[?Il]', ' # ')
    return {LABEL: text}
