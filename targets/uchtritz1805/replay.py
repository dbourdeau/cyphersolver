"""Adapter for docs/_replay.py: key.tsv applied to the tokenized runs of transcription.txt, against the cipher words of
reading.tsv (holes 77 and 68 as #). The digit runs do not mark word division, so words are counted over the reading.
The single digit 8 is a null and is left out; codes 77 and 68 have no value in key.tsv."""
import os, csv

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.tsv'}
POLYPHONY = {}


def _key():
    return {r['code']: r['plain'] for r in csv.DictReader(open(os.path.join(HERE, 'key.tsv'), encoding='utf-8'), delimiter='\t')
            if r['category'] in ('letter', 'vowel_homophone')}


def mechanical():
    k = _key(); out = []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if line.startswith('RUN') and not line.startswith('RUN1_RAW') and '_RAW' not in line:
            label, groups = line.split(':', 1)
            out.append((label, [[(g, k.get(g)) for g in groups.split() if g != '8']]))
    return out


def reading():
    runs = {}
    for r in csv.DictReader(open(os.path.join(HERE, 'reading.tsv'), encoding='utf-8'), delimiter='\t'):
        runs.setdefault(r['run'], []).append('#' if r['status'] == 'HOLE' else r['reading'])
    return {k: ' '.join(v) for k, v in runs.items()}
