"""Adapter for docs/_replay.py: key.tsv (Tomokiyo's reconstructed key, extended here) applied to tokens.txt, against
f33_reading.md.

The decode rule is reading.txt's (key.tsv applied label by label): one token, one key value; a value in [ ] is a
nomenclator code (written as its word); '-' is a null and gives nothing. The 20-sign tail of line 7 after ō
(Angleterre) is end padding by NOTES.md ("The tail of line 7": the contemporary decipherer stops there, f. 33v goes on in
clear, it holds the declared null Z7 twice) and is left out; the reading leaves it out too. The reading is the
paragraph under "## Reading" of f33_reading.md; its [?x] (graded M) and pouoi[r] (r not enciphered) are marked. The
block is one run; the cipher writes no word division, so words are counted over the reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'tokens.txt', 'reading': 'f33_reading.md'}


def _key():
    key = {}
    for line in open(os.path.join(HERE, SOURCES['key']), encoding='utf8'):
        line = line.rstrip('\r\n')
        if not line or line.startswith('#'):
            continue
        lab, v = line.split('\t')[:2]
        key[lab] = '' if v == '-' else v.strip('[]')
    return key


def mechanical():
    key, word = _key(), []
    for line in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        for t in line.split():
            word.append((t, key.get(t)))
            if t == 'ob':                      # end of the message: the rest of line 7 is padding (NOTES.md)
                return [('f33', [word])]
    return [('f33', [word])]


def reading():
    text = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read()
    return {'f33': text.split('## Reading', 1)[1].strip()}
