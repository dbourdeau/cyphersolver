"""Key replay for ibarra1922 (folder wheeler_2026-12): key.tsv over transcription.txt (word division of words.tsv), compared with reading.md (docs/_replay.py).
In reading.md ° marks a word whose numbers do not give it exactly; the replay treats it as marked, like [ ]."""
import re
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "wheeler_2026-12"))
from decode import KEY, docs, rows, text

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'wheeler_2026-12/key.tsv', 'transcription': 'wheeler_2026-12/transcription.txt', 'reading': 'wheeler_2026-12/reading.md'}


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
        out[d] = re.sub(r'(\S+)°', r'[\1]', s)
    return out
