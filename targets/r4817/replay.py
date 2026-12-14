"""Adapter for docs/_replay.py: key.json applied to transcription.txt, against the "Conservative reading" of READING.md.

The decode rule is decode.py's: one sign, one key value (key.json 'value'); no sign is left open. The five lines are
one run (label "flyleaf"), since the conservative reading is printed as running prose. In that reading the gloss
"[wohl: Gefäß]" after "Gefae" is the editor's note, not a reading of the cipher, and is dropped; U/V share one sign,
so "vom" is the key's UOM. The spaces of the transcription are editorial (decode.py's word_lengths), so words are
counted over the reading. literal.txt is decode.py's own output and is not compared; the "Normalized German" of
READING.md is a modernised version (Ofen, Waage, Gefä[ß]) and is not compared either.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt',
           'reading': 'READING.md (section "Conservative reading")'}


def mechanical():
    key = json.load(open(os.path.join(HERE, 'key.json'), encoding='utf8'))
    word = []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf8'):
        for t in line.split():
            word.append((t, key[t]['value'] if t in key else None))
    return [('flyleaf', [word])]


def reading():
    text = open(os.path.join(HERE, 'READING.md'), encoding='utf8').read()
    m = re.search(r'## Conservative reading\s*\n(.*?)\n## ', text, re.S)
    s = re.sub(r'\[wohl:[^\]]*\]', ' ', m.group(1))
    return {'flyleaf': ' '.join(s.split())}
