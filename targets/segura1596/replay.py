"""Adapter for docs/_replay.py: key.json applied to cipher_tokens.txt, against the bold (cipher) text of reading.md.

The decode rule is decode.py's: one sign label, one key.json value; Hd and rd are nulls (value '', no letters).
cipher_tokens.txt has the eight cipher lines in reading order: lines 1-4 are passage A (f. 196v), lines 5-8 passage B
(f. 197r). In reading.md the cipher is the **bold** text; the clear text around it is left out on both sides (it is
lightly normalized and abridged), as is the commentary after each passage. The transcription does not keep the
original spacing, so words are counted over the reading.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'cipher_tokens.txt', 'reading': 'reading.md'}


def mechanical():
    key = json.load(open(os.path.join(HERE, SOURCES['key']), encoding='utf8'))
    lines = [l.split() for l in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8') if l.strip()]
    run = lambda ls: [[(t, key.get(t)) for l in ls for t in l]]
    return [('A', run(lines[:4])), ('B', run(lines[4:]))]


def reading():
    text = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read()
    out = {}
    for label, nxt in (('A', '## B'), ('B', '## Other pages')):
        sec = text.split('\n## %s ' % label, 1)[1].split('\n' + nxt, 1)[0].split('Literal decrypted', 1)[0]
        out[label] = ' '.join(re.findall(r'\*\*([^*]+)\*\*', sec))
    return out
