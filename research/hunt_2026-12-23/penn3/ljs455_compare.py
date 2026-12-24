"""Sign-by-sign comparison of the two copies of LJS 455 ff. 60v-61r. python ljs455_compare.py"""
import re,sys
from pathlib import Path
from collections import Counter
H=Path(__file__).parent
def load(f,skip):
    d={}
    for l in open(H/f,encoding='utf8'):
        m=re.match(r'(6[01][rv])\.?(\d\d)\s+(.*)',l)
        if m: d[m[1]+m[2]]=re.sub(r'\[.*?\]',' ',m[3]).split()
    return d
a=load('ljs455_f60v_f61r.txt',0); b=load('ljs455_second_copy.txt',0)
# common names; composite signs (letter joined to alif) are split in both
A1={'1':'A','HD':'H','Dh':'Z','TT':'T','TT+':'T+','T':'t','U':'C','B':'B','L^':'^','AY':'O','O':'o','N':'Cn','E':'E','LA':'La','<':'C','>':'G','NN':'Un','SS':'X','+B':'+b','HE':'h','2':'2','F':'Fe','K.':'K','+9':'9','Q':'q','L':'Lc'}
B1={'\\':'A','U':'^','F':'9','-':'C','-+b':'C +b','tb':'+b','Ha':'h A','Xa':'X A','Sa':'S A','Hr':'h','Hs':'h','Ta':'M A','Sw':'S W','Lx':'^','X':'G','g':'G','k':'K','H2':'H','L2':'2','L':'2','Nh':'h','Qw':'9','Lo':'Lc','Lr':'Lc R','Tz':'q','Lk':'Lc K','Ba':'Y A','Na':'N A','Mha':'M h A','Ls':'Lc S A','9h':'9','D3':'D','Fq':'Fe','Se':'S','S3':'3','N':'Cn'}
def norm(t,m):
    o=[]
    for x in t:
        x0=x.rstrip('?') or x
        if x0=='.' or x0==':': o.append('.'); continue
        o+=m.get(x0,x0).split()
    return [x for x in o if x!='.']
def nw(p,q):
    n,m=len(p),len(q); D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): D[i][0]=i
    for j in range(m+1): D[0][j]=j
    for i in range(1,n+1):
        for j in range(1,m+1): D[i][j]=min(D[i-1][j-1]+(p[i-1]!=q[j-1]),D[i-1][j]+1,D[i][j-1]+1)
    i,j,o=n,m,[]
    while i or j:
        if i and j and D[i][j]==D[i-1][j-1]+(p[i-1]!=q[j-1]): i-=1;j-=1;o.append((p[i],q[j]))
        elif i and D[i][j]==D[i-1][j]+1: i-=1;o.append((p[i],'·'))
        else: j-=1;o.append(('·',q[j]))
    return o[::-1]
ok=tot=0;C=Counter()
for k in sorted(b):
    r=nw(norm(a[k],A1),norm(b[k],B1)); d=[x for x in r if x[0]!=x[1]]
    ok+=len(r)-len(d);tot+=len(r);C.update(d); print(k,len(r)-len(d),'/',len(r),' '.join(f'{x}|{y}' for x,y in d))
print('agree',ok,'of',tot,f'{ok/tot:.1%}')
na=sum((norm(v,A1) for v in a.values()),[]);nb=sum((norm(v,B1) for v in b.values()),[])
print(len(na),len(nb)); print(Counter(nb).most_common())
