# Mesure unique (PROTOCOLE.md) : 09r avec la clé gelée ; cover() et lexique de measure_1555.py
import re,random,sys
W='../dudout/lexicon_1555.txt'
lex={l.split()[0] for l in open(W) if not l.startswith('#') and l.strip()}
lex={w for w in lex if len(w)>=3}
k={}
for x in [l for l in open('key_proposed.txt') if l.startswith('KEY')][0].split()[1:]:
    a,b=x.split('='); k[('s'+a[1:]) if a[0]=='s' else a]=b
SY={**{str(i):'s'+str(i) for i in range(10)},'4-':'s10','5-':'s13'}
segs=[];cur=[]
for l in open('transcription_X.txt'):
    if not l.startswith('09r'): continue
    for w in re.findall(r'\{[^}]*\}|\S+',l.split(' ',1)[1]):
        w=re.sub(r'\^\S+|\?','',w)
        if w in '|.' : continue
        if w[0] in '23' or w.endswith('z') or w.endswith('x'): continue
        if w in SY: cur.append(w)
        else:
            if cur: segs.append(cur); cur=[]
if cur: segs.append(cur)
def dec(k):
    s=''
    for g in segs:
        i=0
        while i<len(g):
            a=g[i]
            if len(a)==1 and i+1<len(g) and len(g[i+1])==1 and a+g[i+1] in k: v=k[a+g[i+1]]; i+=2
            else: v=k.get(SY[a],'#'); i+=1
            if v!='_': s+=v
        s+='|'
    return s
def cover(s):
    tot=cov=0
    for part in s.split('|'):
        n=len(part); best=[0]*(n+1)
        for i in range(1,n+1):
            best[i]=best[i-1]
            for L in range(3,min(16,i)+1):
                if part[i-L:i] in lex: best[i]=max(best[i],best[i-L]+L)
        cov+=best[n]; tot+=n
    return cov/max(1,tot)
s=dec(k); M=cover(s); print('M',round(M,4)); print(s)
codes=[c for c,v in k.items() if v!='_']; vals=[k[c] for c in codes]; C=[]
for seed in range(200):
    r=random.Random(seed); v=vals[:]; r.shuffle(v); kk=dict(k); kk.update(zip(codes,v)); C.append(cover(dec(kk)))
print('controls max',round(max(C),4),'mean',round(sum(C)/len(C),4))
print('PASS' if (M>max(C) and M>=0.60) else 'FAIL')
