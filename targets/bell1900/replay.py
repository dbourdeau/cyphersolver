"""Adapter for docs/_replay.py: key.tsv (the 1896 'Unicode' phrase-book entries) applied to the seven words of
transcription.txt, against the Plaintext paragraph of reading.md.

The decode rule is the code book's: one code word, one printed phrase. 'Bert' is clear (the key says so) and is left
out on both sides (as an anchor it would be counted as a word). The token order is the "Token order as sent" line of transcription.txt (Signinus is
Bell's correction of the struck-out Sigma). In reading.md the Promulgo phrase stands as "[Promulgo: '...']", a gloss
on a valued word, not an emendation: the code word and the brackets are dropped and the phrase kept. Each code word
is a word of the message, so words are counted over the cipher words. The check is weak: key.tsv and the reading are
both the printed phrase-book entries, so it tests only that the reading quotes every entry in order.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _key():
    key = {}
    for line in open(os.path.join(HERE, SOURCES['key']), encoding='utf8'):
        p = line.rstrip('\n').split('\t')
        if len(p) >= 2:
            key[p[0]] = None if p[1].startswith('[clear') else p[1]
    return key


def mechanical():
    key = _key()
    for line in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        if line.startswith('Token order as sent:'):
            toks = line.split(':', 1)[1].split()
    words = []
    for t in toks:
        if t in key and key[t] is None:
            continue                                       # clear name: left out on both sides
        words.append([(t, key.get(t))])
    return [('telegram', words)]


def reading():
    text = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read()
    m = re.search(r'^Plaintext: "(.*?)"\n\n', text, re.S | re.M)
    s = m.group(1).replace('\n', ' ')
    s = re.sub(r"\[Promulgo: '([^']*)'\]", r' \1 ', s)
    s = re.sub(r'\s*Bert\.?\s*$', '', s.strip())      # the clear name, left out as in mechanical()
    return {'telegram': s}
