"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, against the marked text in reading.md (between the
<!-- replay --> comments). Each cipher letter is a unit. The five-letter groups are for telegraph charging, not word
division (G.H.Q. to Tipperary No. 1 Brigade, 22 Jan 1921), so words are counted over the words of the reading. The first three
and last three letters are dummies by the same rule (here SDP ... SDP, giving brg ... brg) and are left out here; NOTES.md says so."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
POLYPHONY = {}
DUMMIES = 3


def _key():
    k = {}
    for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8'):
        if line.startswith('#') or line.startswith('cipher\t') or not line.strip():
            continue
        c, p = line.split('\t')[:2]
        k[c] = p
    return k


def letters():
    out = []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        out += [c for c in line.rstrip('\n').split('\t')[1] if c.isalpha()]
    return out


def mechanical():
    k = _key(); body = letters()[DUMMIES:-DUMMIES]
    return [('telegram', [[(c, k.get(c))] for c in body])]


def reading():
    s = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    t = s.split('<!-- replay -->')[1].split('<!-- /replay -->')[0]
    return {'telegram': ' '.join(t.split())}


if __name__ == '__main__':
    k = _key(); L = letters()
    print('dummies:', ''.join(k[c] for c in L[:DUMMIES]), ''.join(k[c] for c in L[-DUMMIES:]))
    print('body   :', ''.join(k[c] for c in L[DUMMIES:-DUMMIES]))
