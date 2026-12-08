"""Adapter for docs/_replay.py: contributor_vandergalien/key_final.json applied to transcription.txt, against reading_la.md.

The cipher runs on without word division, so words are counted over the reading. Clear Latin in {braces} is passed
through as anchor text and is not counted. Codes with no value (106, 109, 111) have value None.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, 'contributor_vandergalien')
DIVIDED = False
SOURCES = {'key': 'contributor_vandergalien/key_final.json', 'transcription': 'contributor_vandergalien/transcription.txt',
           'reading': 'contributor_vandergalien/reading_la.md'}
POLYPHONY = {}
LABEL = 'f62'


def mechanical():
    key = json.load(open(os.path.join(D, 'key_final.json'), encoding='utf8'))['codes']
    word = []
    for line in open(os.path.join(D, 'transcription.txt'), encoding='utf8'):
        if line.startswith('#'):
            continue
        line = line.strip()
        for part in re.split(r'(\{[^}]*\})', line):
            if part.startswith('{'):
                word.append((None, part[1:-1]))
            else:
                for t in part.split():
                    if t.isdigit():
                        word.append((t, (key.get(t) or {}).get('value')))
    return [(LABEL, [word])]


def reading():
    txt = open(os.path.join(D, 'reading_la.md'), encoding='utf8').read()
    body = [l for l in txt.splitlines() if l.strip() and not l.startswith('#')]
    text = ' '.join(body)
    # the three open codes (106, 109, 111) have no value in the key; the reading's [?Cosaci], [?Moschis], [?Poloni] are
    # proposals from context, so for the replay they stand as unread holes
    text = re.sub(r'\[\?(Cosaci|Moschis|Poloni)\]', ' # ', text)
    return {LABEL: text}
