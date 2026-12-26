# gloses3.py copieA copieB cle.tsv [ajouts.tsv]  (protocole 3)
import sys, os, re, random, difflib, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import *
def lire(f):
    """liste de nombres et liste d'unites (indices, glose)"""
    N, U = [], []
    def rang(l):   # v2 : pages remises dans le meme ordre (la copie B a ete ecrite a l'envers)
        m = re.match(r'(\d+)([GD])\.(\d+)', l); return (int(m[1]), 'GD'.index(m[2]), int(m[3])) if m else (0, 0, 0)
    for l in sorted(open(f, encoding='utf-8'), key=rang):
        if l[0] == '#' or ':' not in l: continue
        t = re.sub(r'\{[^}]*\}|\[barre:[^\]]*\]', ' ', l.split(':', 1)[1])
        for m in re.finditer(r'\[([\d\s,?w]+)\]\s*=\s*(\S+)|([\dw?]+),?(?:=(\S+))?', t):
            ns = (m[1] or m[3]); ns = [re.sub(r'\D', '', x.replace('w', '8')) for x in ns.replace(',', ' ').split()]; ns = [x for x in ns if x]
            if not ns: continue
            i = len(N); N += ns; g = m[2] or m[4]
            if g and norm(g.replace('?', '')): U.append((list(range(i, len(N))), norm(g)))
    return N, U
def main():
    (na, ua), (nb, ub) = lire(sys.argv[1]), lire(sys.argv[2])
    bl = difflib.SequenceMatcher(None, na, nb, autojunk=False).get_matching_blocks()
    ia, ib = {i+k for i, j, n in bl for k in range(n)}, {j+k for i, j, n in bl for k in range(n)}
    k = cle(sys.argv[3])
    if len(sys.argv) > 4:
        for r in csv.reader(open(sys.argv[4], encoding='utf-8'), delimiter='\t'):
            if r[0].isdigit(): k[int(r[0])] = norm(r[1])
    E = [[([int(N[i]) for i in u], g) for u, g in U if all(i in ok and int(N[i]) in k for i in u)] for N, U, ok in ((na, ua, ia), (nb, ub, ib))]
    def sc(k):
        o = []
        for e in E:
            s = t = 0
            for ns, g in e:
                v = ''.join(k[n] for n in ns); s += 2*sum(b.size for b in difflib.SequenceMatcher(None, g, v, autojunk=False).get_matching_blocks()); t += len(g)+len(v)
            o.append(s/max(t, 1))
        return sum(o)/2
    ks = sorted(k); r = random.Random(1); T = []
    for _ in range(200):
        v = [k[x] for x in ks]; r.shuffle(v); T.append(sc(dict(zip(ks, v))))
    n = min(sum(len(u) for u, g in e) for e in E); v = sc(k)
    print(f'nombres {len(na)} / {len(nb)}, communs {len(ia)} ; unites glosees {len(ua)} / {len(ub)}, retenues {len(E[0])} / {len(E[1])}, nombres retenus {sum(len(u) for u,g in E[0])} / {sum(len(u) for u,g in E[1])} ; accord {v:.4f} ; meilleur temoin {max(T):.4f} ;', 'NON CONCLUANT' if n < 40 else 'REUSSITE' if v >= .85 and v >= max(T)+.3 else 'ECHEC')
    if len(sys.argv) > 4 or '-v' in sys.argv:
        pass
    for ns, g in E[0]:
        v = ''.join(k[n] for n in ns)
        if v != g: print('  ', '.'.join(map(str, ns)), 'glose', g, '/ cle', v)
if __name__ == '__main__': main()
