import sys,re,random,numpy as np,time
R='C:/Users/dbour/cypher-hunt500b/research/'
sys.path.insert(0,R+'hunt_2026-12-22/wbh_b/order_test/second_reader')
from run2 import sc,M,plain,harvest
ns={};exec(open(R+'hunt_2026-12-23/wbh_x1/transcriptions.py',encoding='utf8').read(),ns)
T=ns['T'];O=harvest();ks=list(O)
def arr(t): return np.array([ord(c)-97 if 'a'<=c<='z' else 26 for c in re.sub(r'\s','',t).lower()])
def run(n,s,Ls):
    t0=time.time();best=[]
    for L in Ls:
        for o,nm in O.items():
            r=max((sc(s,L,np.array(o),M,2000,1+j) for j in range(2)),key=lambda x:x[0]); best.append((r[0],L,nm,o,r[1]))
    best.sort(key=lambda x:-x[0])
    rng=random.Random(5);nul=[]
    for j in range(len(Ls)*len(O)):
        o=list(rng.choice(ks));rng.shuffle(o);L=rng.choice(list(Ls))
        nul.append(max(sc(s,L,np.array(o),M,2000,100+j+i)[0] for i in range(2)))
    nul.sort()
    print(n,len(s),'L %d-%d'%(min(Ls),max(Ls)),[(round(b[0],1),b[1],b[2][:45]) for b in best[:4]],'shuffled max %.1f med %.1f n=%d'%(nul[-1],nul[len(nul)//2],len(nul)),'%.0fs'%(time.time()-t0),flush=True)
    if best[0][0]>nul[-1]: print('  ',plain(s,best[0][1],best[0][3],best[0][4])[:500],flush=True)
def ct(c):
    p='C:/Users/dbour/cypher-hunt500b/targets/rossia1920/%s/ciphertext.txt'%c
    return arr(' '.join(l for l in open(p,encoding='utf8').read().replace('ü','u').splitlines() if not l.startswith('#')))
print(len(O),flush=True)
for c in ('6608','9497'):
    s=ct(c); print(c,len(s)); run('CONTROL '+c,s,range(len(s)-5,len(s)+6,5)); run('CONTROL half '+c,s[:len(s)*45//100],range(len(s)-5,len(s)+6,5))
for n,t in T.items():
    s=arr(t)
    if n=='r376': rg=range(970,1100,5)
    elif n=='254': rg=range(740,960,8)
    else: rg=range(len(s)-10,len(s)+61,5)
    run(n,s,rg)
s=arr(T['344'])
for m in range(20,140,20): run('344 gap %d'%m,np.concatenate([np.full(m,26),s]),range(len(s)+m-5,len(s)+m+6,5))
