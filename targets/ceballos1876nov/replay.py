"""Key replay for ceballos1876nov: key.tsv over transcription.txt (word division of words.tsv), compared with reading.md (docs/_replay.py).
Only the cipher words (bold in reading.md) are compared. In reading.md ° marks a word whose signs do not give it exactly; the replay
treats it as marked, like [ ]. Signs left over and words written twice (stray and repeat in words.tsv) are not in the reading and are
left out here too; NOTES.md lists them."""
import re
from decode import KEY, docs, rows, text

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    R = [r for r in rows('words.tsv') if r['status'] not in ('stray', 'repeat') and r['cipher']]; out = []
    for d in docs():
        out.append((d, [[(u, 'h' if KEY.get(u) == 'h/n' else KEY.get(u)) for u in r['cipher'].split()] for r in R if r['document'] == d]))
    return out


def reading():
    # the added letters can be set against either of two like words; the first of them is exact and is marked here only for the comparison
    parts = re.split(r'^## .*$', text('reading.md').replace('venir personalmente** si es posible **que quede°', 'venir [personalmente]** si es posible **[que] quede°'), flags=re.M)[1:]
    out = {}
    for d, p in zip(docs(), parts):
        s = ' '.join(re.findall(r'[*][*](.*?)[*][*]', p, re.S))
        s = re.sub(r'\[[?]\d*\]|\[[.]{3} \d+\]', '[..]', s)
        out[d] = re.sub(r'(\S+)°', r'[\1]', s)
    return out
