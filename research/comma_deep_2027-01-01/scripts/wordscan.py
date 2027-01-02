"""Every rare word that a key turns into a common word. For keys that replace vowels by consonants the coded word must hold no vowel (one from 8 letters up). usage: wordscan.py data_dir vocab_dir out.tsv workers [min_len]
Columns: key, letters changed, length, df cipher, df plain, id, date, man, page, line number, x, y (shares of the page), word, plain, line. Wrong keys (ctl) give the false-alarm rate."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1');os.environ.setdefault('NUMBA_NUM_THREADS','1')
import sys,gzip,glob,json,time,collections,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import core
from numba import njit
def keys():
    M={}
    V='aeiou'
    def sub(s):return core._map(dict(zip(s,V)))
    L=core.A
    for k in (1,2,3,-1,-2,-3):
        s=[L[(L.index(v)+k)%23] for v in V]
        if not set(s)&set(V):M['vowel%+d'%k]=sub(s)
    n,T,r=core.systems()
    for i,x in enumerate(n):
        if not x.startswith('ctl') and x not in M:M[x]=T[i]
    M['albam']=core._map({a:b for i,a in enumerate(L) for b in [L[(i+12)%23]]})
    g=np.random.default_rng(11);C=[c for c in L if c not in V]
    for j in range(14):M['ctlv%d'%j]=sub(list(g.choice(C,5,replace=False)))
    for j in range(6):
        p=g.permutation(23);M['ctla%d'%j]=core._map({L[p[i]]:c for i,c in enumerate(L)})
    M['reversed']=core._map({})
    return list(M),np.stack(list(M.values()))
@njit(cache=True)
def scan(x,df,T,rev,mn,out,kind):
    n=len(x);i=0;c=0;b=np.zeros(64,np.uint8)
    while i<n:
        if x[i]==0 or x[i]>=24:
            i+=1;continue
        j=i
        while j<n and 1<=x[j]<24:j+=1
        L=j-i;ok=mn<=L<=40 and (i==0 or x[i-1]!=24) and (j==n or x[j]!=24)
        if ok:
            p,q=core._h(x,i,j);a=min(df[p],df[q])
            nv=0
            for m in range(i,j):nv+=x[m] in (1,5,9,14,20)
            if a<=3:
                for k in range(len(T)):
                    if kind[k]==1 and nv>(0 if L<8 else 1):continue
                    ch=0
                    for m in range(L):
                        b[m]=x[j-1-m] if k==rev else T[k][x[i+m]];ch+=b[m]!=x[i+m]
                    if ch<(2 if kind[k]==1 else 3):continue
                    p,q=core._h(b,0,L);d=min(df[p],df[q])
                    if d>=(25 if kind[k]==1 else 100) and c<len(out):
                        out[c,0]=i;out[c,1]=j;out[c,2]=k;out[c,3]=ch;out[c,4]=a;out[c,5]=d;c+=1
        i=j
    return c
def init(v,mn):
    global DF,N,T,MN,KD;DF=np.load(v+'/df.npy',mmap_mode='r');N,T=keys();MN=mn;KD=np.array([1 if (k.startswith('vowel+') or k.startswith('vowel-') or k.startswith('ctlv')) else 0 for k in N],np.int64)
def work(f):
    R=[];out=np.zeros((200000,6),np.int64)
    for s in gzip.open(f,'rt',encoding='utf8'):
        j=json.loads(s);L=[(p,l) for p in j['pages'] for l in p['l']];x=core.enc('\n'.join(l[6] for _,l in L))
        if not len(x):continue
        st=np.concatenate([[0],np.cumsum([len(l[6])+1 for _,l in L])]);c=scan(x,DF,T,N.index('reversed'),MN,out,KD)
        for a,b,k,ch,da,dp in out[:c]:
            n=int(np.searchsorted(st,a,'right')-1);p,l=L[n];w=''.join(core.A[q-1] for q in x[a:b]);d=w[::-1] if N[k]=='reversed' else ''.join(core.A[T[k][q]-1] for q in x[a:b])
            R.append((N[k],ch,b-a,da,dp,j['id'],j['d0'],j['man'],p['p'],n,round(l[2]/max(p['w'],1),2),round(l[3]/max(p['h'],1),2),w,d,l[6].replace('\t',' ')))
    return R
if __name__=='__main__':
    d,v,o,n=sys.argv[1:5];mn=int(sys.argv[5]) if len(sys.argv)>5 else 5;t=time.time();C=collections.Counter();B=collections.defaultdict(set)
    fs=sorted(glob.glob(d+'/*.jsonl.gz'))
    init(v,mn)   # one process: memory is shared with other work on this machine
    with open(o,'w',encoding='utf8') as w:
        for i,f in enumerate(fs):
            for r in work(f):w.write('\t'.join(map(str,r))+'\n');C[r[0]]+=1;B[r[0]].add(r[7])
            print(i+1,round(time.time()-t),flush=True)
    for k,c in C.most_common():print(k,c,len(B[k]))
