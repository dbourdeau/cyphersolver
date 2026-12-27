# build_key.py keys_dir out.tsv : joins the published tables of the same small code (cyphersolver origin/main).
# Base = moermann1726d; numbers absent there are taken from the other tables. Sure = grade A or B (with or without "#3366") in at least one table.
import sys, os
d, out = sys.argv[1:3]
order = ['m1726d', 'm1726e', 'm1726c', 'm1724_149', 'm1724', 'm1726b', 'm1726', 'torring1726', 'm1725b', 'm1725', 'm1720b', 'm1719', 'mirandola1723']
T = {}
for f in order:
    for l in open(os.path.join(d, f + '.tsv'), encoding='utf-8'):
        r = l.rstrip('\n').split('\t')
        if len(r) > 2 and r[0].isdigit():
            T.setdefault(int(r[0]), []).append((f, r[1], r[2]))
with open(out, 'x', encoding='utf-8') as g:
    g.write('number\tvalue\tsure\tsource\tother_values\n')
    for n in sorted(T):
        f, v, _ = T[n][0]
        sure = any(x[2].split()[-1] in 'AB' and x[1] == v for x in T[n] if x[2].strip())
        o = sorted({x[1] for x in T[n]} - {v})
        g.write(f'{n}\t{v}\t{"yes" if sure else "no"}\t{f}\t{"; ".join(o)}\n')
