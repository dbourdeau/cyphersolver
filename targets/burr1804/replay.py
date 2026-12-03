"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, against decryption.txt, line by line (img3.15-21).

The decode rule is key.tsv's: one sign, one letter (a simple substitution; the key was rebuilt here from this same
page, so the check is weak: it tests that the reading follows the key sign by sign, not that the key is right).
Signs: digits (with "10"), the hatched stroke groups written as Roman numerals, Y, λ and (-); a '*' after a sign is
the transcription's correction mark and is dropped. Clear words ("...") are kept only to anchor the alignment; the
struck word ([struck: ...] in the transcription, [struck word] in the reading) is left out on both sides, as are
punctuation and '|'. In decryption.txt "[= pliant?]" is a gloss and is dropped; "pl[e]ant" marks a letter the key
gives. The line breaks of decryption.txt follow the cipher lines. The cipher divides words only in part (| is not
written everywhere), so words are counted over the reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'decryption.txt'}


def _key():
    key = {}
    for line in open(os.path.join(HERE, SOURCES['key']), encoding='utf8'):
        p = line.rstrip('\n').split('\t')
        if len(p) == 2 and p[0] != 'letter':
            key[p[1]] = p[0]
    return key


def mechanical():
    key, out = _key(), []
    for line in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        m = re.match(r'(img3\.\d+)\s+(.*)$', line.rstrip('\n'))
        if not m:
            continue
        s = re.sub(r'\[struck:[^\]]*\]', ' ', m.group(2))
        word = []
        for t in re.finditer(r'"([^"]*)"|(\(-\)|λ|[IVXY]+|10|\d)\*?', s):
            if t.group(1) is not None:
                word.append((None, t.group(1)))
            else:
                word.append((t.group(2), key.get(t.group(2))))
        out.append((m.group(1), [word]))
    return out


def reading():
    out = {}
    for line in open(os.path.join(HERE, SOURCES['reading']), encoding='utf8'):
        m = re.match(r'(img3\.\d+)\s+(.*)$', line.rstrip('\n'))
        if m:
            s = m.group(2).replace('[struck word]', ' ').replace('[= pliant?]', ' ')
            out[m.group(1)] = s
    return out
