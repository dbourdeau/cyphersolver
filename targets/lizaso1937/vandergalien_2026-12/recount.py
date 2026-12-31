"""Count of 30 December 2026: groups.tsv (unchanged) with the key sheets that Craig Vander Galien pointed out.

    python recount.py          totals, by month, and the telegrams under 95%
    python recount.py --list   what every changed group becomes

A group moves to "key" when a sheet of the time gives its value:
  list    the printed list of names and places, list_1MMNN.tsv (images 00281-00282)
  letters the second letter alphabet, key_second_alphabet.tsv (image 00287), when its output is the value already in groups.tsv;
          one open group more, T83 ZTWCJWC = LONDON
  copy    89330 = se and 89321 = satisfacer, from two telegrams with their clear copies (AHE 0001/027940, 0001/027942)
The classes of groups.tsv are explained in ../count.py. Main count = key + table + tested. Corrected groups and open groups are not read."""
import csv, collections, glob, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); U = os.path.dirname(H)
def tab(f):
    return list(csv.DictReader((l for l in open(os.path.join(H, f), encoding='utf-8') if not l.startswith('#')), delimiter='\t'))
LIST = {r['group']: r['name'] for r in tab('list_1MMNN.tsv')}
Z2 = {r['cipher']: r['plain'] for r in tab('key_second_alphabet.tsv')}
COPY = {'89330': 'se', '89321': 'satisfacer'}
def letters(s): return re.sub(r'[^A-Z]', '', s.upper())
MONTH = {}
for f in sorted(glob.glob(os.path.join(U, 'transcription_1937-*.txt'))):
    for t in re.findall(r'^## (\S+)', open(f, encoding='utf-8').read(), re.M): MONTH[t] = os.path.basename(f)[14:21]
def new(x):
    g, c = x['group'], x['class']
    if c in ('ours', 'key', 'table'): return c, ''
    if re.fullmatch(r'1\d{4}', g) and g in LIST: return 'list', LIST[g]
    if g in COPY: return 'copy', COPY[g]
    if 'second alphabet' in x['note'] or g == 'ZTWCJWC':
        out = ''.join(Z2.get(k, '?') for k in g[1:].lower())
        if g == 'ZTWCJWC' or (c == 'context' and out == letters(x['value'].split('=')[0])): return 'letters', out
        if c == 'context': return c, 'sheet gives ' + out
    return c, ''
C = collections.defaultdict(collections.Counter); moved = collections.Counter()
for x in csv.DictReader(open(os.path.join(U, 'groups.tsv'), encoding='utf-8'), delimiter='\t'):
    if x['class'] in ('clear', 'struck'): continue
    n, v = new(x); C[x['tel']][n] += 1
    if n != x['class']: moved[(x['class'], n)] += 1
    if '--list' in sys.argv and (n != x['class'] or v): print(x['tel'], x['group'], x['class'], '->', n, v, sep='\t')
def share(c):
    n = sum(c.values()); r = n - c['context'] - c['ours'] - c['open']; return r, n
P = collections.defaultdict(collections.Counter)
for t, c in C.items():
    for k in ('all', MONTH[t if t in MONTH else f'T{int(t[1:]):03d}']): P[k].update(c)
for k in sorted(P):
    r, n = share(P[k]); print(f"{k:8s} {r:6d} of {n:6d} = {r / n:.1%}   context {P[k]['context']}, corrected {P[k]['ours']}, open {P[k]['open']}")
for (a, b), n in sorted(moved.items()): print(f'  {a} -> {b}: {n}')
low = [(t, *share(c)) for t, c in C.items() if share(c)[0] / share(c)[1] < .95]
hard = [(t, r, n) for t, r, n in low if not (n < 40 and n - r <= 2)]
print(len(C), 'telegrams with code;', len(C) - len(low), 'at 95% or more;', len(low) - len(hard), 'under it, short, with at most two holes;', len(hard), 'under it:')
print(' ', ', '.join(f'{t} {r}/{n}' for t, r, n in hard))
