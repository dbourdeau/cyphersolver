"""maderistas-1911 — measure_0912 : fiches d'archive 1557.1 appliquées telles quelles (SELECTION-0912.tsv) aux télégrammes UNAM.
python3 measure_0912.py <lexique es.json.gz> <cle_dir> <SELECTION-0912.tsv> <T-0912-arbitre.txt>
Statistique = car (measure2.py, mêmes fonctions). Témoins : 200 permutations des valeurs de la clé (graine 1462).
PASS : car(H) >= 0,85 ET >= max témoin + 0,30 (H = toutes les lettres chiffrées des pièces retenues)."""
import sys, os, re, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure2 as M

lex = M.load_lex(sys.argv[1])
sel = {}
for l in open(sys.argv[3], encoding='utf-8'):
    if l.strip() and not l.startswith('#'):
        p = l.rstrip('\n').split('\t'); sel[p[0]] = p[1]
def key(f):
    t = json.load(open(os.path.join(sys.argv[2], f), encoding='utf-8')); m = {}
    for ri, g in enumerate(t['rows']):
        for rl in g:
            for ci, cl in enumerate(t['cols']):
                v = t['body'][ri][ci]
                if v: m[rl + cl] = v.lower()
    return ('tab', m)
docs = {}
for l in open(sys.argv[4], encoding='utf-8'):
    pid, txt = l.rstrip('\n').split('\t')
    docs[pid] = [(w, i) for i, span in enumerate(txt.split('|')) for w in span.split()]
def nrm(s): return ''.join(c if c == '?' else (M.norm(c) or '?') for c in s)
def score(pid, k):
    s = nrm(M.decode(docs[pid], k).replace(' ', ''))
    return M.coverage(s, lex), len(s), M.decode(docs[pid], k)
rng = random.Random(1462)
keys = {pid: key(f) for pid, f in sel.items()}
tot = cov = 0
for pid in docs:
    c, n, d = score(pid, keys[pid]); tot += n; cov += c
    print(f'H {pid}\t{sel[pid]}\tn={n}\tcar={c/n:.3f}\t{d}')
real = cov / tot
ctrl = []
for _ in range(200):
    c2 = n2 = 0
    for pid in docs:
        c, n, _d = score(pid, M.shuffled(keys[pid], rng)); c2 += c; n2 += n
    ctrl.append(c2 / n2)
mx = max(ctrl)
print(f'AGREGAT n={tot} car={real:.3f} temoins max={mx:.3f} moy={sum(ctrl)/200:.3f} marge={real-mx:+.3f}')
print('VERDICT', 'VALIDEE' if real >= 0.85 and real >= mx + 0.30 and tot >= 300 else 'NON VALIDEE')
