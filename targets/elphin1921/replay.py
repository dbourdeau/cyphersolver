"""Adapter for docs/_replay.py: key.tsv applied to the two telegrams of transcription.txt (E1, E2), against the marked
texts in reading.md (between the <!-- replay E1 --> and <!-- replay E2 --> comments). Each cipher letter is a unit. The
five-letter groups are for telegraph charging, not word division (G.H.Q. to Tipperary No. 1, 22 Jan 1921), so words are
counted over the words of the reading. The first three and last three letters of each telegram are dummies by the same
rule and are left out here (E1 ucr ... hqx, E2 tsb ... goa); NOTES.md says so."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
POLYPHONY = {}
DUMMIES = 3
LABELS = ('E1', 'E2')


def _key():
    k = {}
    for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8'):
        if line.startswith('#') or line.startswith('cipher\t') or not line.strip():
            continue
        c, p = line.split('\t')[:2]
        k[c] = p
    return k


def telegrams():
    out = {}
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        lab, g = line.rstrip('\n').split('\t')
        out[lab] = [c for c in g if c.isalpha()]
    return out


def mechanical():
    k = _key(); t = telegrams()
    return [(lab, [[(c, k.get(c))] for c in t[lab][DUMMIES:-DUMMIES]]) for lab in LABELS]


def reading():
    s = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read(); out = {}
    for lab in LABELS:
        t = s.split('<!-- replay %s -->' % lab)[1].split('<!-- /replay -->')[0]
        out[lab] = ' '.join(t.split())
    return out


if __name__ == '__main__':
    k = _key()
    for lab, L in telegrams().items():
        print(lab, 'dummies:', ''.join(k[c] for c in L[:DUMMIES]), ''.join(k[c] for c in L[-DUMMIES:]))
        print(lab, 'body   :', ''.join(k[c] for c in L[DUMMIES:-DUMMIES]))
