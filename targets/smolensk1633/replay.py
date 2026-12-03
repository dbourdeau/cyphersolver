"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, against the cipher part of reading.md.

The decode rule is decipher.py's: signs split by its SIGN pattern (a '?' after a sign, '[..]', ':' and the word's
outer punctuation are dropped), one sign, the first value key.tsv gives (3^ = l, 4 = i, 6 = c, 8/ = n, t = z, + = s);
D, the X of W.X.Mci, gives 'X.'. POLYPHONY is what key.tsv's notes declare: t0 and +0 (w and u) are hard to tell
apart and u/w is read from sense in a few words. The cipher marks word division, so words are counted over cipher
words; a word broken at a line end ('-') is two cipher words. The letter is one run (label "ar1116"): reading.md
joins the broken words and its line breaks do not follow the cipher lines. The clear heading and the clear close are
left out on both sides (the transcription stops at '[clear'). In reading.md [?] after a word marks a doubtful sign
(dropped, not an emendation); [x] is a marked emendation, and [pospeieci], the one group not read, is printed in
brackets as the key gives it. The reading's ł is given as l, because the replay drops accents and ł does not
decompose (the cipher has one sign, 3^, for l and ł).
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decipher

DIVIDED = True
POLYPHONY = {'t0': ['u'], '+0': ['w']}     # key.tsv: "t0 and +0 are hard to tell apart ... u/w read from sense"
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    k = decipher.key()
    words = []
    for ref, ws in decipher.lines():
        for w in ws:
            word = [(s, k.get(s)) for s in decipher.signs(w)]
            if word:
                words.append(word)
    return [('ar1116', words)]


def reading_runs():
    """-> {'ar1116': (text, [(line number in reading.md, offset of the line in text)])}: the lines between 'Cipher (' and
    'Clear close', joined with spaces; each line keeps its length ('[?]' becomes spaces, ł becomes l)."""
    text, offs, on = '', [], False
    for n, line in enumerate(open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read().split('\n')):
        line = line.rstrip('\r')
        if line.startswith('Cipher ('):
            on = True; continue
        if line.startswith('Clear close'):
            break
        if not on or not line.strip():
            continue
        line = line.replace('[?]', '   ').replace('ł', 'l').replace('Ł', 'L')
        if text:
            text += ' '
        offs.append((n, len(text)))
        text += line
    return {'ar1116': (text, offs)}


def reading():
    return {k: t for k, (t, _) in reading_runs().items()}
