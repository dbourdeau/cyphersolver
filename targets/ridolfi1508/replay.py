"""Replay for docs/_replay.py: twocool/KEY_3r-4r.tsv over twocool/transcription_3r-4r.txt, against twocool/reading_it.md (cc. 3r-4r).
Clear text, plain numerals and nulls are left out. {x} in the reading (a letter the key does not give) and [?x] are marks.
Three words have a doubled l in the cipher (de l la, de l le) that the reading writes once; the l is put back here in brackets, so these
three pass as the key gives them (the count of 730 leaves them out). 92 has no value in the key.
86 is Cardinale di Roano on the key sheet; the reading calls the same man il Legato."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent / 'twocool'
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'twocool/KEY_3r-4r.tsv', 'transcription': 'twocool/transcription_3r-4r.txt', 'reading': 'twocool/reading_it.md'}
PART = [('3rL', '3r'), ('3vL', '3v'), ('3vC', 'copy'), ('4rL', '4r')]
SINGLE_L = [('de la quale', 'de[l] la quale'), ('de la loro', 'de[l] la loro'), ('de le cose', 'de[l] le cose'), ("al{l'} amico", "a{l}l amico")]


def _key():
    k = {}
    for l in (HERE / 'KEY_3r-4r.tsv').read_text(encoding='utf8').splitlines():
        if l.strip() and l[0] != '#':
            f = l.split('\t')
            k[f[0]] = f[1].split('|')[0]
    return k


def mechanical():
    k, out = _key(), {p: [] for _, p in PART}
    for l in (HERE / 'transcription_3r-4r.txt').read_text(encoding='utf8').splitlines():
        if not l.strip() or l[0] == '#':
            continue
        lab, _, body = l.partition(':')
        row = []
        for t in body.split():
            b = t if t == 'n_?' else t.rstrip('?')
            if b[0] == '#' or b == '[x]' or k.get(b) == '-':
                continue
            v = k.get(b)
            row.append((b, None if v is None or v[0] == '[' else v))
        out[dict(PART)[lab[:3]]].append(row)
    return list(out.items())


def reading():
    t = (HERE / 'reading_it.md').read_text(encoding='utf8')
    parts = re.split(r'^## .*$', t, flags=re.M)[1:]
    out = {}
    for (_, name), s in zip(PART, parts):
        s = re.sub(r'\(\(.*?\)\)', ' ', s, flags=re.S)
        s = re.sub(r'\s+', ' ', s.replace('|', ''))
        s = s.replace('[86 = il Legato]', '[cardinalediroano]').replace('[92]', '[...]').replace('[2]', ' ').replace('[?', '[')
        s = re.sub(r'\[\d+ = ([^\]]+)\]', r'\1', s)
        for a, b in SINGLE_L:
            s = s.replace(a, b)
        out[name] = s.replace('{', '[').replace('}', ']')
    return out
