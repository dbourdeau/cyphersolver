"""Key replay for tolentino1879: key.tsv over transcription.txt (word division of words.tsv), compared with reading.md (docs/_replay.py).
The words in clear on the sheets anchor the comparison and are not counted. In reading.md ° marks a word whose numbers do not
give it exactly; the replay treats it as marked, like [ ]."""
import re
from decode import KEY, docs, rows, text

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    R = rows('words.tsv'); out = []
    for d, b in docs().items():
        W = iter([r for r in R if r['document'] == d]); left = 0; ws = []
        for x in re.findall(r'[{][^}]*[}]|\S+', b):
            if x[0] == '{':
                ws += [[(None, w)] for w in x.strip('{}').split()]; continue
            if not left:
                c = next(W)['cipher']; left = len(c.split())
                ws.append([(c, KEY[c])] if c in KEY else [(u, KEY.get(u)) for u in c.split()])
            left -= 1
        out.append((d, ws))
    return out


def reading():
    """A word whose number has no value in the key is a hole here; the clear copy alone gives it."""
    R = [r for r in rows('words.tsv') if r['status'] == 'clear copy' and '?' in r['key output'] and not re.search('[a-z]{4}', r['key output'].replace(' ', ''))]
    parts = re.split(r'^## .*$', text('reading.md'), flags=re.M)[1:]
    out = {}
    for d, p in zip(docs(), parts):
        for r in R:
            if r['document'] == d: p = p.replace(r['word'] + '°', '[..]', 1)
        out[d] = re.sub(r'(\S+)°', r'[\1]', p.replace('[?]', '[..]').replace('**', ''))
    return out
