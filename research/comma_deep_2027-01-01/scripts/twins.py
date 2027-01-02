"""Plain twins: for lines that read as nonsense, find another book with the same words before and after and show what stands between them there.
usage: twins.py data_dir vocab_dir candidates.tsv out.tsv [workers]    candidates: man <tab> line number (as in lines.tsv)"""
import sys,os,glob,gzip,json,time,re,unicodedata,collections,numpy as np
from multiprocessing import Pool
def words(t):
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c)).replace('v','u').replace('j','i')
    return [w for w in re.findall(r'[a-z]+',t) if len(w)>=4]
def sh(L):
    """hash -> position of word pairs over a list of lines"""
    W=[(w,i) for i,t in enumerate(L) for w in words(t)];return [(hash2(a[0],b[0]),a[1]) for a,b in zip(W,W[1:]) if b[1]-a[1]<=1]
import zlib
def hash2(a,b):return zlib.crc32((a+' '+b).encode())|(zlib.adler32((b+a).encode())&0x3fff)<<32
def ctx(a):
    f,C=a;R=[]
    for s in gzip.open(f,'rt',encoding='utf8'):
        j=json.loads(s);w=C.get(j['man'])
        if not w:continue
        T=[l[6] for p in j['pages'] for l in p['l']]
        for i in w:
            if i<len(T):R.append(((j['man'],i),j['id'],T[i],[h for h,_ in sh(T[max(0,i-6):i])],[h for h,_ in sh(T[i+1:i+7])]))
    return R
def find(a):
    f,K=a;K=np.load(K);R=[]
    for s in gzip.open(f,'rt',encoding='utf8'):
        j=json.loads(s);T=[l[6] for p in j['pages'] for l in p['l']];S=sh(T)
        if not S:continue
        h=np.array([x[0] for x in S],np.int64);q=np.searchsorted(K,h);ok=(q<len(K));ok[ok]=K[q[ok]]==h[ok]
        if ok.sum()>1:R.append((j['man'],j['id'],[S[i] for i in np.flatnonzero(ok)]))
    return R
def text(a):
    f,N=a;R={}
    for s in gzip.open(f,'rt',encoding='utf8'):
        j=json.loads(s);w=N.get(j['man'])
        if w:
            T=[l[6] for p in j['pages'] for l in p['l']]
            for x,y in w:R[j['man'],x,y]=' / '.join(T[x:y+1])[:400]
    return R
if __name__=='__main__':
    d,vd,cf,of=sys.argv[1:5];n=int(sys.argv[5]);t0=time.time();fs=sorted(glob.glob(d+'/*.jsonl.gz'));C=collections.defaultdict(list)
    for l in open(cf,encoding='utf8'):
        a=l.rstrip('\n').split('\t');C[a[0]].append(int(a[1]))
    with Pool(n) as p:
        X=sum(p.imap(ctx,[(f,dict(C)) for f in fs]),[]);K=np.unique(np.array([h for x in X for h in x[3]+x[4]],np.int64));np.save(of+'.keys.npy',K);print(len(X),'candidates',len(K),'word pairs',round(time.time()-t0),flush=True)
        I=collections.defaultdict(list)
        for R in p.imap(find,[(f,of+'.keys.npy') for f in fs]):
            for m,_,S in R:
                for h,i in S:I[h].append((m,i))
        I={h:v for h,v in I.items() if len(v)<=60};print('pairs found elsewhere',len(I),round(time.time()-t0),flush=True);H=[];N=collections.defaultdict(list)
        for key,sid,t,b,a in X:
            B=collections.defaultdict(list);A=collections.defaultdict(list)
            for hs,Q in((b,B),(a,A)):
                for h in set(hs):
                    for m,i in I.get(h,()):
                        if m!=key[0]:Q[m].append(i)
            c=[]
            for m in B.keys()&A.keys():
                for x in B[m]:
                    for y in A[m]:
                        if 0<=y-x<=14:
                            nb=sum(x-8<=u<=x for u in B[m]);na=sum(y<=u<=y+8 for u in A[m]);c.append((nb+na,-(y-x),m,x,y))
            for s_,g,m,x,y in sorted(c,reverse=True)[:1]:
                if s_>=3:H.append((s_,key,sid,t,m,x,y));N[m].append((x,y))
        Z={}
        for r in p.imap(text,[(f,dict(N)) for f in fs]):Z.update(r)
    H.sort(key=lambda r:-r[0])
    open(of,'w',encoding='utf8').writelines('\t'.join(map(str,(s_,sid,*key,t,m,x,y,Z.get((m,x,y),''))))+'\n' for s_,key,sid,t,m,x,y in H)
    print(len(H),'with a twin',round(time.time()-t0),'s')
