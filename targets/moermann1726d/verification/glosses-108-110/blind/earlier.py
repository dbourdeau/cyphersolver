# Point 5 of PROTOCOL.md: places read alike by two earlier blind copies, for the numbers named.
# Usage: python3 -I -B earlier.py BLIND_DIR TARGETS_DIR number ...
import sys, importlib.util
D, T = sys.argv[1], sys.argv[2]
sp = importlib.util.spec_from_file_location('lire159g', f'{D}/lire159g.py'); L = importlib.util.module_from_spec(sp); sp.loader.exec_module(L)
C = f'{T}/torring1726/verification/copies'
SETS = [('Wien 156, batch 1', f'{C}/m2-g1-a.txt', f'{C}/m2-g1-b.txt'), ('Wien 156, batch 2', f'{C}/m2-g2-a.txt', f'{C}/m2-g2-b.txt'), ('Wien 156, batch 3', f'{C}/m2-g3-a.txt', f'{C}/m2-g3-b.txt'),
        ('Wien 156, first test r', f'{C}/r-a.txt', f'{C}/r-b.txt'), ('Wien 156, first test n', f'{C}/n-a.txt', f'{C}/n-b.txt'),
        ('Wien 159', f'{T}/moermann1726c/verification/images-005-243/copies/a.txt', f'{T}/moermann1726c/verification/images-005-243/copies/b.txt')]
SETS += [(f'Wien 161, B{i}', f'{T}/moermann1726e/verification/copies/B{i}-a.txt', f'{T}/moermann1726e/verification/copies/B{i}-b.txt') for i in (1, 2, 3)]
for name, a, b in SETS:
    x, y = L.lire(a), L.lire(b); r = []; tot = 0
    for p in sorted(set(x) | set(y)):
        for u, v in L.aligner(x.get(p, []), y.get(p, [])):
            n = L.commun(u, v)
            if n and L.norm(u[1]) and L.norm(u[1]) == L.norm(v[1]):
                tot += 1
                if n in sys.argv[3:]: r.append(f'{n}={u[1]}|{v[1]} {p}')
    print(name, 'pages', len(set(x) & set(y)), 'read alike', tot, r)
