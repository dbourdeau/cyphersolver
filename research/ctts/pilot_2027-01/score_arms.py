"""Score every arm on lines 7-12.  python score_arms.py   -> scores.tsv

refs/ are Lasry's transcriptions. refs_own/ are this project's earlier ones, made with the decipherment in view and not
checked by an outside person: reported apart, never pooled with the first three.
"""
import re
from pathlib import Path
from score import learn, errors, rate, interval, read
H = Path(__file__).parent; T = H.parents[2] / 'targets'; O = H / 'refs_own'; O.mkdir(exist_ok=True)
v = []
for l in open(T / 'visconti1529/fr3045_f28_tokens.txt', encoding='utf-8'):
    m = re.match(r'L(\d\d) (.*)', l)
    if m and int(m[1]) <= 12: v.append([t.rsplit('=', 1)[0].replace(' ', '_') for t in m[2].split()])
m = [l.split() for l in open(T / 'mercoeur1587/f78_labels.txt', encoding='utf-8') if l.strip() and l[0] != '#']
m = (m[:4] + [m[4] + m[5]] + m[6:])[:12]         # rows 5 and 6 are one manuscript line, broken by clear text
for n, L in (('visconti', v), ('mercoeur', m)):
    (O / f'{n}.txt').write_text('\n'.join(' '.join(x) for x in L) + '\n', encoding='utf-8', newline='\n')
out = ['document\tarm\twrong\tmissing\textra\tsigns\terror_pct']; R = {}
for d in ('saintluc', 'esp318', 'sabran', 'mercoeur', 'visconti'):
    f = H / 'refs' / f'{d}.txt'; ref = read(f if f.exists() else O / f'{d}.txt')[6:12]
    for a in 'ABCD':
        hyp = read(H / 'arms' / f'{d}_{a}.txt'); r = R[d, a] = errors(ref, hyp, learn(ref, hyp))
        w, mi, e, n = (sum(x[i] for x in r) for i in range(4)); out.append(f'{d}\t{a}\t{w}\t{mi}\t{e}\t{n}\t{100 * rate(r):.1f}')
for name, D in (('pooled, Lasry reference', ('saintluc', 'esp318', 'sabran')), ('pooled, own reference', ('mercoeur', 'visconti'))):
    S = {a: sum((R[d, a] for d in D), []) for a in 'ABCD'}
    for a in 'ABCD':
        w, mi, e, n = (sum(x[i] for x in S[a]) for i in range(4)); out.append(f'{name}\t{a}\t{w}\t{mi}\t{e}\t{n}\t{100 * rate(S[a]):.1f}')
    for x, y in ('DC', 'BD', 'BC', 'BA'):
        lo, hi = interval(S[x], S[y]); out.append(f'{name}\t{x} minus {y}\t\t\t\t\t{100 * (rate(S[x]) - rate(S[y])):+.1f} ({100 * lo:+.1f} to {100 * hi:+.1f})')
(H / 'scores.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n'); print('\n'.join(out))
