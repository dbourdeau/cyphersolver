"""Compare blind_transcription.txt (this check) with the committed transcription rows used by the key.
Usage: python compare.py <beling dir> <blind file>   -> prints per-line differences and totals."""
import sys, difflib, collections
from pathlib import Path
B = Path(sys.argv[1]); MINE = Path(sys.argv[2])
SRC = [('transcription/round1_catalogue/f406r_cipher.tsv', '406r', 13), ('transcription/round1_catalogue/f406v_cipher.tsv', '406v', 1),
       ('transcription/round1_catalogue/f410r_cipher.tsv', '410r', 10), ('transcription/round2/f406v_411v_cipher.tsv', '406v', 21),
       ('transcription/round2/f406v_411v_cipher.tsv', '411v', 1), ('transcription/round2/f410v_cipher.tsv', '410v', 1),
       ('transcription/round2/f411r_cipher.tsv', '411r', 1)]
# own shape names -> catalogue name used for comparison (declared before comparing)
MAP = {'Lam2': 'Lambda', '9g': '9', 'II_l': 'II'}
def sign(t):
    if t in ('[?]', '?'): return None
    t = t.split('|')[0]
    if t.startswith('-') and len(t) > 1: return ''
    for p in ('m:', '#', '^'):
        if t.startswith(p) and len(t) > len(p): t = t[len(p):]
    if t.endswith('?') and len(t) > 1: t = t[:-1]
    return MAP.get(t, t)
def rows(path, page, first):
    out = {}
    for r in path.read_text(encoding='utf-8').splitlines():
        if not r.strip() or r.startswith('#'): continue
        p = r.split('\t')
        if len(p) < 3 or p[0].strip() != page: continue
        d = ''.join(c for c in p[1] if c.isdigit())
        if not d or (int(d) < first and not (page == '406r' and int(d) == 13)): continue
        out[(page, int(d))] = [s for s in (sign(x) for x in p[2].split()) if s != '']
    return out
theirs = {}
for f, pg, fl in SRC: theirs.update(rows(B / f, pg, fl))
mine = {}
for r in MINE.read_text(encoding='utf-8').splitlines():
    if r.startswith('#') or not r.strip(): continue
    p = r.split('\t'); mine[(p[0], int(p[1]))] = [s for s in (sign(x) for x in p[2].split()) if s != '']
conf = collections.Counter(); tot = eq = 0; nd = 0
order = lambda k: (['406r','406v','410r','410v','411r','411v'].index(k[0]), k[1])
for k in sorted(set(mine) | set(theirs), key=order):
    a, b = mine.get(k, []), theirs.get(k, [])
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    tot += max(len(a), len(b)); m = sum(x.size for x in sm.get_matching_blocks()); eq += m
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        nd += 1
        A, Bt = ' '.join(str(x) for x in a[i1:i2]) or '-', ' '.join(str(x) for x in b[j1:j2]) or '-'
        conf[(A, Bt)] += 1
        print(f'{k[0]}\t{k[1]}\t{i1}\t{A}\t{Bt}\t{" ".join(map(str,a[max(0,i1-2):i1]))} [ ] {" ".join(map(str,a[i2:i2+2]))}')
    if not a or not b: print(f'# line {k} only in', 'theirs' if b else 'mine')
print(f'# lines mine {len(mine)} theirs {len(theirs)}; signs aligned {tot}; equal {eq} ({eq/tot:.3f}); difference spans {nd}')
print('# commonest pairs (mine -> theirs):')
for (x, y), n in conf.most_common(60): print(f'#  {n:3d}  {x}  ->  {y}')
