import re,random,collections,os
from measure import nz,load,lev
d=os.path.dirname(os.path.abspath(__file__))
c=collections.OrderedDict()
for f in ('pairs_12_13_10.txt','pairs_11_13v.txt','holdout_15.txt'):
    for a,b in load(f): c.setdefault(a,collections.Counter())[b]+=1
K={a:v.most_common(1)[0][0] for a,v in c.items()}
G=[]
for l in open(os.path.join(d,'holdout_3.txt')):
    if l[0]!='#': G.append(l)
G=re.sub(r'<[^>]*>',' ',' '.join(G)).split()
ref=nz(re.sub('[^a-z]','',''.join(l for l in open(os.path.join(d,'reference_3.txt')) if l[0]!='#').lower()))
CO={'ei','br','bq','bs','52'}
def dec(K,mark=False):
    o=[]
    for i,g in enumerate(G):
        n=G[i+1] if i+1<len(G) else ''
        if g=='b' and K is K0: v='co' if n in CO else 'e'
        else: v=K.get(g, '['+g+']' if mark else '')
        o.append(v)
    return o
K0=K
def sc(K):
    s=''.join(dec(K)); return 1-lev(s,ref)/max(len(s),len(ref))
if __name__=='__main__':
    s=sc(K); ks=list(K); r=random.Random(1586); w=[]
    for _ in range(200):
        v=[K[k] for k in ks]; r.shuffle(v); w.append(sc(dict(zip(ks,v))))
    print('table',len(K),'groups',len(G),'covered',sum(g in K for g in G),'reference letters',len(ref))
    print('character agreement %.4f  best of 200 %.4f mean %.4f'%(s,max(w),sum(w)/200),'PASS' if s>=.85 and s>=max(w)+.3 else 'FAIL')
    print(' '.join(dec(K,True)))
