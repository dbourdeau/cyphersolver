"""Writing the machine did not turn into text, from the layout alone, and runs that look like an unknown script.
usage: layout.py data_dir out_dir [workers]
skipped.tsv: kind  empty-zone (a text zone with no line), gap (a hole of 4+ lines inside a column), thin-page (few lines on a page between full ones), foot (lines missing low on the page is not measurable without the image)
runs.tsv: 4+ consecutive lines graded Bad/Very_Bad on a page whose book is otherwise read well, with letter statistics: ic (index of coincidence), rep (share of letter trigrams that come back), lat (letter-model score)"""
import sys,os,glob,gzip,json,time,re,collections,numpy as np
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import core
B={'Good':0,'Acceptable':1,'Bad':2,'Very_Bad':3}
TZ=('MainZone','MarginTextZone','TitlePageZone','text')
# passages that quote Greek come out as nonsense: skip runs within 40 lines of the word
GR=re.compile(r'\bg[rͬ]?[eęȩ]c[aeiouęȩ]|sibill|sybill',re.I)
def stats(t,lp):
    x=core.enc(t).astype(int);y=x[(x>0)&(x<24)];n=len(y)
    if n<30:return None
    c=np.bincount(y,minlength=24);ic=(c*(c-1)).sum()/(n*(n-1));k=y[:-2]*576+y[1:-1]*24+y[2:];u,m=np.unique(k,return_counts=True)
    z=np.r_[0,0,np.where(x>24,0,x)];s=float(np.mean(lp[(z[:-2]*25+np.minimum(z[1:-1],24))*25+np.minimum(z[2:],24)])) if len(x)>2 else 0
    return n,round(float(ic),4),round(float(m[m>1].sum()/len(k)),2),round(s,2),round(float((c[[1,5,9,14,20]].sum())/n),2)
def work(a):
    f,vd=a;lp=np.load(vd+'/lp.npy');S=[];Q=[]
    for s in gzip.open(f,'rt',encoding='utf8'):
        j=json.loads(s);P=j['pages'];ID=(j['id'],j.get('d0'),j.get('lang'),j.get('man'))
        nl=np.array([len(p['l']) for p in P])
        if nl.sum()<200:continue
        al=[l for p in P for l in p['l']];g=np.array([B.get(l[7],1) for l in al]);bm=g.mean();hh=np.median([l[5] for l in al]) or 40
        for i,p in enumerate(P):
            c=collections.defaultdict(list)
            for l in p['l']:c[l[0]].append(l)
            nb=np.median(nl[max(0,i-3):i+4]) if len(P)>6 else 0
            if nb>=15 and nl[i]<=.15*nb and 3<i<len(P)-4:S.append(('thin-page',*ID,p['p'],int(nl[i]),round(float(nb)),'',' / '.join(l[6] for l in p['l'])[:90]))
            for k,z in enumerate(p['z']):
                if z[0] not in TZ:continue
                L=sorted(c.get(k,[]),key=lambda l:l[3])
                if not L:
                    if z[4]>1.2*hh and z[3]>3*hh:S.append(('empty-zone',*ID,p['p'],round(z[4]/hh,1),round(z[3]/hh,1),f'{z[0]} {z[1]},{z[2]},{z[3]},{z[4]}',''))
                    continue
                if z[0]!='MainZone' or len(L)<6:continue
                y=np.array([l[3] for l in L]);pit=np.median(np.diff(y)) or hh;d=np.diff(np.r_[y,z[2]+z[4]]);d[-1]-=hh
                for q in np.flatnonzero(d>5*max(pit,.6*hh)):S.append(('gap',*ID,p['p'],round(float(d[q]/max(pit,1)),1),len(L),f'{z[0]} {z[1]},{int(y[q]+pit)},{z[3]},{int(d[q]-pit)}',L[q][6][:60]))
        if bm<1.3:
            k=0;pi=[i for i,p in enumerate(P) for _ in p['l']];n=len(al);fst=np.r_[0,np.cumsum(nl)]
            while k<n:
                if g[k]<2:k+=1;continue
                e=k
                while e+1<n and pi[e+1]==pi[k] and (g[e+1]>=2 or (e+2<n and g[e+2]>=2 and pi[e+2]==pi[k])):e+=1
                if e-k>=3:
                    t='\n'.join(l[6] for l in al[k:e+1]);st=None if GR.search(' '.join(l[6] for l in al[max(0,k-40):e+41])) else stats(t,lp)
                    a,b_=fst[pi[k]],fst[pi[k]+1];out=(g[a:b_].sum()-g[k:e+1].sum())/max(b_-a-(e-k+1),1) if b_-a-(e-k+1)>=6 else 9
                    nbp=np.r_[g[fst[max(0,pi[k]-2)]:a],g[b_:fst[min(len(P),pi[k]+3)]]]
                    if st:Q.append((round(float(out),2),round(float(nbp.mean()),2) if len(nbp) else 9,min(pi[k],len(P)-1-pi[k]),*ID,P[pi[k]]['p'],k,e-k+1,round(float(bm),2),round(float(g[k:e+1].mean()),2),*st,t.replace('\n',' / ')[:300]))
                k=e+1
    return S,Q
if __name__=='__main__':
    d,vd,od=sys.argv[1:4];n=int(sys.argv[4]);t0=time.time();os.makedirs(od,exist_ok=True);S=[];Q=[]
    with Pool(n) as p:
        for s,q in p.imap(work,[(f,vd) for f in sorted(glob.glob(d+'/*.jsonl.gz'))]):S+=s;Q+=q
    for nm,r in(('skipped',S),('runs',Q)):open(f'{od}/{nm}.tsv','w',encoding='utf8').writelines('\t'.join(str(v).replace('\t',' ') for v in x)+'\n' for x in r)
    print(collections.Counter(x[0] for x in S),'runs',len(Q),round(time.time()-t0),'s')
