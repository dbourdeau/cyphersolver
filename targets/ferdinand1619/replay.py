"""Adapter for docs/_replay.py: key.txt applied to transcription.txt (R9426), against R9426_reading.md.

The decode rule is decode.py's, with solve.py's parse(): two-digit numbers are letters, one value each from key.txt;
z and c end a word; '-' at a line end carries the word on to the next line; a word of one number, or with a number
that is not two digits, is a nomenclator group (is_code) and is left open, as decode.py prints it (<nnn>). The letter
is one run (label "R9426"): the reading joins the manuscript lines into running text. Clear text ([...] in the
transcription, «...» in the reading) is left out on both sides. In the reading <nnn> is an open nomenclator group (a
hole); [?word] is a cipher word that does not resolve, printed as the key gives it; any other [x] is a marked
emendation. The cipher marks word division, so words are counted over cipher words.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.txt', 'transcription': 'transcription.txt', 'reading': 'R9426_reading.md'}


def _key():
    key = {}
    for ln in open(os.path.join(HERE, 'key.txt'), encoding='utf8'):
        if ln.startswith('#') or not ln.strip():
            continue
        a, b = ln.split()
        key[a] = b
    return key


def _words(path):
    """solve.py's parse(): -> the cipher words in order, each a list of tokens."""
    out, carry = [], []
    for ln in open(path, encoding='utf8'):
        ln = ln.rstrip('\r\n')
        if not ln or ln.startswith('#'):
            continue
        rest = ln.split(' ', 1)[1]
        for m in re.finditer(r'\[([^\]]*)\]|(\S+)', rest):
            t = m.group(2)
            if m.group(1) is not None or t in ('z', 'c'):
                if carry:
                    out.append(carry); carry = []
            elif t != '-':
                carry.append(t)
        if not rest.rstrip().endswith('-') and carry:
            out.append(carry); carry = []
    if carry:
        out.append(carry)
    return out


def _is_code(w):
    return len(w) == 1 or any(len(t) != 2 for t in w)


def mechanical():
    key, words = _key(), []
    for w in _words(os.path.join(HERE, 'transcription.txt')):
        if _is_code(w):
            words.append([(t, None) for t in w])
        else:
            words.append([(t, key.get(t)) for t in w])
    return [('R9426', words)]


def reading():
    text = open(os.path.join(HERE, 'R9426_reading.md'), encoding='utf8').read().split('## Reading', 1)[1]
    text = re.sub(r'«[^»]*»', ' ', text)
    text = re.sub(r'<[\d.]+>', ' # ', text)
    text = text.replace('[?', '[')
    return {'R9426': text}
