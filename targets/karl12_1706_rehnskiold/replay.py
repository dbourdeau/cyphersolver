"""Adapter for docs/_replay.py: key_karl12_rehnskiold_1703_1706.tsv applied to transcription_0325_0326.txt, against the
Swedish reading in reading.md (the block-quoted text from 'Wij låte' to 'Hufwudqwarteret'). Clear words are anchors."""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key_karl12_rehnskiold_1703_1706.tsv', 'transcription': 'transcription_0325_0326.txt',
           'reading': 'reading.md'}


def load_key():
    with open(os.path.join(HERE, SOURCES['key']), encoding='utf-8') as f:
        return {r['code'].strip(): ('' if r['value'] == 'NULL' else r['value'])
                for r in csv.DictReader(f, delimiter='\t')}


def mechanical():
    k = load_key()
    words = []
    for line in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf-8'):
        m = re.match(r'^P[123]-L\d+:\s*(.*)$', line.strip())
        if not m:
            continue
        for tok in m.group(1).split():
            if tok == '[1??]' or re.match(r'^\d{1,3}["^]?$', tok):
                words.append([(tok, k.get(tok))])
            elif tok not in ('[Dateline]:',):
                words.append([(None, tok)])
    return [('letter', words)]


def reading():
    text = []
    on = False
    for line in open(os.path.join(HERE, 'reading.md'), encoding='utf-8'):
        if not line.startswith('>'):
            continue
        s = line.lstrip('> ').strip()
        if s.startswith('Wij låte'):
            on = True
        if not on:
            continue
        s = s.replace('**', '')
        s = re.sub(r'\{126=[^}]*\}', '[...]', s)
        s = s.replace('{[1??]=s}', '[s]').replace('hon{t→o}m', 'hon[o]m')
        s = s.split('Hufwudqwarteret')[0] + ('Hufwudqwarteret' if 'Hufwudqwarteret' in s else '')
        text.append(s)
        if 'Hufwudqwarteret' in s:
            break
    return {'letter': ' '.join(text)}
