"""Adapter for docs/_replay.py: key.tsv applied to the groups of decryption.tsv (the division of transcription.txt by
the prefix rule), against the cipher words (bold) of reading_it.md. The cipher has no word division, so words are
counted over the words of the reading. Tears, unread groups and the barred code are units without a value."""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading_it.md'}


def _rows(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t'))


def mechanical():
    key = {r['figures']: r['value'] for r in _rows('key.tsv') if r['grade'] in ('A', 'B', 'C')}
    words = [[(g, key.get(g))] for r in _rows('decryption.tsv') for g in r['groups'].split()]
    return [('2335', words)]


def reading():
    text = open(os.path.join(HERE, 'reading_it.md'), encoding='utf-8').read()
    body = text.split('## Reading', 1)[1]
    return {'2335': ' '.join(' '.join(re.findall(r'\*\*(.+?)\*\*', body, re.S)).split())}
