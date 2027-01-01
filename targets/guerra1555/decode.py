#!/usr/bin/env python3
"""The Council of War's account of the New Spain money of 1555 (AGS, GYM,LEG,19, f. 118). Standard library only.
python decode.py   reads segmentation.txt (word=signs), writes transcription.txt (signs only), decryption.txt (key.tsv over the signs, one by one,
                   nothing corrected), words.tsv, validation.tsv (sign TAB value, for docs/_validate.py) and COUNT.txt; checks that the key gives every word not marked ?, and that the sums add up.
In that check u = v, i = j = y, c = ç, n = m before b and p, and a double letter counts as a single one."""
import collections, re, unicodedata
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = collections.defaultdict(dict)
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    k, s, v, st = l.split('\t')[:4]
    KEY[k][s] = (v, st)


def dec(t):
    for k in ('word', 'null', 'bare'):
        if t in KEY[k]:
            return ('', 'C') if k == 'null' else KEY[k][t]
    (b, s1), (m, s2) = KEY['base'][t[:-1]], KEY['mark'][t[-1]]
    return b + m, max(s1, s2)


def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha())
    s = re.sub(r'm(?=[bp])', 'n', s.replace('v', 'u').replace('j', 'i').replace('y', 'i'))
    return re.sub(r'(.)\1+', r'\1', s)


CLEAR = re.compile(r'\{[^}]*\}')
lines = [l.split(None, 1) for l in (H / 'segmentation.txt').read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#']
tr, words, bad, carry, nulls = [], [], 0, [], 0
for at, body in lines:
    clear = ' '.join(CLEAR.findall(body))
    row, nxt = list(carry), []
    body = CLEAR.sub(' ', body)
    for w in re.split(r'\s/(?=\s|$)', body):
        if not w.strip():
            continue
        name, signs = w.strip().split('=', 1)
        if name == '-':
            row += signs.split()
            nulls += 1
            continue
        here, _, over = signs.partition('|')
        row += here.split()
        nxt += over.split()
        s = here.split() + over.split()
        txt = ''.join(dec(t)[0] for t in s)
        cls = 'probable' if name[0] == '?' else 'sure'
        name = name.lstrip('?').replace('_', ' ')
        if cls == 'sure' and norm(txt) != norm(name):
            print('CHECK', at, name, s, txt)
            bad += 1
        words.append((at, name, ' '.join(s), txt, cls))
    carry = nxt
    tr.append((at, clear, row))
assert not carry
(H / 'transcription.txt').write_text('# AGS, GYM,LEG,19, f. 118 (PARES 4735509, images 366-369). Cipher signs only, one manuscript line per line; written by decode.py from segmentation.txt.\n'
    '# {clear text of the margin}. The names of the signs are explained in controls/SHAPES.txt.\n'
    + ''.join(f"{a} {c + ' ' if c else ''}{' '.join(r)}\n" for a, c, r in tr), encoding='utf-8', newline='\n')
(H / 'decryption.txt').write_text('# key.tsv over transcription.txt, sign by sign, nothing corrected. (h:) = a cancelled sign, no value.\n'
    + ''.join(f"{a}\t{' '.join(dec(t)[0] or '(' + t + ')' for t in r)}\n" for a, c, r in tr), encoding='utf-8', newline='\n')
(H / 'words.tsv').write_text('place\tword\tsigns\tkey_gives\tclass\n' + ''.join('\t'.join(w) + '\n' for w in words), encoding='utf-8', newline='\n')
(H / 'validation.tsv').write_text('# model: es-modern\n# source: transcription.txt and key.tsv, written by decode.py\n# note: most signs are syllables; h: is a cancelled sign (-). es-modern, because the texts of es-golden-age could not be fetched here\n'
    + ''.join(f"{t}\t{dec(t)[0].lower().replace(' ', '') or '-'}\n" for _, _, r in tr for t in r), encoding='utf-8', newline='\n')

NUM = dict(dos=2, tres=3, quatro=4, seys=6, ocho=8, diez=10, doze=12, treze=13, catorze=14, veynte=20, treynta=30, cinco=5)
TEN = {'cinco', 'quatro', 'seys'}
SUM = [('1.07', 14), ('1.09', 3), ('1.11', 13), ('1.14', 25), ('1.16', 4), ('1.17', 3), ('1.18', 2), ('1.19', 2), ('1.22', 2), ('1.25', 36), ('T', 104),
       ('2.01', 8), ('2.05', 4), ('2.08', 8), ('2.11', 4), ('2.13', 6), ('2.18', 24), ('2.21', 30), ('T', 188), ('3.02', 12), ('3.10', 4), ('3.13', 6), ('T', 210)]
tot, out = 0, []
for at, want in SUM:
    if at == 'T':
        assert tot == want, (tot, want)
        out.append(f'   page total: {tot} = {want} in the margin')
        continue
    ws = [w[1] for w in words if w[0] == at]
    i = next(i for i, w in enumerate(ws) if w in NUM and (i == 0 or ws[i - 1] not in ('de', 'menester')) or w == 'doze')
    v = NUM[ws[i]]
    if v in (20, 30) and ws[i + 1] == 'y' and ws[i + 2] in TEN:
        v += NUM[ws[i + 2]]
    tot += v
    assert v == want, (at, ws, v, want)
    out.append(f'{at}  {v},000 in cipher = {want} U in the margin')
n = sum(len(r) for _, _, r in tr)
c = collections.Counter(w[4] for w in words)
assert sum(len(w[2].split()) for w in words) + nulls == n
msg = (f"{n} signs, {len(set(t for _, _, r in tr for t in r))} different; {len(words)} cipher words: sure {c['sure']} ({c['sure'] / len(words):.1%}), "
       f"probable {c['probable']}; cancelled signs {nulls}\n20 sums spelled out in cipher against the figures in the margin:\n" + '\n'.join(out))
(H / 'COUNT.txt').write_text(msg + '\n', encoding='utf-8', newline='\n')
print(msg, '\nmismatches', bad)
