"""Adapter for docs/_replay.py: the contributor's alphabet B (vandergalien/key.json plus key_extensions.tsv) applied to
vandergalien/transcription.txt (the last five letters of row 3 and rows 4-6 of frame 5), against vandergalien/reading_es.md.

A letter-for-letter substitution written without word division, so words are counted over the reading.
"""
import os, json, csv

HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(HERE, 'vandergalien')
DIVIDED = False
SOURCES = {'key': 'vandergalien/key.json + vandergalien/key_extensions.tsv',
           'transcription': 'vandergalien/transcription.txt', 'reading': 'vandergalien/reading_es.md'}
POLYPHONY = {}


def _key():
    k = json.load(open(os.path.join(V, 'key.json'), encoding='utf8'))['key']
    K = {s: (v['primary'] if isinstance(v, dict) else v) for s, v in k.items()}
    for r in csv.DictReader(open(os.path.join(V, 'key_extensions.tsv'), encoding='utf8'), delimiter='\t'):
        if r.get('sign', '').startswith('B:') and r.get('value'):
            K[r['sign']] = r['value']
    return K


def mechanical():
    K = _key()
    words = []
    for line in open(os.path.join(V, 'transcription.txt'), encoding='utf8'):
        if line.startswith('#') or '\t' not in line:
            continue
        for t in line.rstrip('\n').split('\t')[1].split():
            words.append([(t, K.get(t))])
    return [('fr5', words)]


def reading():
    txt = open(os.path.join(V, 'reading_es.md'), encoding='utf8').read()
    body = txt.split('## Reading', 1)[1]
    body = body.replace('[?', '[')
    return {'fr5': body}
