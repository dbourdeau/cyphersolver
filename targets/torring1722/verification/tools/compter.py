# compter.py : lecture/source.txt contre le texte fige et les cles. Usage : python3 -I -B outils/compter.py
import os, re, csv, math
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tab(f, ok): return {int(r[0]) for r in csv.reader(open(H+f, encoding='utf-8'), delimiter='\t') if r and r[0].isdigit() and r[2] in ok}
K = tab('/corpus/cle-torring1721.tsv', 'AB'); D = tab('/corpus/dalonne-scan094.tsv', ('both',))
T = {'A': [], 'B': []}; mark = {'A': [], 'B': []}
for l in open(H+'/fige/wien143.txt', encoding='utf-8'):
    if l[0] == '#': continue
    r, t = l.split(' ', 1); p = 'A' if r.startswith('091') else 'B'
    t = re.sub(r'\[struck:[^\]]*\]', ' ', re.sub(r'\{[^}]*\}', '{}', t)).replace('[added:', ' ').replace(']', ' ')
    for x in re.findall(r'\d+!?', t): T[p].append(x.strip('!')); mark[p].append('!' in x)
rows = [l.rstrip('\n').split(' ', 5) for l in open(H+'/lecture/source.txt', encoding='utf-8') if l[0] != '#']
f = lambda a, b: f'{a} of {b} ({math.floor(1000*a/b)/1000:.3f})'
tot = []
for p, nom in (('A', 'letter, 11 January 1722'), ('B', 'minute, 15 April 1722, first page')):
    R = [r for r in rows if r[0] == p]; seq = [n for r in R for n in r[1].split('.')]
    assert seq == T[p], [(i, a, b) for i, (a, b) in enumerate(zip(seq, T[p])) if a != b][:3]
    i = 0
    for r in R:
        ns = r[1].split('.'); m = any(mark[p][i:i+len(ns)]); i += len(ns)
        if r[3] == 'S': assert not m and all(int(n) in K or int(n) in D for n in ns), r
    tot.append((nom, R))
tot.append(('both', rows))
for nom, R in tot:
    c = {k: sum(r[3] == k for r in R) for k in 'SPO'}; pers = [r for r in R if len(r) > 4 and r[4] == 'person']; N = [r for r in R if r not in pers]
    s1 = sum(r[3] == 'S' and all(int(n) in K for n in r[1].split('.')) for r in R)
    print(f"{nom}: {len(R)} enciphered words; sure {f(c['S'], len(R))}, probable {c['P']}, open {c['O']}; sure or probable {f(c['S']+c['P'], len(R))}; sure with the key of torring1721 alone {f(s1, len(R))}; persons left out: sure {f(sum(r[3]=='S' for r in N), len(N))}, sure or probable {f(sum(r[3]!='O' for r in N), len(N))}")
