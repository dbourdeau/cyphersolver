"""Adapter for docs/_replay.py: key_1739.tsv applied to the three transcriptions (decode.py), page side by page side,
against the readings. The writer spaced his words, so words are counted over cipher words (DIVIDED).

POLYPHONY declares what the notes declare: in this hand y and Y (m, n), & (b, s) and E (e, c) are each one sign with two
values (key_1739_notes.md 1 and 6), and a sign the image leaves between two shapes ({x/y} in the transcription) has the
value of either shape. Clear figures are not compared."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as D  # noqa: E402
sys.path.remove(HERE)

DIVIDED = True
SOURCES = {'key': 'key_1739.tsv', 'transcription': [f'{d}_transcription.txt' for d in D.DOCS],
           'reading': [f'{d}_reading.md' for d in D.DOCS]}
POLYPHONY = {'y': ['n'], 'Y': ['m'], '&': ['s'], 'E': ['c']}


def _unit(s):
    if isinstance(s, list):
        u = '{' + '/'.join(s) + '}'
        vals = [D.value(x) for x in s]
        POLYPHONY.setdefault(u, sorted(set(vals[1:]) - {vals[0]}))
        return u, None if vals[0] == '?' else vals[0]
    v = D.value(s)
    return s, None if v == '?' else v


def mechanical():
    out = {}
    for doc in D.DOCS:
        for ref, qty, toks in D.lines(doc):
            label = f'{doc} {ref.split()[0]}'
            for k in D.cipher_tokens(doc, toks):
                out.setdefault(label, []).append([_unit(s) for s in D.signs(toks[k])])
    return list(out.items())


def _forms(doc):
    """For the comparison only: a hole [...] becomes one hole mark per letter of the key output, and a probable word
    [?a/b] becomes [a], so that the alignment does not borrow letters from the words around a hole."""
    import csv
    rows = list(csv.DictReader(open(os.path.join(HERE, f'{doc}_words.tsv'), encoding='utf-8'), delimiter='\t'))
    return iter([(w, r) for r in rows for w in r['reading'].replace('_', ' ').split()])


def _swap(tok, row):
    bare = tok.rstrip(';:')
    if bare == '[...]': return '#' * max(1, len(''.join(c for c in row['key_output'] if c.isalpha())))
    if bare.startswith('[?'): return '[' + bare[2:-1].split('/')[0] + ']'
    return bare


def reading():
    out = {}
    for doc in D.DOCS:
        forms = _forms(doc)
        label = None
        for l in open(os.path.join(HERE, f'{doc}_reading.md'), encoding='utf-8'):
            if l.startswith('## '): label = f'{doc} {l[3:].strip()}'; out[label] = ''; continue
            if l.startswith('#') or not l.strip() or label is None: continue
            for tok in l.split():
                if re.fullmatch(r'[\d/½¾¼:()\[\]]+', tok.rstrip(';:')): continue
                w, row = next(forms)
                assert w == tok.rstrip(';:'), (doc, w, tok)
                out[label] += ' ' + _swap(tok, row)
    return out


mechanical()   # fills POLYPHONY with the braced signs before docs/_replay.py reads it
