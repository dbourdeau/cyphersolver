"""Adapter for docs/_replay.py: contributor_vandergalien/key.json applied to transcription.txt, against the cipher
passage of reading_es.md (the bold text).

The cipher does not mark word division, so words are counted over the reading. Clear prose in {braces} is left out:
the comparison runs over the nine cipher lines only (4136.1-9). Signs whose key value is empty (the opening mark C+
and the closing o-) are nulls and are left out. The reading writes the honorific as the abbreviation V.Em.a, which the
key spells out (H_ = Vuestra Eminencia); the abbreviation is expanded here before comparison.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, 'contributor_vandergalien')
DIVIDED = False
SOURCES = {'key': 'contributor_vandergalien/key.json', 'transcription': 'contributor_vandergalien/transcription.txt',
           'reading': 'contributor_vandergalien/reading_es.md'}
POLYPHONY = {}
LABEL = '4136'


def mechanical():
    key = {s['code']: s.get('value') for s in json.load(open(os.path.join(D, 'key.json'), encoding='utf8'))['signs']}
    word = []
    for line in open(os.path.join(D, 'transcription.txt'), encoding='utf8'):
        if line.startswith('#') or not line.strip():
            continue
        lab, rest = line.rstrip('\n').split(' ', 1)
        if not lab.startswith('4136.'):
            continue
        rest = re.sub(r'\{[^}]*\}', ' ', rest)
        for t in rest.split():
            v = key.get(t)
            if v == '':
                continue
            word.append((t, v))
    return [(LABEL, [word])]


def reading():
    txt = open(os.path.join(D, 'reading_es.md'), encoding='utf8').read()
    body = ' '.join(re.findall(r'\*\*(.+?)\*\*', txt, re.S)[1:])
    body = body.replace('V.Em.a', 'Vuestra Eminencia')
    return {LABEL: body}
