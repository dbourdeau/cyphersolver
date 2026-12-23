import re,random,math,array,json
AL="abcdefghilmnopqrstuxz"; IX={c:i for i,c in enumerate(AL)}; A=23
C=open('../../../capilupi-ferrante-1545/lm/it_nunz_clean.txt').read().lower()
for a,b in (('j','i'),('v','u'),('k','c'),('w','u'),('y','i')): C=C.replace(a,b)
C=re.sub('[^a-z]','',C); cut=int(len(C)*.93); tr,held=C[:cut],C[cut:]
# LM 4-grammes interpolé (Witten-Bell simple)
from collections import Counter
N=[Counter() for _ in range(5)]; T=[Counter() for _ in range(5)]
x=[IX[c] for c in tr]
for o in range(1,5):
    for i in range(len(x)-o+1): N[o][tuple(x[i:i+o])]+=1
ctxn=[Counter() for _ in range(5)]; ctxt=[Counter() for _ in range(5)]
for o in range(1,5):
    for g,c in N[o].items(): ctxn[o][g[:-1]]+=c; ctxt[o][g[:-1]]+=1
def P(g):
    if not g: return 1/21
    o=len(g); c=ctxn[o][g[:-1]]
    if not c: return P(g[1:])
    t=ctxt[o][g[:-1]]
    return (N[o][g]+t*P(g[1:]))/(c+t)
lm=array.array('f',[-20.0])*(A**4)
for a in list(range(22)):
  for b in range(22):
    if a!=21 and b==21: continue
    for c in range(22):
      if b!=21 and c==21: continue
      ctx=tuple(v for v in (a,b,c) if v!=21)
      for d in range(21): lm[((a*A+b)*A+c)*A+d]=math.log(P(ctx+(d,)))
lm.tofile(open('lm.bin','wb'))
SY={**{str(i):i for i in range(10)},'4-':10,'2-':11,'3-':12,'5-':13,'2x':14,'3x':15}
def syms(pg,var):
    o=[]
    for l in open('../transcription_commune.txt'):
        if not l.startswith(pg): continue
        for w in re.findall(r'\{[^}]*\}|\S+',l.split(' ',1)[1]):
            w=re.sub(r'\^\S+|\?','',w)
            if w in '|.': continue
            if w in ('2x','3x'):
                if var==2: o.append(SY[w])
            elif w.endswith('z'): continue
            elif w in SY: o.append(SY[w])
            else: o.append(-1)
    return o
B=syms('03r',1); wr=lambda f,s: open(f,'w').write(' '.join(map(str,s))+'\n')
wr('x_v1.txt',B); wr('x_v2.txt',syms('03r',2)); n=sum(v>=0 for v in B); print('03r signes',n)
r=random.Random(7); idx=[i for i,v in enumerate(B) if v>=0]
for q in range(2):
    z=[B[i] for i in idx]; r.shuffle(z); s=B[:]
    for i,v in zip(idx,z): s[i]=v
    wr(f'neg{q}.txt',s)
# synthétiques, type Y : 10 chiffres seuls (2 nuls), 4 signes barrés, ~14 paires
fr=Counter(held); truth={}
for q in range(8):
    r=random.Random(100+q); top=[c for c,_ in fr.most_common()]
    odd=[(a,b) for a in range(10) for b in range(10)]
    while True:
        singles=r.sample(top[:13],8); syml=singles+['_','_']; r.shuffle(syml)
        rest=[c for c in top if c not in singles]; ov=r.sample(top[:8],4)
        pr=r.sample(odd,len(rest)); break
    key={}
    for i in range(10):key.setdefault(syml[i],[]).append((i,))
    for i in range(4):key.setdefault(ov[i],[]).append((10+i,))
    for c,p in zip(rest,pr):key.setdefault(c,[]).append(p)
    ps=set(pr); st=r.randrange(len(held)-3000); o=[]; pl=''
    for c in held[st:]:
        cand=[k for k in key[c] if not(o and o[-1]<10 and len(L)==1 and (o[-1],k[0]) in ps)] if o else key[c]
        if not cand: L=(-1,); o.append(-1); pl+='|'; cand=key[c]
        k=r.choice(cand);
        o+=k; L=k; pl+=c
        if r.random()<.02 :
            z=r.choice(key['_']);
            if not(len(L)==1 and L[0]<10 and (L[0],z[0]) in ps): o+=z; L=z
        if len(o)>=n: break
    wr(f'syn{q}.txt',o); truth[q]=pl
json.dump(truth,open('syn_truth.json','w')); print({q:len(t) for q,t in truth.items()})
