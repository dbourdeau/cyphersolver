"""eck1532mar: Leonhard von Eck's second key (March 1532); key.tsv applied to transcription.txt, compared with reading.md.
Homophonic substitution with word division (the cipher's own word spaces, ' | ' in transcription.txt)."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
# B1 (V) is written for w as well as b, a spelling habit the clear copy of 10 March shares (key.tsv, NOTES.md).
POLYPHONY = {'B1': ['w']}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _key():
    """sign -> value; '' for the null, None for a sign with no value (names not identified, UNK, Q signs)."""
    out = {}
    for r in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().split('\n')[1:]:
        if not r:
            continue
        sign, plain, shape, source = r.split('\t')
        out[sign] = plain if plain else ('' if sign == 'NULL' else None)
    return out


def mechanical():
    K = _key(); out = []
    for raw in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        raw = raw.rstrip('\n')
        if not raw or raw.startswith('#'):
            continue
        lab, rest = raw.split(': ', 1)
        out.append((lab, [[(t, K.get(t)) for t in w.split()] for w in rest.split(' | ')]))
    return out


def reading():
    text = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    res, lab = {}, None
    for line in text.split('\n'):
        m = re.match(r'## (f2[012][rv]\.L\d+)', line)
        if m:
            lab = m.group(1)
        elif lab and line.startswith('⟦'):
            res[lab] = line.strip('⟦⟧ ')
    return res
