"""Adapter for docs/_replay.py: the counted texts of cables.tsv, key output against the reading. Where the clear text of the time decides between two printed words, the word it gives is taken.
A group that arrived with wrong letters, a sender's slip and an initial enter with
the bare letters received, filled up with x to the length of the word meant so that the comparison keeps its place (what the key gives for them stands in decryption_*.txt); the reading has the word
meant in brackets."""
import importlib.util, os
D = os.path.dirname(os.path.abspath(__file__)) + os.sep
_s = importlib.util.spec_from_file_location('statecode1867_decode', D + 'decode.py'); X = importlib.util.module_from_spec(_s); _s.loader.exec_module(X)
DIVIDED = True
POLYPHONY = {}
DOCS = {n: 'reading_%s.txt' % n for n in X.COUNTED}
SOURCES = {'key': 'key_1867_values_used.tsv', 'transcription': ', '.join('ciphertext_%s.txt' % n for n in DOCS), 'reading': ', '.join(DOCS.values())}

def mechanical():
    out = []
    for n in DOCS:
        words = []
        for r in X.table('groups_%s.tsv' % n):
            if r['state'] == 'clear': words.append([(None, r['received'][1:-1])])
            elif r['state'] in X.READ + ('two printed words',): words.append([(r['meant'], r['word'])])
            else:
                g = X.norm(r['received']); words.append([(g, g.replace('?', 'x').ljust(len(r['word']), 'x'))])
        out.append((n, words))
    return out

def reading():
    return {n: ' '.join(l.strip() for l in open(D + f, encoding='utf-8') if l[0] != '#') for n, f in DOCS.items()}
