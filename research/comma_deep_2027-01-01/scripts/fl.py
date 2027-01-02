"""Shared reader for the flat text (flat.py). books(f) gives one Book per manuscript: id, date, lang, man, L (lines), PG (page of each line), x (core codes of '\\n'.join(L)), ls (start of each line in x)."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1');os.environ.setdefault('NUMBA_NUM_THREADS','1')
import sys,gzip,glob,numpy as np
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import core
LUT=np.full(26,255,np.uint8);LUT[0]=LUT[25]=32
for c,i in core.IX.items():LUT[i]=ord(c)
class Book:
    def __init__(s,h,L,PG):
        s.id,s.date,s.lang,s.man=(h.split('\t')+['']*4)[:4];s.L=L;s.PG=PG
    def prep(s):
        t='\n'.join(s.L);s.x=core.enc(t);s.ls=np.r_[0,np.flatnonzero(s.x==25)+1];return s
    def asc(s):
        """lower-case letters with breaks as spaces, other signs dropped; idx gives the place in x"""
        y=LUT[s.x];k=y!=255;s.idx=np.flatnonzero(k);return y[k].tobytes()
    def line(s,pos):return int(np.searchsorted(s.ls,pos,'right')-1)
    def head(s):return [s.id,s.date,s.man]
def books(f):
    h=None;L=[];P=[];p=''
    for s in gzip.open(f,'rt',encoding='utf8',newline='\n'):
        s=s[:-1]
        if s[:1]=='\x01':
            if h is not None and L:yield Book(h,L,P).prep()
            h=s[1:];L=[];P=[]
        elif s[:1]=='\x02':p=s[1:]
        else:L.append(s);P.append(p)
    if h is not None and L:yield Book(h,L,P).prep()
def files(d):return sorted(glob.glob(d+'/*.tx.gz'),key=os.path.getsize,reverse=True) if os.path.isdir(d) else [d]
def run(work,d,n,out,key=None,init=None,args=()):
    import time;t=time.time();R=[]
    with Pool(int(n),init,args) as P:
        for i,r in enumerate(P.imap_unordered(work,files(d))):R+=r;print(i+1,round(time.time()-t),len(R),flush=True)
    if key:R.sort(key=key)
    with open(out,'w',encoding='utf8',newline='\n') as w:
        for r in R:w.write('\t'.join(str(c).replace('\t',' ').replace('\n',' / ') for c in r)+'\n')
