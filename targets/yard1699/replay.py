"""Adapter for docs/_replay.py: key_raw.txt (loader key.py) applied to oct12_ct.txt and oct16_ct.txt, against
texts/plaintext.md.

The decode rule is dec.py's and NOTES section 2's: one number group, one key value; numbers under 3 or above 2342,
those ending in 5 or 9 and 516-617 are blanks (nulls, no letters), and so is every unassigned slot NOTES lists as used
for a null (322, 482, 740, ... 2342). Any other number the key does not have (266, written for 286) is an open code.
Second values from NOTES section 2 (Yard's numbering against Manchester's copy) are declared as POLYPHONY: 42 and 48
also e, 21 also d, 483 also and. The groups are syllables and words with no word division, so words are counted over
the reading. Each letter is one run; its clear text is kept on both sides as an anchor (the reading's opening and
closing sentences, not in the transcription, are cut). In plaintext.md the italics are dropped, [ge] and the
1 Dec 2026 [x] marks are marked emendations, "[1276 = have not, sic; a slip]" is taken as the bracketed words "have
not" it gives, and "priest [enciphered pre-su-t]" as a marked "[priest]".
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {'42': ['e'], '48': ['e'], '21': ['d'], '483': ['and']}
SOURCES = {'key': 'key_raw.txt', 'transcription': 'oct12_ct.txt, oct16_ct.txt', 'reading': 'texts/plaintext.md'}
NULL_SLOTS = {322, 482, 740, 742, 900, 902, 972, 1060, 1062, 1854, 2172, 2190, 2236, 2258, 2278, 2291, 2317, 2332,
              2336, 2342}


def _key():
    sys.path.insert(0, HERE)
    try:
        from key import load
    finally:
        sys.path.pop(0)
    return load(os.path.join(HERE, 'key_raw.txt'))


def _value(K, v):
    if v < 3 or v > 2342 or v % 10 in (5, 9) or 516 < v < 617 or v in NULL_SLOTS:
        return ''
    return K.get(v)


def mechanical():
    K, out = _key(), []
    for doc in ('oct12', 'oct16'):
        words = []
        s = open(os.path.join(HERE, doc + '_ct.txt'), encoding='utf8').read()
        for tok in re.findall(r'\[[^\]]*\]|[^\[\]]+', s):
            if tok.startswith('['):
                words.append([(n, _value(K, int(n))) for n in re.findall(r'\d+', tok)])
            else:
                words += [[(None, w)] for w in tok.split()]
        out.append((doc, words))
    return out


def reading():
    t = open(os.path.join(HERE, 'texts', 'plaintext.md'), encoding='utf8').read()
    parts = re.split(r'\*\*Whitehall 1[26] Oct 1699\.\*\*', t)
    out = {}
    for doc, s in zip(('oct12', 'oct16'), parts[1:3]):
        s = re.sub(r'\[1276 = \*have not\*,\s*sic; a slip\]', '[have not]', s)
        s = re.sub(r"priest\* \[enciphered pre-su-t\]", '[priest]*', s)
        s = ' '.join(s.replace('*', '').replace('…', ' ').split())
        # the transcription starts at "The messengers" (12 Oct) and both end at the last cipher group's clause
        if doc == 'oct12':
            s = s[s.index('The messenger'):]
            s = s[:s.index('Gray is') + len('Gray is')]
        else:
            s = s[:s.index('his return') + len('his return')]
        out[doc] = s
    return out
