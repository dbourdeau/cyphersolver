"""Adapter for docs/_replay.py: key_1739.tsv applied to spengler_transcription.txt (decode.py), page side by page side, against
spengler_reading.md. Words are counted over the cipher words of the transcription; the division is ours, not the writer's.

POLYPHONY declares what NOTES.md declares: g/9 (l, g), e/E (v, e), d/D (b, e) and 6/& (s, b) are drawn alike in this hand, y and Y
both serve for m and n, and a sign the image leaves between two shapes ({x/y}) has the value of either. The large round O is
read as o (r). Clear figures and the writer's stops are not compared."""
import csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.modules.pop('decode', None); sys.modules.pop('count', None)
import decode as D  # noqa: E402
import count as K  # noqa: E402
sys.path.remove(HERE)

DIVIDED = True
SOURCES = {'key': 'key_1739.tsv', 'transcription': 'spengler_transcription.txt', 'reading': 'spengler_reading.md'}
POLYPHONY = {}


def _unit(sign):
    u = sign[0] if len(sign) == 1 else '{' + '/'.join(sign) + '}'
    v = D.values(sign)
    if len(v) > 1: POLYPHONY[u] = [x for x in v[1:] if x != '?']
    return u, None if v[0] == '?' else v[0]


def mechanical():
    out = {}
    for ref, signs in K.units():
        out.setdefault(ref.split()[0], []).append([_unit(s) for s in D.signs(signs)])
    return list(out.items())


def reading():
    """The words of spengler_words.tsv, which count.py checks against spengler_reading.md one by one. For the comparison only,
    [...] and [?96] become one hole mark per sign and [?a/b] becomes [a]."""
    out = {}
    for w in csv.DictReader(open(os.path.join(HERE, 'spengler_words.tsv'), encoding='utf-8'), delimiter='\t'):
        r = w['reading']
        if r == '[...]' or not any(c.isalpha() for c in r): r = '#' * len(D.signs(w['signs']))
        elif r.startswith('[?'): r = '[' + r[2:-1].split('/')[0] + ']'
        page = w['ref'].split()[0]
        out[page] = out.get(page, '') + ' ' + r
    return out


mechanical()   # fills POLYPHONY before docs/_replay.py reads it
