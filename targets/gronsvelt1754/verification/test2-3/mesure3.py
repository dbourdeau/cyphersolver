import csv,random,re
from mesure2 import n,place
k={r[0]:r[1] for r in list(csv.reader(open('key_L01-20.tsv'),delimiter='\t'))[1:]}
c=[t.rstrip('?') for l in open('cipher_arbitre.txt') if l[0]!='#' for t in l.split()[1:] if re.search(r'\d',t)][235:]
t=n(' '.join(l for l in open('clear87.txt') if l[0]!='#'))
f=lambda k:(lambda v:place(v,t)/sum(map(len,v)))([n(k[g]) for g in c if g in k])
R=random.Random(4431); ks=list(k); w=[]
for _ in range(200):
    q=[k[a] for a in ks]; R.shuffle(q); w.append(f(dict(zip(ks,q))))
v=[n(k[g]) for g in c if g in k]
print(f"Mesure 3 : {len(c)} groupes, valeur connue {len(v)}, sans valeur {len(c)-len(v)} ; caracteres predits {sum(map(len,v))} ; texte {len(t)} ; score {f(k):.3f} ; meilleur temoin {max(w):.3f} ; reussite {f(k)>=.85 and f(k)>=max(w)+.3}")
print(' '.join(f"{g}={k[g]}" if g in k else g for g in c))
