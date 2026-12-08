"""Adapter for docs/_replay.py: contributor_jaeger/key.tsv applied to contributor_jaeger/transcription.txt, against
reading_it.md.

The letters run on and the cover words stand between them, so words are counted over the reading. A sign lost at the
torn edge or in the stain ([?] in the transcription) and the two code words with no value (Cesar, and the struck-through
mag) have value None. Nulls give the empty string. In the reading, text supplied from the clear-text slip <..> is
passed to the replay as a marked emendation [..]; the guesses [?denari], [?quel] and [?Regio] stand as holes.
"""
import os, re, csv

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, 'contributor_jaeger')
DIVIDED = False
SOURCES = {'key': 'contributor_jaeger/key.tsv', 'transcription': 'contributor_jaeger/transcription.txt',
           'reading': 'reading_it.md'}
POLYPHONY = {}
LABEL = 'fol452r'


def _key():
    key = {}
    with open(os.path.join(D, 'key.tsv'), encoding='utf8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            v = r['value']
            key[r['sign']] = '' if v == 'NULL' else (None if v == '?' else v)
    return key


def mechanical():
    key = _key()
    word = []
    for line in open(os.path.join(D, 'transcription.txt'), encoding='utf8'):
        if line.startswith('#') or not line.strip():
            continue
        for t in line.split('\t', 1)[1].split():
            if t == '[?]':
                word.append((t, None))
            else:
                if t not in key:
                    raise KeyError(t)
                word.append((t, key[t]))
    return [(LABEL, [word])]


def reading():
    txt = open(os.path.join(HERE, 'reading_it.md'), encoding='utf8').read()
    text = ' '.join(l for l in txt.splitlines() if l.strip() and not l.startswith('#'))
    text = re.sub(r'<([^>]*)>', r'[\1]', text)
    text = re.sub(r'\[\?(denari|Regio)\]', ' # ', text)
    text = text.replace('[?quel]li', '# li')
    # of<fe>riati: the aligner pairs the key's f with the slip's second f and calls the first unmarked; bracketing
    # the whole run keeps every supplied letter marked without changing what the key gives
    text = text.replace('of[fe]riati', 'o[ffe]riati')
    return {LABEL: text}
