"""Adapter for docs/_replay.py: key.tsv applied to transcription.tsv (column annotated), against segmentation.md (the cipher spelling).

The pairing rule is decode.py's: digits paired across line ends, clear words in braces kept as anchor text (not
counted), a digit in parentheses kept as a unit with no value, a digit in square brackets (conjectured) used as a
digit. Nulls give no letters. The cipher runs on without word division, so words are counted over the reading.
The four pieces (P3 left, P3 right, P1, P2) are compared separately; no pair straddles two pieces.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.tsv', 'reading': 'segmentation.md'}
POLYPHONY = {}
PIECES = [('P3 left', '3.', lambda n: n < 100), ('P3 right', '3.', lambda n: n >= 100),
          ('P1', '1.', lambda n: True), ('P2', '2.', lambda n: True)]
TOKEN = re.compile(r'\{[^}]*\}|\(\d\)|\[\d\]|\d')


def _piece(line):
    side, num = line.split('.')
    for label, pre, test in PIECES:
        if line.startswith(pre) and test(int(num)):
            return label


def mechanical():
    key = {}
    for row in open(os.path.join(HERE, 'key.tsv'), encoding='utf8').read().splitlines()[1:]:
        pair, value = row.split('\t')[:2]
        key[pair] = '' if value == 'null' else value
    words = {label: [] for label, _, _ in PIECES}
    pend = ''
    for row in open(os.path.join(HERE, 'transcription.tsv'), encoding='utf8').read().splitlines()[1:]:
        line, _initial, ann = row.split('\t')[:3]
        w = words[_piece(line)]
        for tok in TOKEN.findall(ann):
            if tok.startswith('{'):
                w.append((None, tok[1:-1].replace('?', '')))
            elif tok.startswith('('):
                w.append((tok, None))
            else:
                pend += tok.strip('[]')
                if len(pend) == 2:
                    w.append((pend, key.get(pend)))
                    pend = ''
    return [(label, [words[label]]) for label, _, _ in PIECES]


def reading():
    txt = open(os.path.join(HERE, 'segmentation.md'), encoding='utf8').read()
    txt = txt.split('## Cipher spelling', 1)[1].split('## Count', 1)[0]
    out = {}
    for label, _, _ in PIECES:
        m = re.search(r'### ' + re.escape(label) + r' \([^)]*\)\n(.*?)(?=\n### |\Z)', txt, re.S)
        out[label] = m.group(1).replace('{', ' ').replace('}', ' ').replace('(?)', '')
    return out
