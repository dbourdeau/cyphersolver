"""Adapter for docs/_replay.py: the key table of texts/key.md applied to f59_r7772.txt, against reading.txt.

Only f. 59 of R7772 is replayed (4 cipher lines, 126 signs, one run, label "R7772 f. 59"): it is the only passage
that was written down sign by sign (profile.json, transcription_missing, for the other five). The decode rule is the
NOTES' one: a simple substitution, one sign one letter, word division kept, so words are counted over cipher words.
The second values the key table gives are declared in POLYPHONY: б "g (also a)", ш "d, u/v". [blot] in the
transcription (an ink blot over a struck sign) gives nothing. The transcription was made with the key in hand, so
this checks the bookkeeping of the three files against each other, not the reading of the signs.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {'key': 'texts/key.md', 'transcription': 'f59_r7772.txt', 'reading': 'reading.txt'}
LABEL = 'R7772 f. 59'


def _key():
    """-> ({sign: first value}, {sign: [other values]}) from the table rows `| sign | value |` (three pairs a row)."""
    key, poly = {}, {}
    for line in open(os.path.join(HERE, 'texts', 'key.md'), encoding='utf8'):
        if not line.startswith('|') or line.startswith('| sign') or line.startswith('|---'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').replace(chr(92) + '|', chr(0)).split('|')]
        for sign, value in zip(cells[0::2], cells[1::2]):
            if not sign or not value:
                continue
            signs = [s.strip().strip('`').replace(chr(0), '|') for s in re.sub(r'\([^)]*\)', '', sign).split(' / ')]
            vals = [v for v in re.findall(r'[a-z]', re.sub(r'\(also ([a-z])\)', r'\1', re.sub(r'\((?!also)[^)]*\)', '', value)))]
            for s in signs:
                key[s] = vals[0]
                if vals[1:]:
                    poly[s] = vals[1:]
    return key, poly


POLYPHONY = _key()[1]


def mechanical():
    key, words = _key()[0], []
    for line in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        m = re.match(r'L\d+: (.*)$', line.rstrip('\n'))
        if not m:
            continue
        if any(c.isascii() and c.islower() and c not in 'f' for c in m.group(1).replace('[blot]', '')):
            break                                   # the decrypt lines below the cipher lines
        for w in m.group(1).replace('[blot]', '').split():
            word = [(c, key.get(c)) for c in w if c != ',']
            if word:
                words.append(word)
    return [(LABEL, words)]


def reading():
    for line in open(os.path.join(HERE, SOURCES['reading']), encoding='utf8'):
        if line.startswith(LABEL):
            return {LABEL: line.split('|', 1)[1].strip()}
    return {}
