"""Adapter for docs/_replay.py: the R2233 key (decrypt.py) applied to ct.txt, against reading.md, as one run.

The decode rule is decrypt.py's: group N.k (bare N = N.1) is S[N+k-2] of the key's running sequence; a group outside
the sequence, and the illegible '#', has no value. Digits and fractions in the sequence carry no letters to compare.
Clear text (CAPITALS in ct.txt, plain type in reading.md) is kept on both sides to anchor the alignment; where ct.txt
shortens a clear passage with '...' (and for the closing formula, not in ct.txt) the reading's words are cut
(CUTS). The three pages (P2, P3, P1, in the letter's order) and the signature are one run (label "R2232"), since
reading.md does not mark the page breaks. In reading.md the deciphered parts are in *italics* (dropped here), '…' is an unread hole, [?word] a
doubtful reading and any other [x] a letter the reading gives where the key gives another or none. The groups carry
word division ('|') but clear words sit inside it, so words are counted over the reading.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decrypt  # noqa: E402

DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'decrypt.py (R2233, sequence S)', 'transcription': 'ct.txt', 'reading': 'reading.md'}
GROUP = re.compile(r'\d+(?:\.\d)?')


def mechanical():
    word = []
    for line in open(os.path.join(HERE, 'ct.txt'), encoding='utf8'):
        if line.startswith('# '):
            continue
        for seg in line.split('|'):
            clear = []
            for t in seg.split():
                if GROUP.fullmatch(t):
                    if clear:
                        word.append((None, ' '.join(clear))); clear = []
                    v = decrypt.d(t)
                    word.append((t, None if v == '?' else v))
                elif t == '#':
                    word.append(('#', None))
                elif t.strip('.'):
                    clear.append(t)
            if clear:
                word.append((None, ' '.join(clear)))
    return [('R2232', [word])]


# ct.txt shortens these clear passages with '...' (and the closing formula is not in it): the reading's words between
# each pair of anchors have nothing under them in the transcription, and are cut so the alignment does not scatter
# the cipher letters around them over the clear words.
CUTS = [(r"d'autres choses", r"comme"),
        (r"Campo Formio\s*,\s*et", r"Outre cela"),
        (r"s'il m'est permis", r"en quelque façon"),
        (r"proportionné", r"si j'ai le"),
        (r"Ma\s+subsist\S*", r"Daignez Madame"),
        (r"Daignez Madame", r"Votre"),
        (r"marques\s*▽\s*en\s*#", r"Wo\[?l\]?ff")]


def reading():
    text = open(os.path.join(HERE, 'reading.md'), encoding='utf8').read()
    body = text.split(chr(10) + '## Reading', 1)[1]
    body = body.replace('*', ' ').replace('…', ' # ')
    body = body.replace('[?', '[')                      # [?word]: doubtful, kept as marked
    pos = 0
    for a, b in CUTS:
        ma = re.compile(a).search(body, pos)
        mb = re.compile(b).search(body, ma.end())
        body = body[:ma.end()] + ' ' + body[mb.start():]
        pos = ma.end()
    return {'R2232': ' '.join(body.replace('-(', ' (').replace(')-', ') ').split())}
