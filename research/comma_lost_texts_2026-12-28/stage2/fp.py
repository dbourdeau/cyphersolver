# Self-comparison. usage: fp.py <outdir> [max_chunks]
import json,glob,os,sys,time,numpy as np,numba as nb
from concurrent.futures import ThreadPoolExecutor
W=4000;K=18;MOD=16;NP=16
@nb.njit(nogil=True)
def emit(a,start,n,win0,out,cnt):
    # rolling hash of K letters; keep 1 in MOD; pack 42-bit hash | 22-bit window
    P=np.uint64(1099511628211);h=np.uint64(0);top=np.uint64(1)
    for _ in range(K-1):top*=P
    c=0
    for i in range(n):
        if i>=K:h-=np.uint64(a[start+i-K]+1)*top
        h=h*P+np.uint64(a[start+i]+1)
        if i>=K-1:
            z=h^(h>>np.uint64(31));z*=np.uint64(0x9E3779B97F4A7C15);z^=z>>np.uint64(29);z*=np.uint64(0xBF58476D1CE4E5B9);z^=z>>np.uint64(32)
            if z&np.uint64(MOD-1)==0:
                out[c]=((z>>np.uint64(22))<<np.uint64(22))|np.uint64(win0+(i-K//2)//W);c+=1
    cnt[0]=c
@nb.njit(nogil=True)
def share(s,grp,tot,sh,MASK):
    n=len(s);i=0
    while i<n:
        j=i+1;h=s[i]>>np.uint64(22)
        while j<n and (s[j]>>np.uint64(22))==h:j+=1
        g=grp[s[i]&MASK];multi=False
        for k in range(i+1,j):
            if grp[s[k]&MASK]!=g:multi=True;break
        last=-1
        for k in range(i,j):
            w=np.int64(s[k]&MASK)
            if w!=last:
                tot[w]+=1
                if multi:sh[w]+=1
                last=w
        i=j
@nb.njit(nogil=True)
def pairs(s,grp,cap,out,MASK):
    n=len(s);i=0;c=0
    while i<n:
        j=i+1;h=s[i]>>np.uint64(22)
        while j<n and (s[j]>>np.uint64(22))==h:j+=1
        m=j-i
        if m>1 and m<=400:
            for k in range(i,j):
                w=np.int64(s[k]&MASK);e=0;lastg=-1
                for q in range(1,m):
                    o=grp[s[i+(k-i+q)%m]&MASK]
                    if o!=grp[w] and o!=lastg:
                        if c<len(out):out[c]=(np.uint64(w)<<np.uint64(20))|np.uint64(o);c+=1
                        lastg=o;e+=1
                        if e>=cap:break
        i=j
    return c
@nb.njit
def best(p,nw):
    b=np.zeros(nw,np.int32);who=np.full(nw,-1,np.int32);i=0;n=len(p)
    while i<n:
        j=i+1
        while j<n and p[j]==p[i]:j+=1
        w=np.int64(p[i]>>np.uint64(20))
        if j-i>b[w]:b[w]=j-i;who[w]=np.int32(p[i]&np.uint64((1<<20)-1))
        i=j
    return b,who
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True);t0=time.time()
    fs=sorted(glob.glob('norm/*.json'))[:int(sys.argv[2]) if len(sys.argv)>2 else None]
    ms=[];nw=0;G={};L=[]
    for f in fs:
        for x in json.load(open(f,encoding='utf8')):
            if 'Latin' not in (x['lang'] or '') and 'bilingual' not in (x['lang'] or ''):continue
            if x['n']<W:continue
            key=x['bib'] or x['ms'];x['g']=G.setdefault(key,len(G));x['w0']=nw;x['nw']=(x['n']+W-1)//W;nw+=x['nw'];x['chunk']=f[:-5];ms.append(x)
    print('mss',len(ms),'groups',len(G),'windows',nw,flush=True);assert nw<1<<22 and len(G)<1<<20
    grp=np.zeros(nw,np.int32)
    for x in ms:grp[x['w0']:x['w0']+x['nw']]=x['g']
    json.dump(ms,open(out+'/ms.json','w',encoding='utf8'),ensure_ascii=False)
    by={}
    for x in ms:by.setdefault(x['chunk'],[]).append(x)
    parts=[open(f'{out}/p{i}.bin','wb') for i in range(NP)]
    def one(c):
        a=np.fromfile(c+'.bin',np.uint8);r=[]
        for x in by[c]:
            o=np.empty(x['n']//MOD*2+1000,np.uint64);cn=np.zeros(1,np.int64);emit(a,x['start'],x['n'],x['w0'],o,cn);r.append(o[:cn[0]].copy())
        r=np.concatenate(r);r=r[np.argsort(r>>np.uint64(60),kind='stable')];return r
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(one,list(by)):
            e=np.searchsorted(r>>np.uint64(60),np.arange(NP+1,dtype=np.uint64))
            for i in range(NP):r[e[i]:e[i+1]].tofile(parts[i])
    for p in parts:p.close()
    print('fingerprints written',round(time.time()-t0),flush=True)
    M=np.uint64((1<<22)-1);tot=np.zeros(nw,np.int32);sh=np.zeros(nw,np.int32);PP=[]
    qq=[open(f'{out}/q{i}.bin','wb') for i in range(8)]
    for i in range(NP):
        s=np.fromfile(f'{out}/p{i}.bin',np.uint64);s.sort();share(s,grp,tot,sh,M)
        o=np.empty(len(s)*6,np.uint64);c=pairs(s,grp,6,o,M);o=o[:c]
        k=(o>>np.uint64(20))*np.uint64(8)//np.uint64(nw)
        for z in range(8):o[k==z].tofile(qq[z])
        del s,o
        print('part',i,round(time.time()-t0),flush=True)
    for q in qq:q.close()
    B=np.zeros(nw,np.int32);H=np.full(nw,-1,np.int32)
    for z in range(8):
        p=np.fromfile(f'{out}/q{z}.bin',np.uint64);p.sort();b,h=best(p,nw);m=b>0;B[m]=b[m];H[m]=h[m]
    np.savez(out+'/win.npz',tot=tot,sh=sh,best=B,who=H,grp=grp)
    print('DONE',round(time.time()-t0),'best-partner histogram',np.bincount(np.minimum(B,30)))
