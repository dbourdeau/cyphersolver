"""Two-stage W2 search on target and shuffles. usage: python3 w2_twostage.py START N OUT
(START -1 and N 1: the message itself; START 0 or more: shuffles with those seeds). Run in this folder; reads quad.bin and
keys_pf.tsv (build_squares.py) and pf.py, which reads quadgrams.json."""
import sys,random,itertools,numpy as np,pf
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ';T=np.fromfile('quad.bin',dtype=np.float32)
parts=["YPXBXLPQAMLSOBPKUES","ZYFUZ","VPZFIAWRABSFTLMRMBUYFFDSYSFOCAL","LBHLWHUNPVPAGRECTICQL","TUZSTX"]
letters=''.join(parts);cuts=list(np.cumsum([len(p) for p in parts])[:-1])
V=list(itertools.product([0,1],repeat=4))
class KS:
    def __init__(s,sq,names):
        s.names=names;s.S=np.array([[A.index(c) for c in k] for k in sq],np.int16);N=s.N=len(sq);s.r=np.arange(N)
        s.pos=np.zeros((N,26),np.int16)
        for i in range(25):s.pos[s.r,s.S[:,i]]=i
        s.pos[:,9]=s.pos[:,8]
    def pd(s,a,b,c):
        if (a,b) in c:return c[a,b]
        p=s.pos[:,a];q=s.pos[:,b];ra,ca=p//5,p%5;rb,cb=q//5,q%5
        x=np.where(ra==rb,ra*5+(ca+4)%5,np.where(ca==cb,((ra+4)%5)*5+ca,ra*5+cb));y=np.where(ra==rb,rb*5+(cb+4)%5,np.where(ca==cb,((rb+4)%5)*5+cb,rb*5+ca))
        c[a,b]=(s.S[s.r,x].astype(np.int32),s.S[s.r,y].astype(np.int32));return c[a,b]
    def run(s,ls,top=6):
        c={};best={}
        for v in V:
            t=[]
            for i,ch in enumerate(ls):
                if i in cuts and v[cuts.index(i)]:t.append(-1)
                t.append(A.index(ch))
            L=len(t)//2*2;col=[None]*L
            for i in range(0,L,2):
                if t[i]>=0 and t[i+1]>=0:col[i],col[i+1]=s.pd(t[i],t[i+1],c)
            sc=np.zeros(s.N,np.float32);n=0
            for i in range(L-3):
                if any(col[i+j] is None for j in range(4)):continue
                sc+=T[((col[i]*26+col[i+1])*26+col[i+2])*26+col[i+3]];n+=1
            sc/=n
            for k in np.argpartition(-sc,min(5,s.N-1))[:5]:
                k=int(k);w=s.names[k];d=''.join('?' if q is None else A[q[k]] for q in col)
                if w not in best or sc[k]>best[w][0]:best[w]=(float(sc[k]),w,v,d)
        return sorted(best.values(),reverse=True)[:top]
def ed(w):
    o=set()
    for i in range(len(w)+1):
        for c in pf.A25:
            o.add(w[:i]+c+w[i:])
            if i<len(w):o.add(w[:i]+c+w[i+1:])
    for i in range(len(w)):
        o.add(w[:i]+w[i+1:])
        if i<len(w)-1:o.add(w[:i]+w[i+1]+w[i]+w[i+2:])
    o.discard('');return o
K1=KS(*zip(*[l.rstrip('\n').split('\t') for l in open('keys_pf.tsv')]))
def two(ls):
    a=K1.run(ls,4);seen={}
    for x in a:
        w=''.join(dict.fromkeys(x[1].replace('J','I')))   # keyword without repeats
        e=ed(w);f=set(e)
        for y in e:f|=ed(y)
        for y in f:seen.setdefault(pf.square(y),y)
    k=KS(list(seen),list(seen.values()));return a,k.run(ls,5),len(seen)
if __name__=='__main__':
    st,n,out=int(sys.argv[1]),int(sys.argv[2]),open(sys.argv[3],'w')
    for i in range(st,st+n):
        l=list(letters)
        if i>=0:random.Random(i).shuffle(l)
        a,b,m=two(''.join(l))
        print(i,m,*('%.3f %s'%x[:2] for x in a[:1]),'||',*('%.3f %s %s %s |'%x for x in (b if i<0 else b[:1])),file=out,flush=True)
