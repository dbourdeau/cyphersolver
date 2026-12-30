"""Key replay for martinez1878: key.tsv over transcription.txt (word division of words.tsv), compared with reading.md (docs/_replay.py).
In reading.md ° marks a word whose numbers do not give it exactly; the replay treats it as marked, like [ ]."""
import re
from decode import KEY, docs, rows, text

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    R = rows('words.tsv'); out = []
    for d in docs():
        out.append((d, [[(r['cipher'], KEY[r['cipher']])] if r['cipher'] in KEY else [(u, KEY.get(u)) for u in r['cipher'].split()]
                        for r in R if r['document'] == d]))
    return out


def reading():
    parts = re.split(r'^## .*$', text('reading.md'), flags=re.M)[1:]
    out = {}
    for d, p in zip(docs(), parts):
        s = ' '.join(re.findall(r'[*][*](.*?)[*][*]', p, re.S)).replace('[?]', '[..]')
        out[d] = re.sub(r'(\S+)°', r'[\1]', s).replace('w', 'vv')  # the key writes w as v v
    return out
