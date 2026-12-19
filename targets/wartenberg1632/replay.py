"""Hohenzollern to Wartenberg, Munich, 26 Feb 1632 (catalogue 601). Apply the rebuilt key to the transcription.
Run directly to audit the reading, the counts and decryption.tsv: python replay.py [--write]"""
import csv
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parent
DOC = 'f493r'
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.txt'}


def text(name):
    return (ROOT / name).read_text(encoding='utf-8')


def table():
    return {r['sign']: [r['letter']] + r['also'].split() for r in csv.DictReader(text('key.tsv').splitlines(), delimiter='\t')}


def fold1(c):
    return ''.join(ch for ch in unicodedata.normalize('NFD', c) if ch.isascii())


# Several signs stand for two or three letters (key.tsv, column "also"); the first value is the key output.
POLYPHONY = {s: sorted({fold1(v) for v in vals[1:]} - {fold1(vals[0])}) for s, vals in table().items() if len(vals) > 1}
POLYPHONY = {s: v for s, v in POLYPHONY.items() if v}


def cipher_words():
    """[(line, word)] in order; a word ending in | is joined to the first word of the next line."""
    out, carry = [], None
    for s in text('transcription.txt').splitlines():
        if not s.strip() or s.startswith('#'):
            continue
        label, rest = s.split(' ', 1)
        toks = [t for t in re.sub(r'\{[^}]*\}', ' ', rest).split()]
        for i, t in enumerate(toks):
            if carry is not None:
                t, lab = carry[1] + t, carry[0] + '-' + label[1:]
                carry = None
            else:
                lab = label
            if t.endswith('|'):
                carry = (lab, t[:-1])
                continue
            out.append((lab, t))
    assert carry is None
    return out


def mechanical():
    key = table()
    return [(DOC, [[(s, None if s == '?' else key[s][0]) for s in w] for _, w in cipher_words()])]


def spans():
    return re.findall('⟦([^⟧]+)⟧', text('reading.txt'))


def reading():
    return {DOC: ' '.join(spans())}


def words():
    """(word, hole) for every cipher word of the reading; a word with a supplied letter in [ ] is a hole."""
    return [(w, '[' in w) for sp in spans() for w in sp.split()]


def audit(write=False):
    key = table()
    cw = cipher_words()
    ws = words()
    assert len(cw) == len(ws), (len(cw), len(ws))
    rows = []
    for (lab, c), (w, hole) in zip(cw, ws):
        out = ''.join('?' if s == '?' else key[s][0] for s in c)
        plain = re.sub(r'[^\w?]', '', unicodedata.normalize('NFD', w.lower()).replace('[', '').replace(']', ''))
        plain = ''.join(ch for ch in plain if ch.isascii())
        assert len(plain) == len(c), (lab, c, w)
        for s, p in zip(c, plain):
            ok = s == '?' or p in {fold1(v) for v in key[s]}
            assert ok or hole, (lab, c, w, s, p)
        rows.append(f'{lab}\t{c}\t{out}')
    data = '\n'.join(['line\tcipher\tkey output (first value of each sign; see key.tsv for signs with two or three values)'] + rows) + '\n'
    if write:
        (ROOT / 'decryption.tsv').write_text(data, encoding='utf-8', newline='\n')
    else:
        assert text('decryption.tsv') == data, 'decryption.tsv'
    n, holes = len(ws), sum(h for _, h in ws)
    print(len(cw), 'cipher words,', n - holes, 'sure, holes =', holes, [w for w, h in ws if h])
    if not write:
        t = json.loads(text('profile.json'))['outcome']['texts'][0]
        assert (t['cipher_words'], t['holes'], t['read_share']) == (n, holes, round((n - holes) / n, 4))


if __name__ == '__main__':
    import sys
    audit(write='--write' in sys.argv)
