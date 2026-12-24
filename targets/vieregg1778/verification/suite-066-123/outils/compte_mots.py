# compte_mots.py CLE TEXTE : mots chiffres sans mot d'epoque, classes par la plus basse note de leurs parties ; avec et sans les noms (lettre et nombre)
import sys,re,collections
K={r[0]:r[1] for r in (l.rstrip('\n').split('\t') for l in open(sys.argv[1])) if len(r)>2 and r[1] in 'ABC'}
t=' '.join(l.strip() for l in open(sys.argv[2]) if not l.startswith('Lettre')).replace('- ','-').replace('1mo','').replace('2do','')
c=collections.Counter();h=collections.Counter();g=0
for m in re.finditer(r"([A-Z]?\d+(?:-(?:\d+|[a-z]{1,3}\b))*)(\{[^}]*\})?",t):
    if m[2]: g+=1;continue
    n=re.findall(r'[A-Z]?\d+',m[1]);w=max(K.get(x,'ouvert') for x in n)
    c[w]+=1
    if n[0].isdigit(): h[w]+=1
print('mots sans mot d\'epoque',sum(c.values()),dict(sorted(c.items())),'A seul',round(c['A']/sum(c.values()),3))
print('hors noms',sum(h.values()),dict(sorted(h.items())),'A seul',round(h['A']/sum(h.values()),3),'; avec mot d\'epoque',g)
