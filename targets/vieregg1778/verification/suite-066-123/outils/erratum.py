# erratum.py DOSSIER : regles B3 du protocole, appliquees a cle-publiee.tsv, s1.tsv, s2.tsv
import sys,re,unicodedata,collections
D=sys.argv[1]
def n(s):
    s=unicodedata.normalize('NFD',s.lower());return re.sub(r'[^a-z?]','',s)
K={r[0]:r for r in (l.rstrip('\n').split('\t') for l in open(D+'/cle-publiee.tsv')) if len(r)>3 and r[1] in 'ABC'}
def lit(f):
    d={}
    for l in open(f):
        r=l.rstrip('\n').split('\t')
        if len(r)>2 and re.search(r'\d',r[0]): d[re.sub(r'[. ]','',r[0])]=(r[1].strip(),r[2].strip().lower())
    return d
a,b=lit(D+'/copies/s1.tsv'),lit(D+'/copies/s2.tsv')
occ=collections.Counter(re.findall(r'[A-Z]?\d+',re.sub(r'^Lettre.*$','',open(D+'/texte.txt').read(),flags=re.M)))
print('nombres du texte',len(occ),'; s1',len(a),'s2',len(b),'; absents s1',[x for x in occ if x not in a],'s2',[x for x in occ if x not in b])
c=collections.Counter()
for x in sorted(occ,key=lambda v:(v[0].isalpha(),int(re.sub(r'\D','',v)))):
    g=K.get(x,('','-','',''));p=n(g[2]);u,v=a.get(x,('?','')),b.get(x,('?',''))
    gl=g[3]=='gloss'; ac=n(u[0])==n(v[0]) and n(u[0]) not in('','?'); ferme='faible' not in(u[1],v[1])
    e1,e2=n(u[0])==p,n(v[0])==p
    c[(g[1],'epoque' if gl else 'contexte' if g[1]!='-' else 'sans valeur','deux' if e1 and e2 else 'un' if e1 or e2 else 'aucun')]+=1
    r=''
    if gl: r='' if e1 and e2 else 'epoque, inchangee'
    elif g[1]=='-': r='AJOUT B' if ac and ferme else ''
    elif e1 and e2: r='C->B' if g[1]=='C' else ''
    elif ac and ferme: r='CHANGE'
    elif not e1 and not e2 and g[1] in 'AB' and n(u[0]) not in('','?') and n(v[0]) not in('','?'): r=g[1]+'->C'
    if r or not(e1 and e2): print(x,occ[x],g[1],repr(g[2]),u,v,r,sep='\t')
for k in sorted(c): print(k,c[k])
