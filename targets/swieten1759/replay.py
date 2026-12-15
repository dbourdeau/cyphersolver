"""Adapter for docs/_replay.py: key.json applied to cipher/R956.txt, against the cipher passages of READING.md (R956).

The decode rule is dec.py's: one number group, one key.json value (every group of both letters has one). The figures run
on without word division, so words are counted over the reading. Run n of cipher/R956.txt (= runs.txt R956_n) against
the n-th passage in «…» of READING.md's R956 section; the clear text between the passages is left out on both sides.
In READING.md, [147 100 126 148], [290 313 316 313 373] and […] are unread groups (holes; a hole that names its groups
is given the length of their key output), (?) and (I) after a word grade it and are dropped, a note in ( ) is dropped,
and [x] is a marked emendation (16 Nov 2026 and 1 Dec 2026). R957 is not replayed: its reading is the contemporary
decipherer's text, which is left unmarked (16 Nov 2026), and it differs from the key in three words its header names.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'cipher/R956.txt', 'reading': 'READING.md (R956)'}


def _runs(fn):
    return [l.split() for l in open(os.path.join(HERE, 'cipher', fn), encoding='utf8').read().splitlines() if l.strip()]


def mechanical():
    key = json.load(open(os.path.join(HERE, 'key.json'), encoding='utf8'))
    out = []   # R957 is the contemporary decipherer's text, left unmarked (16 Nov): only R956 is replayed
    for n, r in enumerate(_runs('R956.txt'), 1):
        out.append(('R956_%d' % n, [[(g, key.get(g)) for g in r]]))
    return out


def _clean(s):
    key = json.load(open(os.path.join(HERE, 'key.json'), encoding='utf8'))
    # a hole that names its groups is as long as their key output, so that the alignment does not slide past it
    s = re.sub(r'\[\s*\d+(\s+\d+)*\s*\]',
               lambda m: ' %s ' % ('#' * len(''.join(key.get(g, 'x') for g in m.group()[1:-1].split()))), s)
    s = re.sub(r'\[…\]', ' # ', s)
    s = re.sub(r'\((\?|I)\)', ' ', s)
    s = re.sub(r'\([^)]*\)', ' ', s)
    return ' '.join(s.split())


def reading():
    out = {}
    t = open(os.path.join(HERE, 'READING.md'), encoding='utf8').read()
    sec = t.split('## R956')[1].split('\n(I) =')[0]
    sec = ' '.join(sec.split('\n')[1:])
    for n, m in enumerate(re.finditer(r'«(.*?)»', sec, re.S), 1):
        out['R956_%d' % n] = _clean(m.group(1))
    return out
