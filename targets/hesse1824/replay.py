"""Adapter for docs/_replay.py: the table of decrypt.py (key 'bcdefg') applied to ct.txt as written, against the
line-by-line reading in reading.txt.

The decode rule is decrypt.py's: 25 plain letters (no j); the key letters b..g run on over every sign (letters and
digit signs; dots and spaces take no key letter) and shift by 2..7 along a..z 1 2 3 ..., which does not wrap. The
ciphertext is replayed as written, without decrypt.py's SLIPS corrections: those are the differences the reading
has to mark. One thing is taken from SLIPS, because the key cannot be laid on the text without it: the sign left out
in line 2 ('zss_kkw', "the only break in the key phase" in reading.txt) takes a key letter and gives nothing.
A unit is a sign under its key letter ('u/b'). In reading.txt {x} is a letter corrected from a slip of the copy (a
marked emendation); the line under each cipher line is the reading, and the note in ( ) is left out. The text is one
run. The copy's dots and spaces do not always fall at word ends (and.ern, dew.ette), so words are counted over the
reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'decrypt.py', 'transcription': 'ct.txt', 'reading': 'reading.txt'}

C = 'abcdefghiklmnopqrstuvwxyz123456789'
P = 'abcdefghiklmnopqrstuvwxyz'
KEY = 'bcdefg'
OMITTED = ('zss', 'kkw')          # decrypt.py SLIPS: 'zsskkw' is 'zss[p]kkw', one sign left out


def _ct():
    return open(os.path.join(HERE, 'ct.txt'), encoding='utf8').read().lower()


def mechanical():
    text = _ct()
    skip = text.index(''.join(OMITTED)) + len(OMITTED[0])
    word, k = [], 0
    for pos, ch in enumerate(text):
        if pos == skip:
            k += 1                                   # the omitted sign's key letter
        if ch in C:
            kl = KEY[k % 6]
            i = C.index(ch) - (2 + KEY.index(kl))
            word.append(('%s/%s' % (ch, kl), P[i] if 0 <= i < 25 else None))
            k += 1
    return [('f249', [word])]


def reading():
    lines = open(os.path.join(HERE, 'reading.txt'), encoding='utf8').read().splitlines()
    a = next(i for i, s in enumerate(lines) if s.startswith('Line by line'))
    b = next(i for i, s in enumerate(lines) if s.startswith('Normalised'))
    cipher = set(_ct().splitlines())
    out = []
    for i in range(a + 1, b):
        if lines[i - 1].strip() and lines[i - 1].strip() in cipher:
            out.append(lines[i].replace('{', '[').replace('}', ']'))
    return {'f249': ' '.join(out)}
