"""Rare words that become a common word when their syllables are put in reverse order (nemido = domine). usage: sylscan.py data_dir vocab_dir out.tsv workers [min_len]
A syllable is any piece of up to 5 letters with a vowel; all divisions into 2-4 pieces are tried. kind: rev = order reversed; ctl = same pieces in their order, letters turned round inside each
(the false-alarm rate); whole words read backwards are left out (wordscan.py has them). Columns: kind, pieces, length, df as written, df turned, id, date, man, page, line number, x, y, word, turned, line."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1');os.environ.setdefault('NUMBA_NUM_THREADS','1')
import sys,gzip,glob,json,time,collections,numpy as np
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import core
from numba import njit
@njit(cache=True)
def isv(c):return c==1 or c==5 or c==9 or c==14 or c==20 or c==22
@njit(cache=True)
def best(x,i,L,df,ctl,b,o):
    """best turned form: df, pieces, form in o"""
    bd=0;bk=0
    for c1 in range(1,L):
        for c2 in range(c1,L):            # c2==c1: two pieces
            for c3 in range(c2,L):        # c3==c2: no third cut
                if c2==c1 and c3!=c2:continue
                cut=(0,c1,c2,c3,L);k=0;ok=True
                for q in range(4):
                    a,e=cut[q],cut[q+1]
                    if e==a:continue
                    k+=1;v=0
                    for m in range(a,e):v+=isv(x[i+m])
                    if v==0 or e-a>5:ok=False;break
                if not ok:continue
                p=0
                if ctl:
                    for q in range(4):
                        for m in range(cut[q+1]-1,cut[q]-1,-1):b[p]=x[i+m];p+=1
                else:
                    for q in range(3,-1,-1):
                        for m in range(cut[q],cut[q+1]):b[p]=x[i+m];p+=1
                same=True;back=True
                for m in range(L):
                    if b[m]!=x[i+m]:same=False
                    if b[m]!=x[i+L-1-m]:back=False
                if same or back:continue
                h1,h2=core._h(b,0,L);d=min(df[h1],df[h2])
                if d>bd:
                    bd=d;bk=k
                    for m in range(L):o[m]=b[m]
    return bd,bk
@njit(cache=True)
def scan(x,df,mn,out,form):
    n=len(x);i=0;c=0;b=np.zeros(64,np.uint8);o=np.zeros(64,np.uint8)
    while i<n:
        if x[i]==0 or x[i]>=24:
            i+=1;continue
        j=i
        while j<n and 1<=x[j]<24:j+=1
        L=j-i
        if mn<=L<=16 and (i==0 or x[i-1]!=24) and (j==n or x[j]!=24):
            p,q=core._h(x,i,j);a=min(df[p],df[q])
            if a<=3:
                for ctl in range(2):
                    d,k=best(x,i,L,df,ctl,b,o)
                    if d>=100 and c<len(out):
                        out[c,0]=i;out[c,1]=j;out[c,2]=ctl;out[c,3]=k;out[c,4]=a;out[c,5]=d
                        for m in range(L):form[c,m]=o[m]
                        c+=1
        i=j
    return c
def init(v,mn):
    global DF,MN;DF=np.load(v+'/df.npy',mmap_mode='r');MN=mn
def work(f):
    R=[];out=np.zeros((200000,6),np.int64);form=np.zeros((200000,16),np.uint8)
    for s in gzip.open(f,'rt',encoding='utf8'):
        j=json.loads(s);L=[(p,l) for p in j['pages'] for l in p['l']];x=core.enc('\n'.join(l[6] for _,l in L))
        if not len(x):continue
        st=np.concatenate([[0],np.cumsum([len(l[6])+1 for _,l in L])]);c=scan(x,DF,MN,out,form)
        for t in range(c):
            a,b,k,ch,da,dp=out[t];n=int(np.searchsorted(st,a,'right')-1);p,l=L[n];w=''.join(core.A[q-1] for q in x[a:b])
            R.append(('ctl' if k else 'rev',ch,b-a,da,dp,j['id'],j['d0'],j['man'],p['p'],n,round(l[2]/max(p['w'],1),2),round(l[3]/max(p['h'],1),2),w,''.join(core.A[q-1] for q in form[t,:b-a]),l[6].replace('\t',' ')))
    return R
if __name__=='__main__':
    d,v,o,n=sys.argv[1:5];mn=int(sys.argv[5]) if len(sys.argv)>5 else 5;t=time.time();C=collections.Counter();fs=sorted(glob.glob(d+'/*.jsonl.gz')) if os.path.isdir(d) else [d]
    with open(o,'w',encoding='utf8') as w,Pool(int(n),init,(v,mn)) as P:
        for i,R in enumerate(P.imap_unordered(work,fs)):
            for r in R:w.write('\t'.join(map(str,r))+'\n');C[r[0]]+=1
            print(i+1,round(time.time()-t),dict(C),flush=True)
