"""Chooses pages for the second reading: flyleaves (first 5 and last 5 images with any writing, covers included) and pages with odd writing outside the text block.
usage: pick_pages.py data_dir vocab_dir out.json host [host ...]
Margin pages: lines in a margin zone, or above, below or beside the text block, with a word of 4+ letters that no more than 2 books have; the 6 pages a book with most such letters, clean readings first."""
import sys,gzip,json,glob,os,collections,numpy as np
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import core
def init(v,h):
    global DF,H;DF=np.load(v+'/df.npy',mmap_mode='r');H=h
def odd(t):
    x=core.enc(t);i=0;u=0;n=len(x)
    while i<n:
        if x[i]==0 or x[i]>=24:i+=1;continue
        k=i
        while k<n and 0<x[k]<24:k+=1
        if 4<=k-i<=20 and core.wdf(x,i,k,DF)<=2:u+=k-i
        i=k
    return u
def go(f):
    o=[]
    for s in gzip.open(f,'rt',encoding='utf8'):
        j=json.loads(s)
        if not any(h in j['man'] for h in H):continue
        P=j['pages'];F={p['p'] for p in P[:5]+P[-5:]};M=[]
        for p in P:
            if p['p'] in F:continue
            z=p['z'];L=p['l'];main=[l for l in L if 0<=l[0]<len(z) and z[l[0]][0] in('MainZone','text','')]
            if len(main)<8:continue
            x0,x1=np.percentile([l[2] for l in main],5),np.percentile([l[2]+l[4] for l in main],95);y0,y1=min(l[3] for l in main),max(l[3]+l[5] for l in main);u=0
            for l in L:
                nm=z[l[0]][0] if 0<=l[0]<len(z) else ''
                if 'Margin' in nm or l[2]>x1 or l[2]+l[4]<x0 or (nm not in('MainZone','text','','RunningTitleZone','NumberingZone') ):u+=min(odd(l[6]),30)*(1 if l[7] in('Good','Acceptable') else .4)
            if u>=6:M.append((u,p['p']))
        M.sort(reverse=True);o.append(dict(id=j['id'],d0=j['d0'],man=j['man'],n=len(P),fly=[p['p'] for p in P[:5]+P[-5:]],margin=[q for _,q in M[:6]],margin_all=len(M)))
    return o
if __name__=='__main__':
    d,v,o=sys.argv[1:4]
    with Pool(3,init,(v,sys.argv[4:])) as P:R=[r for q in P.imap_unordered(go,sorted(glob.glob(d+'/*.gz'))) for r in q]
    json.dump(R,open(o,'w',encoding='utf8'));print(len(R),'books',sum(len(set(r['fly'])) for r in R),'flyleaf pages',sum(len(r['margin']) for r in R),'margin pages of',sum(r['margin_all'] for r in R))
