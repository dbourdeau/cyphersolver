import random,json,re
V={}
for d,ls in {1:'ایقغ',2:'بکر',3:'جلش',4:'دمت',5:'هنث',6:'وسخ',7:'زعذ',8:'حفض',9:'طصظ'}.items():
    for c in ls: V[c]=d
assert len(V)==28
N={'پ':'ب','چ':'ج','ژ':'ز','گ':'ک','آ':'ا','ة':'ه'}
norm=lambda w:''.join(N.get(c,c) for c in w if N.get(c,c) in V)
def enc(w,K): return ''.join(str(K[c]) for c in w)
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
sim=lambda a,b:1-ed(a,b)/max(len(a),len(b))
# groupes dans l'ordre droite -> gauche
G={'283':'13112','284':'13612','285a':'696','285m':'62','285b':'544','288':'83215','292a':'63','292b':'563142'}
GL={'D':{'288':'خل کرات','292a':'خل یعنی سرکه','284':'اثار','285b':'لا'},
    'E':{'288':'فل کراث','292a':'فل بزرگه','284':'اثر','285b':'لا'},
    'ARBITRAGE (non independant)':{'288':'خل کراث','292a':'خل یعنی سرکه','292b':'نوشادر','284':'اشخار','285b':'نمک'}}
def cand(g):
    w=[norm(x) for x in g.split()]; return set(w)|{''.join(w)}
C={k:{a:cand(b) for a,b in v.items()} for k,v in GL.items()}
lex=set()
for l in open('lexique.txt'):
    w=norm(l)
    if w: lex|={w,'ال'+w}
def T1(K,k,rev=False): return sum(max(sim(G[a][::-1] if rev else G[a],enc(w,K)) for w in c) for a,c in C[k].items())
def hits(K,ks,rev=False):
    s={}
    for w in lex: s.setdefault(enc(w,K),[]).append(w)
    return {a:s.get(G[a][::-1] if rev else G[a]) for a in ks if s.get(G[a][::-1] if rev else G[a])}
R=random.Random(414); vals=list(V.values()); keys=[]
for _ in range(10000):
    x=vals[:]; R.shuffle(x); keys.append(dict(zip(V,x)))
out={'lexique_formes':len(lex)}
for k in C:
    o=T1(V,k); t=[T1(K,k) for K in keys]
    out['T1 '+k]={'obs':round(o,3),'n':len(C[k]),'max_temoin':round(max(t),3),'moy':round(sum(t)/1e4,3),'p':(1+sum(x>=o for x in t))/10001,'sens_inverse':round(T1(V,k,True),3)}
T2=['284','285a','285b']; TA=[k for k in G if len(G[k])>=3]
for nm,ks in (('T2 reserve',T2),('secondaire, tous groupes >=3 (vues deja vues incluses)',TA)):
    h=hits(V,ks); t=[len(hits(K,ks)) for K in keys]
    out[nm]={'obs':len(h),'sur':len(ks),'mots':h,'p':(1+sum(x>=len(h) for x in t))/10001,'moy_temoin':sum(t)/1e4,'max':max(t),'inverse':hits(V,ks,True)}
out['codes']={w:enc(norm(w),V) for w in ['اشخار','اشقار','الجیر','القلی','نوشادر','نشادر','خل کراث','فل کراث','خل','خر','خرس','نمک','نمد','آهک']}
print(json.dumps(out,ensure_ascii=False,indent=1))
