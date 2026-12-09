"""Adapter for docs/_replay.py: the Stafford-Walsingham key rebuilt in harley1582r8500 (../harley1582r8500/key.tsv)
applied to ciphertext.txt, against plaintext.txt.

The letter (BL Harley 1582 f. 76r) is in clear; its only cipher is one word of seven signs on line 2. The rule is the
sibling key's: one sign, one letter, the first value of a cell ('i/y' gives i; 'a / d' gives a, the second value is
declared as polyphony). Π and ρ are not in key.tsv (NOTES: read r and c from the word), so they are open signs here.
In plaintext.txt, [x] marks a letter the key does not give. One run, label "R8504".
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
KEY = os.path.join(HERE, '..', 'harley1582r8500', 'key.tsv')
DIVIDED = False
SOURCES = {'key': '../harley1582r8500/key.tsv', 'transcription': 'ciphertext.txt', 'reading': 'plaintext.txt'}


def _key():
    key, poly = {}, {}
    for line in open(KEY, encoding='utf8'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 2 or p[0] == 'sign' or not p[1].strip():
            continue
        vals = [re.match(r'[a-z]+', v.strip()).group() for v in re.split(r'/', p[1].split('(')[0]) if re.match(r'\s*[a-z]', v)]
        if vals:
            key[p[0]] = vals[0]
            if len(vals) > 1:
                poly[p[0]] = vals[1:]
    return key, poly


POLYPHONY = {s: v for s, v in _key()[1].items()
             if s in open(os.path.join(HERE, 'ciphertext.txt'), encoding='utf8').read().split()}


def mechanical():
    key = _key()[0]
    signs = open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8').read().split()
    return [('R8504', [[(s, key.get(s)) for s in signs]])]


def reading():
    return {'R8504': ' '.join(l.strip() for l in open(os.path.join(HERE, SOURCES['reading']), encoding='utf8')
                              if l.strip() and not l.startswith('#'))}
