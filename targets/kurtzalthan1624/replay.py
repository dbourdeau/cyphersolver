"""Adapter for docs/_replay.py: contributor_jaeger/key_system2.tsv applied to transcription_x.txt, against reading_de.md.

The letters run on (no word division in the cipher), so words are counted over the reading. A transcriber's alternative
"a|b" takes the first; "?" is dropped. The word sign [NEU_CC] has no letter value (None); the abbreviation mark
[NEU_KUERZ] gives nothing. In the reading, "grosg." keeps the mark as punctuation and [?ihr May.] stands as a hole.
"""
import os, re, csv

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'contributor_jaeger/key_system2.tsv', 'transcription': 'transcription_x.txt', 'reading': 'reading_de.md'}
POLYPHONY = {}


def _key():
    key = {}
    with open(os.path.join(HERE, 'contributor_jaeger', 'key_system2.tsv'), encoding='utf8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            key[r['sign_id']] = r['value']
    key['[NEU_CC]'] = None
    key['[NEU_KUERZ]'] = ''
    return key


def mechanical():
    key = _key()
    out = []
    for line in open(os.path.join(HERE, 'transcription_x.txt'), encoding='utf8'):
        if line.startswith('#') or not line.strip():
            continue
        nr, chif = line.rstrip('\n').split('\t', 1)
        word = []
        for t in re.findall(r'\[[^\]]+\]\??(?:\|\S+)?|\S+', chif):
            if t == '/':
                continue
            s = t.split('|')[0].rstrip('?')
            word.append((s, key[s]))
        out.append((nr, [word]))
    return out


def reading():
    txt = open(os.path.join(HERE, 'reading_de.md'), encoding='utf8').read()
    res, cur = {}, None
    for l in txt.splitlines():
        if l.startswith('#') and not l.startswith('## '):
            continue
        m = re.match(r'## (\d+)', l)
        if m:
            cur = m.group(1); res[cur] = ''; continue
        if cur and l.strip():
            res[cur] += ' ' + l.replace('[?ihr May.]', ' # ').replace('wöllen', 'wollen')
    return res
