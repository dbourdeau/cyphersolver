import sys,subprocess
from mklm import AL
mode=sys.argv[1]
def toks(rng,mode):
    o=[]
    for l in open('transcription.txt'):
        a=l.split()
        if int(a[0]) in rng:
            for x in a[1:]:
                x='d' if x=='d2' else x
                if mode=='strip': x=x.rstrip(':')
                o.append(x)
    return o
T=toks(range(1,27),mode)
sy=sorted(set(T),key=lambda x:-T.count(x));open(f'tk_{mode}.txt','w').write(f'{len(T)} {len(sy)}\n'+' '.join(str(sy.index(x)) for x in T))
print(len(T),len(sy))
P=[]
KWs=sys.argv[3]
FX=[]
for a in sys.argv[5:]:
    x,y=a.rsplit('=',1);FX+=[str(sy.index(x)),str(AL.index(y))]
for l in sys.argv[4].split(','):
    for sd in (1,2,3,4,5,6,7):
        P.append((l,subprocess.Popen(['./sa',f'lm_{l}.bin',f'tk_{mode}.txt','8',str(sd),'400000',sys.argv[2],f'l1_{l}.txt',KWs]+FX,stdout=subprocess.PIPE,text=True)))
res=[]
for l,p in P:
    for ln in p.communicate()[0].splitlines():
        a=ln.split();res.append((float(a[0])/len(T),l,[int(z) for z in a[1:]]))
res.sort(key=lambda r:-r[0])
seen={}
for s,l,k in res:
    seen[l]=seen.get(l,0)+1
    if seen[l]>2: continue
    d={x:(AL+'_')[k[i]] for i,x in enumerate(sy)}
    print(l,round(s,3),' '.join(f'{x}={d[x]}' for x in sy));print('   ',''.join(d[x] for x in T))
