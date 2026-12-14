"""Adapter for docs/_replay.py: keys/no25_key.txt applied to transcripts/no25.txt (rev. 2), against the PER LINE
section of transcripts/no25_reading.txt, line by line.

The decode rule is the reading's (and mk_validation.py's): simple substitution, one sign one letter, with word division
by points (' / '). The key file is applied as it stands (XB = z, R = u, PHI = u, Y = m, X = r); TH has no value ('?')
and is an open code. The reading's own key line gives PHI also as b (u/v/b), declared as polyphony. In the transcription
'?' and '??' after a sign mark an unsure reading (the sign is still looked up) and {...} is a note. In the reading,
'(e)' is a letter the cipher does not write (a marked emendation), '(?)' after a word marks it doubtful and is dropped,
'[TH]' is the unread code sign (a hole), '[struck: ...]' is a cancelled group (not in the transcription either), and a
word broken at the end of a line ('pe-' / '-r') is a word the cipher also breaks there.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {'PHI': ['b']}      # no25_reading.txt, KEY: "PHI u/v/b"
SOURCES = {'key': 'keys/no25_key.txt', 'transcription': 'transcripts/no25.txt',
           'reading': 'transcripts/no25_reading.txt (PER LINE)'}


def _key():
    key = {}
    for kv in open(os.path.join(HERE, SOURCES['key']), encoding='utf8').read().split():
        k, v = kv.split('=', 1)
        key[k] = None if v == '?' else v
    return key


def mechanical():
    key, out = _key(), []
    text = open(os.path.join(HERE, 'transcripts/no25.txt'), encoding='utf8').read()
    text = text.split('TRANSCRIPTION (one')[1].split('COUNTS AND')[0]
    for line in text.splitlines():
        m = re.match(r'(L\d\d) (.*)$', line)
        if not m:
            continue
        body = re.sub(r'\{[^}]*\}', '', m.group(2))
        words = []
        for w in body.split(' / '):
            signs = [s.rstrip('?') for s in w.split()]
            words.append([(s, key.get(s)) for s in signs if s])
        out.append((m.group(1), words))
    return out


def reading():
    text = open(os.path.join(HERE, 'transcripts/no25_reading.txt'), encoding='utf8').read()
    lines = text.split('PER LINE')[1].split('RUNNING TEXT')[0].splitlines()
    out = {}
    for a, b in zip(lines, lines[1:]):
        m = re.match(r'(L\d\d) ', a)
        if not m:
            continue
        s = b.replace('(?)', '')
        s = re.sub(r'\[struck:[^\]]*\]', ' ', s)
        s = s.replace('[TH]', ' # ')
        s = re.sub(r'\(([a-z]+)\)', r'[\1]', s)        # a supplied letter: a marked emendation
        out[m.group(1)] = s.replace('/', ' ')
    return out
