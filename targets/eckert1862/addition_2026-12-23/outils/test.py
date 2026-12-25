"""usage: test.py dev|holdout   Tests 1 and 2 of PROTOCOL.md."""
import sys,random,re,math,collections
sys.path.insert(0,__file__.rsplit('/',1)[0])
from eck import *
mode=sys.argv[1]; K=load5(); S1,S2=words1(),words2()
sel=[o for w in ('21','20') for o in telegrams(w) if ((o['page']<=15 if w=='21' else o['page']<=2)==(mode=='dev'))]
B5=[]
for o in sel:
    b,c,m=book(o,K,S1,S2); o['book']=b
    if b=='5': B5.append(o)
    if mode=='dev': print(o['id'],'p',o['page'],o['mon'],o['day'],'book',b,[round(x,2) for x in c],m)
print(mode,len(sel),'telegrams; books',collections.Counter((o['reg'],o['book']) for o in sel))
MN='January February March April May June July August September October November December'.split()
Dw={w:int(re.match(r'\d+',m)[0]) for w,(m,p) in K.items() if p==2}; Mw={w:MN.index(m)+1 for w,(m,p) in K.items() if p==4 and m in MN}
cases=[]
for o in B5:
    if not o['day']: continue
    w=[x.lower() for x in body_words(o)[:6]]
    d=next((x for x in w if x in Dw),None); m=next((x for x in w if x in Mw),None)
    if d: cases.append(('d',d,o['day'],o))
    if m: cases.append(('m',m,o['mon'],o))
hit=lambda D,M:sum((D if k=='d' else M)[w]==t for k,w,t,_ in cases)
for reg in ('21','20',None):
    c=[x for x in cases if reg in (None,x[3]['reg'])]; print('dates',reg or 'all',sum((Dw if k=='d' else Mw)[w]==t for k,w,t,_ in c),'of',len(c))
R=random.Random(2212)
def sh(D): v=list(D.values()); R.shuffle(v); return dict(zip(D,v))
z=[hit(sh(Dw),sh(Mw)) for _ in range(200)]
print('TEST1 hits',hit(Dw,Mw),'of',len(cases),'witnesses max',max(z),'mean',sum(z)/200)
for k,w,t,o in cases:
    if (Dw if k=='d' else Mw)[w]!=t: print('  miss',o['id'],k,w,(Dw if k=='d' else Mw)[w],'clear',t)
# test 2
txt=' '.join(open(H+f'/lm-dl/pg{n}.txt',encoding='utf8').read() for n in (4367,4361)).lower()
T=re.findall(r"[a-z']+",txt); U=collections.Counter(T); BI=collections.Counter(zip(T,T[1:])); V=len(U)
lp=lambda a,b:math.log((BI[a,b]+.1)/(U[a]+.1*V))
voc=[w for w,(m,p) in K.items() if p>=17 and m]
seqs=[[stem(w,K) or w.lower() for w in body_words(o)] for o in B5]
def score(M):
    s=n=0
    for q in seqs:
        prev=None;pc=False
        for x in q:
            if isinstance(x,tuple):
                m,p=K[x[0]]
                if p>=17 and m: ws=re.findall(r"[a-z']+",re.sub(r'\(.*?\)','',M[x[0]]).lower()); c=True
                elif m: prev=None; continue            # date, number, punctuation: a break
                else: ws=[x[0]+x[1]]; c=False
            else: ws=[x]; c=False
            if not ws: continue
            if prev and (c or pc): s+=lp(prev,ws[0]); n+=1
            prev,pc=ws[-1],c
    return s/n,n
M0={w:K[w][0] for w in voc}; r,n=score(M0); zz=[]
for _ in range(200): v=[M0[w] for w in voc]; R.shuffle(v); zz.append(score(dict(zip(voc,v)))[0])
print(f'TEST2 score {r:.3f} on {n} borders; shuffles max {max(zz):.3f} mean {sum(zz)/200:.3f}')
