"""Acrostics: first letters of lines, of the lines with a large initial, and last letters, read downwards within a page column or across a book's initials.
Score = log odds of a letter model without word breaks against the book's own initial-letter frequencies, best stretch; the same letters shuffled are the control.
usage: acro.py data_dir out.tsv [workers] [model.npy]"""
import sys,os,glob,gzip,json,time,unicodedata,random,numpy as np
from numba import njit
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import core
def strip(t):return ''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
def model(f,out):
    c=np.ones((24,24,24))*.05
    for k,s in enumerate(gzip.open(f,'rt',encoding='utf8')):
        if k>=150:break
        for p in json.loads(s)['pages']:
            for l in p['l']:
                if l[7] in('Good','Acceptable'):
                    x=core.enc(l[6]).astype(int);x=x[(x>0)&(x<24)]
                    if len(x)>5:np.add.at(c,(x[:-2],x[1:-1],x[2:]),1)
    b=c.sum(0);u=b.sum(0)/b.sum();b2=(b+30*u)/(b.sum(1,keepdims=True)+30);np.save(out,np.log((c+15*b2[None])/(c.sum(2,keepdims=True)+15)).astype(np.float32))
@njit(cache=True)
def best(x,lp,lu):
    n=len(x);cur=0.;bs=0.;st=0;a=0;b=0
    for i in range(2,n):
        v=-6. if x[i]==0 or x[i-1]==0 or x[i-2]==0 else min(2.5,lp[x[i-2],x[i-1],x[i]]-lu[x[i]])
        if cur<=0:cur=0.;st=i-2
        cur+=v
        if cur>bs:bs=cur;a=st;b=i+1
    return bs,a,b
def let(t,last=False):
    c=core.enc(t).astype(int);c=c[(c>0)&(c<24)];return (c[-1] if last else c[0]) if len(c) else 0
def work(a):
    f,mf=a;lp=np.load(mf);R=[]
    for s in gzip.open(f,'rt',encoding='utf8'):
        j=json.loads(s);rng=np.random.default_rng(len(s));seqs=[];ini=[]
        for p in j['pages']:
            d={};
            for l in p['l']:
                if 0<=l[0]<len(p['z']) and p['z'][l[0]][0]=='MainZone':d.setdefault(l[0],[]).append(l)
                if l[1] in('DropCapitalLine','HeadingLine') or (l[0]<len(p['z']) and l[0]>=0 and 'DropCapital' in p['z'][l[0]][0]):
                    c=let(l[6])
                    if c and len(l[6])<=3:ini.append(c)
            for k,L in d.items():
                if len(L)>=8:
                    L.sort(key=lambda l:l[3]);seqs.append((p['p'],'first',np.array([let(l[6]) for l in L])))
        if len(ini)>=8:seqs.append(('book','initials',np.array(ini)))
        for kd in('first','initials'):
            Q=[q for q in seqs if q[1]==kd]
            if not Q:continue
            u=np.bincount(np.concatenate([q[2] for q in Q]),minlength=24)+1.;u[0]=1;lu=np.log(u/u.sum())
            for pg,_,x in Q:
                for ctl in(0,1):
                    y=rng.permutation(x) if ctl else x
                    b,i,e=best(y,lp,lu)
                    if b>=7 and len(set(y[i:e]))>=5:R.append((round(b,1),'control' if ctl else 'real',kd,j['id'],j.get('d0'),j['man'],pg,i,e-i,''.join(core.A[c-1] if c else '.' for c in y[i:e])))
    return R
if __name__=='__main__':
    d,out=sys.argv[1:3];n=int(sys.argv[3]);mf=sys.argv[4];t0=time.time();fs=sorted(glob.glob(d+'/*.jsonl.gz'))
    if not os.path.exists(mf):model(fs[0],mf)
    with Pool(n) as p:R=sorted(sum(p.imap(work,[(f,mf) for f in fs]),[]),key=lambda r:-r[0])
    open(out,'w',encoding='utf8').writelines('\t'.join(map(str,r))+'\n' for r in R)
    for t in(7,9,11,13,16,20):print(t,{k:sum(r[0]>=t and r[1]==k for r in R) for k in('real','control')})
    print(round(time.time()-t0),'s')
