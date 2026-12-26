# compter.py : lecture/source.txt contre les deux textes figes et les cles.
# Usage : python3 -I -B outils/compter.py fige1.txt fige2.txt source.txt cle1721.tsv table1707.tsv
import re, csv, math, sys
F1, F2, S, K1, K2 = sys.argv[1:]
def tab(f, ok): return {int(r[0].strip('_')) for r in csv.reader(open(f, encoding='utf-8'), delimiter='\t') if r and r[0].strip('_').isdigit() and r[2] in ok}
K = tab(K1, 'AB'); D = tab(K2, ('both',)); PERS = {750, 762, 788}   # glose ou phrase parallele
PG = {'090': 'L1', '091': 'L1', '247': 'M1', '248G': 'M1', '043': 'L2', '248D': 'E', '249': 'E', '250': 'M2', '251': 'M3', '252': 'M3', '253': 'M3', '254': 'M3', '255': 'M4', '256': 'M4', '257': 'M4', '258': 'M4', '259': 'M4', '260': 'M4', '261': 'M5', '262': 'M5'}
T, mark, seen = {}, {}, set()
for f in (F1, F2):
    for l in open(f, encoding='utf-8'):
        if l[0] == '#' or l.startswith('319'): continue
        r, t = l.split(' ', 1); p = PG.get(r[:4]) or PG[r[:3]]
        t = re.sub(r'\[struck:(\{[^}]*\}|[^\]{}])*\]', ' ', t); t = re.sub(r'\{[^}]*\}', ' ', t)
        for x in re.findall(r'\d[\d_]*!?', t):
            key = (p, r[:3] in ('091', '248') and p in ('L1', 'M1'))
            T.setdefault(p, []).append(x.strip('!')); mark.setdefault(p, []).append('!' in x)
# 090 est dans le second fichier mais precede 091
def tourner(p, n): T[p] = T[p][n:] + T[p][:n]; mark[p] = mark[p][n:] + mark[p][:n]
tourner('L1', 50)
rows = [l.rstrip('\n').split(' ', 5) for l in open(S, encoding='utf-8') if l[0] != '#']
f = lambda a, b: f'{a}/{b} ({math.floor(1000*a/b)/1000:.3f})'
tot, tous = {}, []
for r in rows: tot.setdefault(r[0], []).append(r)
for p, R in tot.items():
    seq = [n for r in R for n in r[1].split('.')]; assert seq == T[p], (p, [(i, a, b) for i, (a, b) in enumerate(zip(seq, T[p])) if a != b][:3], len(seq), len(T[p]))
    i = 0
    for r in R:
        ns = r[1].split('.'); m = any(mark[p][i:i+len(ns)]); i += len(ns)
        if r[3] == 'S': assert not m and all(int(n) in K or int(n) in D or int(n) in PERS for n in ns), r
def ligne(nom, R):
    n = len(R); S_ = [r for r in R if r[3] == 'S']; P_ = [r for r in R if r[3] == 'P']; per = [r for r in R if len(r) > 4 and r[4] == 'person']
    ctx = [r for r in P_ if 'context only' in r[-1]]; npr = [r for r in P_ if r in per]; M = [r for r in R if r not in per]
    k = sum(r[3] == 'S' and all(int(x) in K or int(x) in (750, 762) for x in r[1].split('.')) for r in R)
    print(f"{nom}: words {n}, of them persons {len(per)}; sure {f(len(S_), n)}; probable {len(P_)}; open {n-len(S_)-len(P_)}; sure or probable {f(len(S_)+len(P_), n)}; the same with names known from the context alone counted open {f(len(S_)+len(P_)-len(ctx), n)}; with every probable name counted open {f(len(S_)+len(P_)-len(npr), n)}; sure with torring1721 alone {f(k, n)}" + (f"; persons left out: sure {f(sum(r[3]=='S' for r in M), len(M))}, sure or probable {f(sum(r[3]!='O' for r in M), len(M))}" if M else ''))
for p, R in tot.items(): ligne(p, R)
ligne('all', rows)
