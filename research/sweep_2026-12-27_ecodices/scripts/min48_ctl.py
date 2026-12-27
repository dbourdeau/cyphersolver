import sys,random
sys.argv=['x']; import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    src=open('scripts/min48_hebrew.py',encoding='utf-8').read().split("res=[]")[0]; exec(src)
T={y:row(y)[1] for y in range(4000,5600)}
def best(raw,ys):
    b=0
    for y in ys:
        s=sum(match(raw[n],T[y+k])[0] for k,n in enumerate(order)); b=max(b,s)
    return b
ys=range(4000,5590)
print('real',best(raw,ys)); random.seed(2)
A=[];B=[];C=[]
for _ in range(40):
    r={k:''.join(random.sample(s,len(s))) for k,s in raw.items()}; A.append(best(r,ys))
    p=list('NCYLESI'); random.shuffle(p); m=dict(zip('NCYLESI',p)); B.append(best({k:''.join(m.get(c,c) for c in s) for k,s in raw.items()},ys))
    o=order[:]; random.shuffle(o); C.append(best({a:raw[b] for a,b in zip(order,o)},ys))
print('signs shuffled within rays max',max(A),'mean',sum(A)/40); print('values permuted max',max(B),'mean',sum(B)/40); print('rays reordered max',max(C),'mean',sum(C)/40)
def tot(y): return sum(match(raw[n],T[y+k])[0] for k,n in enumerate(order))
print([(y,y-3761) for y in ys if tot(y)==77], 'next best',sorted({tot(y) for y in ys})[-3:])
