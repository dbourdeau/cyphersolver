"""nassau1525: sign cipher of Heinrich III of Nassau-Breda, letters of 1525 (catalogue 561) and 1523 (lead 2026) in one key; key.tsv on transcription.txt, compared with reading.md."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {'G': ['j']}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _key():
    """sign -> value; '' for a null (no letter), None for a sign with no value."""
    out = {}
    for r in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().split('\n')[1:]:
        if not r:
            continue
        sign, plain, shape, source = r.split('\t')
        out[sign] = plain if plain else ('' if source.startswith('null') else None)
    return out


def mechanical():
    K = _key(); out = []
    for raw in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        raw = raw.rstrip('\n')
        if not raw or raw.startswith('#'):
            continue
        lab, rest = raw.split(': ', 1)
        out.append((lab, [[(t, K.get(t)) for t in rest.split()]]))
    return out


def reading():
    text = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    res, lab = {}, None
    for line in text.split('\n'):
        m = re.match(r'## (b\dg?\.L\d+|s0\d\d\.[LM]\d+)', line)
        if m:
            lab = m.group(1)
        elif lab and line.startswith('⟦'):
            res[lab] = line.strip('⟦⟧ ')
    return res
