"""Adapter for docs/_replay.py: key_sys2.tsv applied to transcription_img265.txt, against the cipher words of
reading_img265.tsv (holes 168 and 105 as #; "triupperne" as written). The groups do not mark word division, so words are
counted over the reading. An overbar doubles the letter, a ring gives å, a double tick ä/ö/y, a single tick on 119 ö
(reading.md section 1)."""
import os, re, csv

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key_sys2.tsv', 'transcription': 'transcription_img265.txt', 'reading': 'reading_img265.tsv'}
POLYPHONY = {}
MOD = {('a', '°'): 'å', ('a', '"'): 'ä', ('o', '"'): 'ö', ('o', "'"): 'ö', ('u', '"'): 'y'}


def _key():
    return {r['code']: r['plain'] for r in csv.DictReader(open(os.path.join(HERE, 'key_sys2.tsv'), encoding='utf-8'), delimiter='\t')}


def _val(k, g):
    b, mod = re.fullmatch(r'(\d+)(["°\'¯]?)', g).groups()
    if b not in k:
        return None
    p = k[b]
    return p * 2 if mod == '¯' else MOD.get((p, mod), p) if mod else p


def mechanical():
    k = _key(); out = []
    for line in open(os.path.join(HERE, 'transcription_img265.txt'), encoding='utf-8'):
        if re.match(r'R\d+:', line):
            label, groups = line.split(':', 1)
            out.append((label, [[(g, _val(k, g)) for g in groups.split()]]))
    return out


def reading():
    runs = {}
    for r in csv.DictReader(open(os.path.join(HERE, 'reading_img265.tsv'), encoding='utf-8'), delimiter='\t'):
        runs.setdefault('R' + r['run'][1:], []).append('#' if r['status'] == 'HOLE' else r['decoded_from_key'])
    return {k: ' '.join(v) for k, v in runs.items()}
