# compter.py UNITES LECTURE CLE_ETATS : comptes en mots chiffres, avec et sans les noms (lettre et nombre).
# S se partage en : eprouvee (tous les nombres du mot eprouves) / non eprouvee (au moins un ne l'est pas). P = contexte. U = ouvert. Part lue, compte strict = S seuls ; P et U sont des trous.
import sys,re,collections
E={r[0]:r for r in (l.rstrip('\n').split('\t') for l in open(sys.argv[3])) if len(r)>4}
U=[l.rstrip('\n').split('\t') for l in open(sys.argv[1])];L=[l.rstrip('\n').split('\t') for l in open(sys.argv[2]) if l.strip()];assert len(U)==len(L)
T=collections.Counter();H=collections.Counter();N=collections.Counter()
for u,l in zip(U,L):
    assert u[1]==l[1]
    if u[3:]==['clair']: continue
    g=[x for x in u[1].split('-') if re.search(r'\d',x)];s=l[3]
    if s=='S':
        assert all(x in E and E[x][1] in 'AB' for x in g),('S sans valeur A ou B',u)
        s='S eprouvee' if all(E[x][4]=='eprouvee' for x in g) else 'S non eprouvee'
    T[s]+=1
    if g[0][0].isdigit(): H[s]+=1
    for x in g: N[E[x][4] if x in E else 'sans valeur']+=1
for n,c in(('avec les noms',T),('sans les noms',H)):
    t=sum(c.values());e=c['S eprouvee'];a=e+c['S non eprouvee'];q=a/t
    print(n,': mots chiffres',t,dict(c));print('   valeurs eprouvees seules',e,'/',t,round(e/t,3),'; part lue (strict)',a,'/',t,round(q,3),'; avec les probables',a+c['P'],'/',t,round((a+c['P'])/t,3),'->','read' if q>=.95 else 'read in part' if q>=.6 else 'decoded, not read')
print('nombres (places)',sum(N.values()),dict(N))
