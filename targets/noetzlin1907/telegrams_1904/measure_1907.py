import sys,random,json,re
D=sys.argv[1]; sys.path.insert(0,D+'/outils')
from lib import *
K=cle(D+'/gel/key_1908.tsv')
L=[];pg=dt=None
for l in open(D+'/copieA/listes1907-a.txt',encoding='utf8'):
    l=l.rstrip('\n')
    if l.startswith('@'): pg,dt=l[1:].split()[:2]; continue
    for e in re.split(r';+(?=[a-z0-9\' -]+=)|;+$',l):
        if e:
            c,v=e.split('=',1); L.append((int(pg),dt,sa(c).strip(),v.strip(' ;')))
# cables de 1907.18.7 et pages de listes
CAB={'200':(2,2),'278':(4,5),'192':(6,6),'15':(21,22),'173':(27,29),'150':(34,34)}
W={};cur=None
for l in open(D+'/gel/transcription_1907.txt',encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    if l.startswith('==='): cur=re.search(r'telegram (\d+)',l).group(1); W.setdefault(cur,[]); continue
    for w in re.sub(r'\[A:[^\]]*\]','',l).split(): W[cur].append(sa(w))
def simil(a,b):
    if a==b: return 2
    # coquille d'un cote : distance d'edition <=2 et au moins 4 lettres
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return 1 if p[-1]<=2 and min(len(a),len(b))>=4 else -9
def align(ws,ls):
    n,m=len(ws),len(ls); S=[[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1):
        for j in range(1,m+1): S[i][j]=max(S[i-1][j],S[i][j-1],S[i-1][j-1]+simil(ws[i-1],ls[j-1][0]))
    i,j=n,m; out=[None]*n
    while i and j:
        if S[i][j]==S[i-1][j-1]+simil(ws[i-1],ls[j-1][0]) and simil(ws[i-1],ls[j-1][0])>0: out[i-1]=ls[j-1]; i-=1;j-=1
        elif S[i][j]==S[i-1][j]: i-=1
        else: j-=1
    return out
rows=[]
for t in W:
    ls=[]
    if t in CAB:
        a,b=CAB[t]
        for pg,_,c,v in L:
            if a<=pg<=b:
                if v and len(c.split())>1:   # lignes a plusieurs mots : union parisienne, 446 anche 442, peroraison ni, est dusage...
                    vv={'union parisienne':['Union','Parisienne'],'446 anche 442':['446','apres','442'],'peroraison ni':['Banque Nationale','ni']}.get(c)
                    if vv: ls+=[(x,y,pg) for x,y in zip(c.split(),vv)]; continue
                ls.append((c,v,pg))
    for w,x in zip(W[t],align(W[t],ls)): rows.append((t,w,x[0] if x else '',x[1] if x else '',str(x[2]) if x else ''))
rows=[r for r in rows if not r[1].isdigit()]
code=[c for c,(v,k) in K.items() if 'plain' not in k and v]; S=set(code)
def ok(v,t):
    t=mots(t)
    while len(t)>1 and t[-1]=='point': t.pop()
    return bool(positions(v,t) or positions(tuple(t),list(v)))
T=[r for r in rows if r[1] in S and r[3]]
def sc(M,tous): return sum(any(ok(v,r[3]) for v in (M[r[1]] if tous else M[r[1]][:1])) for r in T)
M={c:K[c][0] for c in code}; n=len(T)
rnd=random.Random(1907); w=[]; vals=[M[c] for c in code]
for i in range(2000):
    s=vals[:]; rnd.shuffle(s); w.append(sc(dict(zip(code,s)),False)/n)
ouv=[r for r in rows if r[1] not in K]
o=dict(mots_1907=len(rows),avec_valeur_epoque=sum(bool(r[3]) for r in rows),sans_valeur_hors_204=[(r[0],r[1]) for r in rows if not r[3] and r[0]!='204'],testes=n,principal=sc(M,False),principal_part=round(sc(M,False)/n,4),toutes=sc(M,True),toutes_part=round(sc(M,True)/n,4),meilleur_temoin=round(max(w),4),ouverts=len(ouv),ouverts_avec_valeur=sum(bool(r[3]) for r in ouv),desaccords=[(r[0],r[1],r[3],' '.join(M[r[1]][0])) for r in T if not ok(M[r[1]][0],r[3])],variantes=[(r[1],r[2]) for r in rows if r[2] and r[1]!=r[2]])
json.dump(o,open(D+'/final/mesure3.json','x'),indent=1,ensure_ascii=False)
open(D+'/final/decode_1907_epoque.tsv','x').write('#telegram\tword (reader B)\tword on the period list\tperiod value\timage of 1907.18.2\n'+'\n'.join('\t'.join(r) for r in rows)+'\n')
print(json.dumps(o,ensure_ascii=False))
