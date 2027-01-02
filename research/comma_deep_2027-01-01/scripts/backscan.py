"""Passages written backwards (word by word or whole lines), found by the letters alone.
For every letter: how well does the letter model read it from right to left, minus how well from left to right. The sum is followed along the page and every
stretch where it climbs is kept, so misread letters and wrong word breaks cost little. Two models are added up: with word breaks and without.
kinds  rev = backwards;  rev+v = backwards and vowels moved one on (a>b e>f i>k o>p u>x);  controls: rev+c1, rev+c2 = backwards with wrong vowel letters, fwd+c1 = those letters alone
usage: backscan.py train data_file model.npy | backscan.py scan data_dir vocab_dir model.npy out.tsv workers [min_score]
Columns: kind, score, letters, words known backwards, words known as written, words, id, date, man, page, first line, last line, x, y, text, text turned."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1');os.environ.setdefault('NUMBA_NUM_THREADS','1')
import sys,gzip,glob,json,time,collections,numpy as np
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import core
from numba import njit
KIND=['rev','rev+v','rev+c1','rev+c2'];DEC=np.stack([np.arange(26,dtype=np.uint8)]+[core._map(dict(zip(v,'aeiou'))) for v in('bfkpx','cglqr','mszgl')])
@njit(cache=True)
def tris(x,sp,ns):
    a=b=0;p=q=0
    for c in x:
        if c==25:c=0
        if c or b:
            sp[(a*25+b)*25+c]+=1;a,b=b,c
        if 0<c<24:ns[(p*25+q)*25+c]+=1;p,q=q,c
@njit(cache=True)
def scan(x,D,ls,ln,T,out):
    """climbing stretches of the summed gain; x has single breaks only"""
    n=len(x);m=0
    for k in range(len(D)):
        d=D[k];s=0.;st=0;bs=0.;be=0;p=q=0;i=2
        while i<n:
            a,b,c=x[i-2],x[i-1],x[i];g=0.
            g+=.5*(ls[(d[c]*25+d[b])*25+d[a]]-ls[(a*25+b)*25+c])
            if 0<c<24:
                if p and q:g+=.5*(ln[(d[c]*25+d[q])*25+d[p]]-ln[(p*25+q)*25+c])
                p,q=q,c
            if g>3.:g=3.
            if g<-3.:g=-3.
            if s<=0:s=0.;st=i;bs=0.
            s+=g-.05
            if s>bs:bs=s;be=i
            if s<=0 or bs-s>12. or i==n-1:
                if bs>=T and m<len(out):
                    out[m,0]=k;out[m,1]=st;out[m,2]=be+1;out[m,3]=int(bs*10);m+=1
                if bs>=T and be+1<i:i=be+1;p=q=0
                s=0.;bs=0.
            i+=1
    return m
def squeeze(x):
    """breaks single; returns codes and their places"""
    y=np.where(x==25,0,x);keep=np.ones(len(y),bool);keep[1:]=~((y[1:]==0)&(y[:-1]==0));return y[keep].copy(),np.flatnonzero(keep)
def known(y,df):
    i=0;f=b=w=0;n=len(y)
    while i<n:
        if y[i]==0:i+=1;continue
        j=i
        while j<n and y[j]:j+=1
        if 4<=j-i<=24:
            w+=1;f+=core.wdf(y,i,j,df)>=100;r=y[i:j][::-1].copy();b+=core.wdf(r,0,j-i,df)>=100
        i=j
    return f,b,w
def init(v,m,t):
    global DF,LS,LN,T;DF=np.load(v+'/df.npy',mmap_mode='r');z=np.load(m);LS,LN=z[0],z[1];T=t
def text(y):return ''.join(core.A[c-1] if 0<c<24 else '·' if c==24 else ' ' for c in y)
def work(f):
    R=[];out=np.zeros((4000,4),np.int64)
    for s in gzip.open(f,'rt',encoding='utf8'):
        j=json.loads(s)
        for p in j['pages']:
            L=p['l']
            if not L:continue
            x=core.enc('\n'.join(l[6] for l in L));st=np.concatenate([[0],np.cumsum([len(l[6])+1 for l in L])])
            if len(x)<12:continue
            y,pos=squeeze(x)
            for k,a,b,sc in out[:scan(y,DEC,LS,LN,T,out)]:
                seg=y[a:b];z=DEC[k][seg];_,kb,w=known(z,DF);kf,_,_=known(seg,DF);l0=int(np.searchsorted(st,pos[a],'right')-1);l1=int(np.searchsorted(st,pos[b-1],'right')-1);l=L[l0]
                R.append((KIND[k],sc/10,int(((seg>0)&(seg<24)).sum()),kb,kf,w,j['id'],j['d0'],j['man'],p['p'],l0,l1,round(l[2]/max(p['w'],1),2),round(l[3]/max(p['h'],1),2),text(seg)[:400],text(z[::-1])[:400]))
    return R
if __name__=='__main__':
    if sys.argv[1]=='train':
        sp=np.zeros(25**3,np.int64);ns=sp.copy()
        for n,s in enumerate(gzip.open(sys.argv[2],'rt',encoding='utf8')):
            if n>=300:break
            for p in json.loads(s)['pages']:tris(core.enc('\n'.join(l[6] for l in p['l'])),sp,ns)
        np.save(sys.argv[3],np.stack([core.logprob(sp),core.logprob(ns)]));print(n,'books',ns.sum(),'letters')
    else:
        d,v,m,o,n=sys.argv[2:7];t=float(sys.argv[7]) if len(sys.argv)>7 else 14.;t0=time.time();C=collections.Counter();fs=sorted(glob.glob(d+'/*.jsonl.gz')) if os.path.isdir(d) else [d]
        with open(o,'w',encoding='utf8') as w,Pool(int(n),init,(v,m,t)) as P:
            for i,R in enumerate(P.imap_unordered(work,fs)):
                for r in R:w.write('\t'.join(map(str,r))+'\n');C[r[0]]+=1
                print(i+1,round(time.time()-t0),dict(C),flush=True)
