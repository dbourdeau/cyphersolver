# assembler.py : copies p1..p7 -> tout-a.txt, tout-b.txt (pages dans l'ordre), et un couple par document dans copies/doc/ ; aucun texte change
import re, os, sys
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = [l.split()[0]+l.split()[1] for l in open(f'{D}/outils/decoupes.txt')]
DOC = {'J13': ('033D','042D'), 'J03': ('055G','056G'), 'F28': ('059D','060D'), 'F10': ('085G','087G'), 'F07': ('089D','091G'), 'F03': ('091D','092D'), 'M13': ('127G','128D'), 'M09': ('129D','130D'), 'M06': ('133D','135G'), 'M02': ('136D','138G'), 'A20': ('151G','151D'), 'Y20': ('169G','172D'), 'Y15': ('181G','188G'), 'Y11': ('192D','197G'), 'Y08': ('198D','201G')}
os.makedirs(f'{D}/copies/doc', exist_ok=True)
for c in 'ab':
    d = {}
    for i in range(1, 8):
        for l in open(f'{D}/copies/p{i}-{c}.txt', encoding='utf-8'):
            m = re.match(r'\s*(\d{3}[GD])\.(m?\d+)\s*:', l)
            if m: d.setdefault(m[1], []).append(l.strip()+'\n')
            elif l.strip() and l[0] != '#': print('ligne ecartee', i, c, repr(l[:90]))
    print(c, 'manquent', [p for p in P if p not in d], 'en trop', [p for p in d if p not in P], 'lignes', sum(map(len, d.values())))
    open(f'{D}/copies/tout-{c}.txt', 'x', encoding='utf-8').writelines(x for p in P for x in d.get(p, []))
    for n, (a, b) in DOC.items():
        open(f'{D}/copies/doc/{n}-{c}.txt', 'x', encoding='utf-8').writelines(x for p in P[P.index(a):P.index(b)+1] for x in d.get(p, []))
