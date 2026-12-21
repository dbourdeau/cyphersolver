"""Adapter for docs/_replay.py: key_ct.tsv applied to transcription_c62r.txt, against reading_c62r.md.

The cipher runs on without word division, so words are counted over the reading. Clear words of the letter are
anchor text; struck-out runs ({x: ..}) are left out. Signs S and u (no value seen) are nulls; Y has no value.
"""
import os, re, csv
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key_ct.tsv', 'transcription': 'transcription_c62r.txt', 'reading': 'reading_c62r.md'}
LABEL = 'c62r'


def _key():
    k = {}
    for ln in open(os.path.join(HERE, 'key_ct.tsv'), encoding='utf8'):
        if ln.startswith('#') or ln.startswith('sign\t'):
            continue
        p = ln.rstrip('\n').split('\t')
        k[p[0]] = p[1]
    return k


def mechanical():
    k = _key(); word = []
    for ln in open(os.path.join(HERE, 'transcription_c62r.txt'), encoding='utf8'):
        if ln.startswith('#'):
            continue
        b = re.sub(r'\{x:[^}]*\}', '', ln.split(' ', 1)[1].strip())
        for part in re.split(r'(\[[^\]]*\])', b):
            if part.startswith('['):
                word.append((None, part[1:-1])); continue
            for c in part:
                if c == ' ':
                    continue
                v = k.get(c)
                if v == '-':
                    continue
                word.append((c, None if v in (None, '?') else v))
    return [(LABEL, [word])]


def reading():
    txt = open(os.path.join(HERE, 'reading_c62r.md'), encoding='utf8').read().split('## Reading', 1)[1].split('## Notes')[0]
    txt = re.sub(r'(?m)^L\d\d ', '', txt)
    txt = re.sub(r'\*([^*]*)\*', lambda m: ' ' + re.sub(r'[^a-zA-Z ]', ' ', m.group(1)) + ' ', txt)
    txt = txt.replace('[..]', ' # ')
    return {LABEL: txt}
