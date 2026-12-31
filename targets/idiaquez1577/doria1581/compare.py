"""Descriptive, after the test: the published tables of the cipher Cp.30 against this pair.
python compare.py TARGETS_DIR KEYLIB_DIR    writes comparison.tsv and prints the agreement of the published tables."""
import json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[2])
from keylib import *
T, HERE = Path(sys.argv[1]), Path(__file__).resolve().parent
base, mark, above, word = {}, {}, {}, defaultdict(list)
rd = lambda f: [l.split('\t') for l in (T / f).read_text(encoding='utf8').splitlines() if l.strip() and l[0] != '#']
def code(s):
    s = s.strip('{}').lower() if s[0] == '{' else s
    if re.match(r'^\d+[x*]', s): return s.replace('x', '*')
    if s in ('Ox',): return '0*'
    return s if s[0].isdigit() else '{' + re.sub(r'^([a-z]+)', r'\1}', s.lower())
def add(s, v, src): word[code(s)].append((v, src))
for f in ('key.tsv', 'key-additions.tsv'):
    for c in rd('genova1580/mendoza1581/' + f):
        k, s, v = c[:3]
        if k == 'code': add(s, v, 'mendoza1581' if 'add' in f else 'genova1580')
        else: {'base': base, 'mark': mark, 'sup': above}[k][s] = v
above.update({':': '2', '~': '#'})       # both published: doria1577/key.tsv, mendoza1581/decode.py
for c in rd('idiaquez1577/doria1577/key.tsv'):
    if c[0] == 'word' and c[4] != 'U': add(c[1], c[2], 'doria1577')
for c in rd('idiaquez1577/sfondrato1581/key.tsv'):
    if 'Genoa 1577' not in c[2] and (re.match(r'^\d+x$', c[0]) or re.match(r'^[A-Za-z]{2,}\+?$', c[0]) or c[0] in ('62', '65', '42')) and c[2][:5] != 'added': add(c[0], c[1], 'sfondrato1581')
for c in rd('farnese1580/key.tsv')[1:]:
    if 'Cp.30' not in c[2] and c[1] != '?' and c[0] != '20': add(c[0], c[1], 'farnese1580')
J = json.loads((T / 'idiaquez1577/donjuan/key_frozen.json').read_text(encoding='utf8'))
for k in ('codes', 'words', 'numcodes'):
    for s, v in J[k].items():
        if len(s) > 1 and s != 'd.': add(s, v, 'donjuan')
n = lambda x: fold({'su Magd': 'sumagestad', 'su magestad': 'sumagestad', 'V.S.': 'vuestraseñoria'}.get(x, x))
_, p = build(); rows = []
def row(k, s, ours, pub, note=''):
    vs = {n(v) for v, _ in pub}
    st = 'open' if ours == '?' else 'not found published' if not pub else 'same' if vs == {n(ours)} else 'same as some' if n(ours) in vs else 'different'
    rows.append((k, s, ours, '; '.join(sorted({f'{v} ({x})' for v, x in pub})) or '-', st, note))
NOTE = {'5': 'a doubt of shape: long s or l, read as 5 by the copyists (5| lu, 5. se)', '10': ''}
for k, d in (('base', base), ('mark', mark), ('above', above)):
    for s, v in sorted(p[k].items()):
        if s[0] == '{': row('word', s, v, word.get(s, []), 'training'); continue
        row(k, s, v, [(d[s], 'genova1580')] if s in d else [], NOTE.get(s, ''))
for s, v in sorted(p['word'].items()): row('word', s, v, word.get(s, []), 'training')
for l in (HERE / 'after_test.tsv').read_text(encoding='utf8').splitlines()[2:]:
    s, v, ln, nt = (l.split('\t') + [''])[:4]
    row('word' if s not in ('29', '19') else 'base', s, v, [(base[s], 'genova1580')] if s in ('29', '19') else word.get(s, []), 'after the test, ' + ln + (': ' + nt if nt else ''))
(HERE / 'comparison.tsv').write_text('kind\tsign\tvalue_here\tpublished\tresult\tnote\n' + ''.join('\t'.join(r) + '\n' for r in rows), encoding='utf8')
print(Counter((r[0], r[4]) for r in rows))
for r in rows:
    if r[4] != 'same': print('\t'.join(r))
q = {'base': base, 'mark': mark, 'above': above, 'word': {s: n(v[0][0]) for s, v in word.items() if v}}
L = lines('transcription.txt'); L[0] = (L[0][0], L[0][1][6:])
R = ' '.join(r.split('\t')[1] for r in (Path(sys.argv[2]) / 'reference.txt').read_text(encoding='utf8').splitlines() if r[0] != '#')
i = R.index('dexando de añadir')
out = []
for name, ls, ref in (('all 38 lines', L, R), ('reserved lines', L[26:], R[i:])):
    t = [x for _, r in ls for x in r]; v = decode(t, None, q)
    print(name, len(t), 'signs, without value', sum(x is None for x in v), sorted({a for a, b in zip(t, v) if b is None}), 'agreement', round(agree(fold(''.join('?' if x is None else x for x in v)), fold(ref)), 4))
