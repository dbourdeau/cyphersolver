# writes transcription/minutes.txt and decryption/minutes.txt from the two copies, the selection and the settled lines
# usage: ecrire137.py corpus key selection c1 c2 settled additions outdir mesure137.py
import sys, importlib.util
from collections import Counter
corpus, key, sel, c1, c2, arb, ext, out = sys.argv[1:9]
s = importlib.util.spec_from_file_location('m', sys.argv[9]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
rd = lambda f: [l.rstrip('\n').split('\t') for l in open(f, encoding='utf-8') if l.strip() and l[0] != '#']
K = {r[0]: r[1] for r in rd(key)[1:]}; X = {r[0]: r[1] for r in rd(ext)[1:]}; A = {r[0]: r[1] for r in rd(arb)}
lit = lambda f: {l.split(':', 1)[0].strip(): l.split(':', 1)[1].strip() for l in open(f, encoding='utf-8') if ':' in l}
a, b = lit(c1), lit(c2)
DATE = [('013', '014', 'draft, date on image 015 left: 22 June 1720?'), ('015', '016', 'draft, date on image 020: 19 January 1720?'), ('022', '025G', 'draft, 9 December 1719'), ('025D', '026', 'draft of a postscript, 13 July 1720'), ('030', '031', 'draft, 24 July 1720'), ('032', '032', 'draft, about 6 August 1720'), ('034', '034', 'letter from Munich, August 1720, repeating 032; not in the measure'), ('036', '036', 'margin of a postscript, August 1720'), ('042', '042', 'letter from Munich, 12 December 1719, repeating 046; not in the measure'), ('046', '046', 'draft, 5 December 1719'), ('056', '056', 'letter from Munich, 29 July 1720'), ('071', '073', 'draft, 27 July 1720')]
def date(v):
    for x, y, d in DATE:
        if x <= v and v[:len(y)] <= y: return d
L = [(r[0], r[1]) for r in rd(sel)] + [('034-a.2', '034-a.2'), ('034-a.3', '034-a.3'), ('042-a.2', '042-a.2')]
L.sort(key=lambda z: z[0][:3] + {'G': '1', 'D': '2'}.get(z[0][3], '0'))
T, D, last, N, seen, R = [], [], None, Counter(), Counter(), set()
for i, j in L:
    v = i.split('-')[0]; rep = v in ('034', '042')
    if i in A: toks = A[i].split(); fl = '(settled)'
    else:
        r = m.accorde(m.jetons(a[i]), m.jetons(b[j]) if j != '-' else []); fl = ''
        toks = ['#' if t == '#' else '[?]' if t is None else t for t in r]
        if '[?]' in toks: fl = f'(copies: {a[i]} | {b[j]})'
    if v != last:
        side = {'G': ' left', 'D': ' right'}.get(v[-1], ''); T.append(f'\n# image {v[:3]}{side}, {date(v)}'); D.append(T[-1]); last = v
    toks = [t for q, t in enumerate(toks) if not (t == '#' and q and toks[q-1] == '#')]
    if toks == ['#']: continue
    T.append(f'{i}: ' + ' '.join('{...}' if t == '#' else t for t in toks) + ('   # ' + fl if fl else '')); o = []
    for t in toks:
        q = t.rstrip('?'); d = '?' if t != q and t != '[?]' else ''
        if t == '#': o.append('{...}'); continue
        kind = 'open' if t == '[?]' else 'added' if q in X else 'published' if q in K else 'novalue'
        o.append('[?]' if kind == 'open' else f'<{X[q]}>{d}' if kind == 'added' else K[q] + d if kind == 'published' else f'[{q}]{d}')
        if rep: N['repeat'] += 1; continue
        N[kind] += 1; R.add(q) if kind != 'open' else None
        if kind in ('added', 'novalue'): seen[q] += 1
    D.append(f'{i}: ' + ' '.join(o))
open(out + '/transcription/minutes.txt', 'w', encoding='utf-8').write('# Numbers of the enciphered passages, BayHStA, Gesandtschaft Wien 137. 013D-a.2 = image 013, right page (D; G = left; no letter = one page), strip a, line 2.\n# {...} = words in clear, not transcribed; ? = doubtful; [?] = not settled. The lying knot of two loops is written 8 (see NOTES.md).\n' + '\n'.join(T) + '\n')
open(out + '/decryption/minutes.txt', 'w', encoding='utf-8').write('# Unedited output of the key. Plain = value of targets/mirandola1723/key.tsv, unchanged; <x> = value added here (key-additions.tsv, grade D); [n] = number without value; [?] = number not settled; ? = number doubtful; {...} = words in clear, not transcribed.\n' + '\n'.join(D) + '\n')
print(dict(N), 'total', sum(v for k, v in N.items() if k != 'repeat'), 'distinct', len(R)); print({k: v for k, v in seen.items() if k in X}); print('no value', {k: v for k, v in seen.items() if k not in X})
