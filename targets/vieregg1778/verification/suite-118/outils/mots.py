# compte des mots chiffres sans glose : mots.py CLE fichier... ; un mot = groupes joints par un tiret ; sur = toutes ses valeurs de grade A
import sys,re
K={r[0]:r[1] for r in (l.rstrip('\n').split('\t') for l in open(sys.argv[1])) if len(r)>2 and r[1] in 'ABC'}
tot=[0]*4;D=set()
for f in sys.argv[2:]:
    c=[0]*4 # mots, A, noms, noms A
    t=' '.join(re.sub(r'^\S+: ','',l.strip()) for l in open(f) if l[0]!='#')
    t=re.sub(r'\b([A-Z])\. (?=\d)',r'\1',t).replace('- ','-')
    for m in re.finditer(r"((?:[A-Z?]?\d+|\b[a-zé]{1,3}(?=-))(?:-(?:[A-Z]?\d+|[a-zé]{1,3}\b))*)-?\.?(\{[^}]*\})?",t):
        g=re.findall(r'[A-Z?]?\d+',m[1])
        D|=set(g)
        if m[2] or not g: continue
        a=all(K.get(x)=='A' for x in g); n=not g[0][0].isdigit()
        c[0]+=1;c[1]+=a;c[2]+=n;c[3]+=n and a
    print(f.split('/')[-1],'mots',c[0],'A',c[1],'; hors noms',c[0]-c[2],'A',c[1]-c[3]); tot=[x+y for x,y in zip(tot,c)]
print('TOTAL mots',tot[0],'A',tot[1],round(tot[1]/tot[0],3),'; hors noms',tot[0]-tot[2],'A',tot[1]-tot[3],round((tot[1]-tot[3])/(tot[0]-tot[2]),3))
print('nombres distincts',len(D),'sans valeur',len([x for x in D if x not in K]),sorted(x for x in D if x not in K and x[0] in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ?'))
