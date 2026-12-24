"""usage: python3 -I -B mesure.py groupes.json lexique-2.txt
groupes.json: [{"id":..,"chiffres":"563142","hampes":"nnonno"}] dans l'ordre de lecture (droite a gauche)"""
import json,random,sys
K0={}
for d,ls in {1:'ایقغ',2:'بکر',3:'جلش',4:'دمت',5:'هنث',6:'وسخ',7:'زعذ',8:'حفض',9:'طصظ'}.items():
    for c in ls: K0[c]=str(d)
assert len(K0)==28
CENT=set('قرشتثخذضظغ')
N={'پ':'ب','چ':'ج','ژ':'ز','گ':'ک','آ':'ا','ة':'ه','ى':'ی','ي':'ی','ك':'ک'}
norm=lambda w:''.join(N.get(c,c) for c in w if N.get(c,c) in K0)
lex=set()
for l in open(sys.argv[2],encoding='utf-8'):
    w=norm(l)
    if w: lex|={w,'ال'+w}
vus=set();G=[]
for g in json.load(open(sys.argv[1],encoding='utf-8')):
    c=g['chiffres']; h=g.get('hampes') or '?'*len(c)
    assert len(h)==len(c) and set(h)<=set('on?') and c.isdigit()
    if len(c)>=3 and c not in vus: vus.add(c);G.append((g['id'],c,h))
def table(K):
    s={}
    for w in lex: s.setdefault(''.join(K[c] for c in w),[]).append(w)
    return s
T0=table(K0); score=lambda cs,T:sum(len(c) for c in cs if c in T)
cs=[c for _,c,_ in G]; S=score(cs,T0); R=random.Random(4143); n=10000
out={'formes':len(lex),'groupes_distincts_3+':len(G),'mots':{i:T0.get(c) for i,c,_ in G}}
if len(G)<3: out['verdict']='trop peu'
else:
    v=list(K0.values());a=b=0
    for _ in range(n):
        x=v[:];R.shuffle(x);a+=score(cs,table(dict(zip(K0,x))))>=S
        b+=score([''.join(R.sample(c,len(c))) for c in cs],T0)>=S
    out.update(S=S,max=sum(map(len,cs)),p1=(a+1)/(n+1),p2=(b+1)/(n+1))
    out['E1']=out['p1']<.01 and out['p2']<.05
    M=[(c,h) for _,c,h in G if c in T0]
    ok=lambda w,c,h:all(d in '58' or m=='?' or (m=='o')==(l in CENT) for l,d,m in zip(w,c,h))
    cnt=lambda M:sum(any(ok(w,c,h) for w in T0[c]) for c,h in M)
    if M:
        o=cnt(M);p=[(i,j) for i,(c,h) in enumerate(M) for j,d in enumerate(c) if d not in '58'];m=[M[i][1][j] for i,j in p];k=0
        for _ in range(n):
            R.shuffle(m);H=[list(h) for _,h in M]
            for (i,j),x in zip(p,m): H[i][j]=x
            k+=cnt([(c,''.join(h)) for (c,_),h in zip(M,H)])>=o
        out.update(hampes_obs=o,hampes_sur=len(M),p_hampes=(k+1)/(n+1)); out['E2']=out['p_hampes']<.01
print(json.dumps(out,ensure_ascii=False,indent=1))
