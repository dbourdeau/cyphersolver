"""One pass over every line of every book, using the page layout as well as the letters.
usage: scanpos.py pages_dir vocab_dir out_dir [workers]
Writes  lines.tsv  lines whose letters fit the model badly, or too few letters for their width, or that decipher with a key, with their place on the page
        marks.tsv  dots, colons or digits standing where vowels should be
        acro.tsv   first letters of lines read downwards
Place: E near an explicit/amen/deo gratias, L last written pages, F first pages, M margin, I isolated from the text block, B below it, A above it."""
import sys,os,glob,gzip,json,time,re,unicodedata,random,numpy as np
from numba import njit
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import core
from core import NL,OTHER,wdf
A=core.A;V='aeiou';r=random.Random(5);KEYS={}
for k in (1,2,3,-1,-2,-3):KEYS['vowel%+d'%k]={A[(A.index(v)+k)%23]:v for v in V}
for k in (1,2,3,4):KEYS['cycle+%d'%k]={V[(i+k)%5]:v for i,v in enumerate(V)}
KEYS['vmirror']=dict(zip('uoiea',V))
for k in (1,2,3,-1,-2,-3,11):KEYS['shift%+d'%k]={A[(i+k)%23]:c for i,c in enumerate(A)}
KEYS['atbash']={A[22-i]:c for i,c in enumerate(A)}
KEYS['albam']={A[(i+12)%23]:c for i,c in enumerate(A)}
REAL=len(KEYS)
while len(KEYS)<REAL+12:
    c=r.sample([x for x in A if x not in V],5)
    if not any(sum(a==b for a,b in zip(c,q))>1 for q in list(KEYS.values())[:6]):KEYS['ctlv%d'%len(KEYS)]=dict(zip(c,V))
while len(KEYS)<REAL+20:
    c=list(A);r.shuffle(c);KEYS['ctla%d'%len(KEYS)]=dict(zip(c,A))
NAMES=list(KEYS)+['reversed'];NK=len(NAMES)
D=np.tile(np.arange(26,dtype=np.uint8),(NK,1))
for q,m in enumerate(KEYS.values()):
    for c,v in m.items():D[q,core.IX[c]]=core.IX[v]
@njit(cache=True)
def keys(x,df,lp,D,out,LO,HI):
    """per line: best key and its gain over unknown words, known words made by it; out rows line,key,gain*100,score*100,letters,known letters"""
    n=len(x);s=0;m=0;ln=0;K=len(D);W=np.zeros((400,2),np.int64);lg=np.zeros(K);kn=np.zeros(K);y=np.zeros(32,np.uint8)
    while s<n:
        e=s
        while e<n and x[e]!=NL:e+=1
        nw=0;L=0;al=0;i=s
        while i<e:
            if x[i]==0:i+=1;continue
            j=i
            while j<e and x[j]:j+=1
            al+=j-i
            if 3<=j-i<=24 and nw<400 and wdf(x,i,j,df)<=LO:
                W[nw,0]=i;W[nw,1]=j;nw+=1;L+=j-i
            i=j
        if L>=8:
            raw=0.;nt=0;lg[:]=0;kn[:]=0
            for w in range(nw):
                i0=W[w,0];j0=W[w,1];a=0;b=0
                for i in range(i0,j0+1):
                    c=x[i] if i<j0 else 0
                    raw+=lp[(a*25+b)*25+c];nt+=1;a,b=b,c
                for k in range(K):
                    a=0;b=0;ch=0
                    for i in range(j0-i0):
                        c=x[j0-1-i] if k==K-1 else D[k,x[i0+i]]
                        y[i]=c;ch+=c!=x[i0+i];lg[k]+=lp[(a*25+b)*25+c];a,b=b,c
                    lg[k]+=lp[(a*25+b)*25]
                    if ch>=2 and j0-i0>=4:
                        q=wdf(y,0,j0-i0,df)
                        if q>=HI:kn[k]+=(j0-i0-3)*np.log10(3.*q/HI)
            bk=-1;bs=0.
            for k in range(K):
                v=(lg[k]-raw)+3*kn[k]
                if v>bs and lg[k]/nt>-3.3:bs=v;bk=k
            if bk>=0 and bs>7 and m<len(out):
                out[m,0]=ln;out[m,1]=bk;out[m,2]=int(100*(lg[bk]-raw));out[m,3]=int(100*lg[bk]/nt);out[m,4]=L;out[m,5]=int(100*kn[bk]);out[m,6]=al;m+=1
        s=e+1;ln+=1
    return m
EXP=re.compile(r'expl[iı]c|f[iı]n[iı]t|am[eẽ]n|gr[aã]?[cꝯt][iı]as|deo gr|scr[iı]ps|qu[iı] me scr|hic l[iı]ber|[iı]ste l[iı]ber',re.I)
base=lambda t:''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
MK=re.compile(r'(?:[b-df-hj-np-tv-xz]{1,3}[.:·;⁘∴…]+){3,}[b-df-hj-np-tv-xz]{1,3}',re.I)
MD=re.compile(r'(?<!\w)(?=\w*[a-z]\w*[1-5]\w*[a-z])(?=(?:\w*[1-5]){2})[b-df-hj-np-tv-z1-5]{4,}(?!\w)',re.I)
GEO=('MainZone','text','')
def acro(T,lp,rng,res,tag):
    """windows of 9-40 line initials that read like a text, against 1 shuffle of the same letters"""
    s=''.join(T)
    for ctl in (0,1):
        u=s
        if ctl:
            z=list(s);rng.shuffle(z);u=''.join(z)
        c=core.enc(u.lower()).astype(int);n=len(c)
        if n<9:return
        q=np.array([lp[(c[i-2]*25+c[i-1])*25+c[i]] if (c[i-2:i+1]>0).all() and (c[i-2:i+1]<24).all() else -9. for i in range(2,n)])+2.55
        best=cur=0.;st=a=b=0
        for i,v in enumerate(q):
            if cur<=0:cur=0.;st=i
            cur+=v
            if cur>best:best=cur;a,b=st,i+3
        if best>=7 and len(set(u[a:b].lower()))>=6:res.append((round(best,1),'control' if ctl else 'real',*tag,u[a:b]))
LO=HI=0
BAD={'Good':0,'Acceptable':1,'Bad':2,'Very_Bad':3,'Very Bad':3}
def setn(vd):
    global LO,HI
    N=sum(1 for _ in open(vd+'/docs.tsv',encoding='utf8'));LO=max(2,round(.0005*N));HI=max(6,round(.006*N))
def book(j,df,lp,O):
    P=j['pages'];T=[];Z=[];GR=[];rng=random.Random(str(j['id']));ID=(j['id'],j.get('d0'),j.get('lang'),j.get('man'))
    for pi,p in enumerate(P):
        nz=len(p['z'])
        for l in p['l']:
            T.append(l[6].replace('\n',' '));Z.append((pi,p['z'][l[0]][0] if 0<=l[0]<nz else '',l[0]));GR.append(l[2:6]+[BAD.get(l[7],1)])
    n=len(T)
    if not n:return [],[],[]
    if n>len(O):return [],[],[]
    x=core.enc('\n'.join(T)+'\n');m=core.oddness(x,df,lp,O);o=O[:m].copy();sc=o[:,5]/np.maximum(o[:,6],1);ok=o[:,2]>=10
    med=np.median(sc[ok]) if ok.sum()>=30 else -2.75;mad=max(1.48*np.median(abs(sc[ok]-med)),.12) if ok.sum()>=30 else .25
    z=np.where(ok,(med-sc)/mad,0.);G=np.array(GR,float);w=G[:,2];bad=G[:,4];main=np.array([g[1] in GEO for g in Z]);al=o[:,2]
    good=main&(al>=12)&(w>0);hh=np.median(G[good,3]) if good.sum()>20 else 50.
    dens=np.log(np.maximum(al,.5)/np.maximum(w,1));dm=np.median(dens[good]) if good.sum()>20 else 0;dd=max(1.48*np.median(abs(dens[good]-dm)),.1) if good.sum()>20 else 1e9
    dz=np.where(w>4*hh,(dm-dens)/dd,0.);pg=np.array([g[0] for g in Z]);wr=sorted(set(pg.tolist()));lastp=set(wr[-3:]);firstp=set(wr[:3])
    kr=np.zeros((n+5,7),np.int64);mk=keys(x,df,lp,D,kr,LO,HI);g=np.zeros(n);g[kr[:mk,0]]=(kr[:mk,2]+3*kr[:mk,5])/100;KR={int(a[0]):a for a in kr[:mk]}
    # mean of the 12 neighbours, without the line itself: oddness and grade
    def nbr(v):
        c=np.concatenate([[0.],np.cumsum(v)]);i=np.arange(n);lo=np.maximum(0,i-6);hi=np.minimum(n,i+7);return (c[hi]-c[lo]-v)/np.maximum(hi-lo-1,1)
    nb=nbr(np.clip(z,-2,6));bn=nbr(bad)
    soft=np.flatnonzero((g>=10)|((z>=2.5)&(nb<1.5))|((bad>=3)&(bn<1.3)&(w>4*hh)&(al>=5))|((dz>=4)&(w>6*hh)&(al>0)))
    ex=[i for i,t in enumerate(T) if EXP.search(t)];cm=len(ex)>=max(12,n/60);exs=set(i for e in (ex[-3:] if cm else ex) for i in range(e,e+6))
    first=np.searchsorted(pg,np.arange(len(P)+1));lim={};R=[];Mk=[];Ac=[]
    def place(i):
        a=pg[i];lo,hi=first[a],first[a+1]
        if a not in lim:
            M=np.flatnonzero(main[lo:hi]&(w[lo:hi]>3*hh))+lo
            lim[a]=(np.percentile(G[M,1],4),np.percentile(G[M,1]+G[M,3],96)) if len(M)>=8 else (-1e9,1e9)
        t,b=lim[a];q=''
        if G[i,1]+G[i,3]<t-.3*hh:q+='A'
        if G[i,1]>b+.3*hh:q+='B'
        if i in exs:q+='E'
        if a in firstp:q+='F'
        if w[i]>3*hh:
            k=np.r_[max(lo,i-4):i,i+1:min(hi,i+5)];k=k[abs(G[k,0]-G[i,0])<8*hh]
            if not (abs(G[k,1]-G[i,1])<2.2*hh).any():q+='I'
        if a in lastp:q+='L'
        if 'Margin' in Z[i][1]:q+='M'
        return q
    for i in soft.tolist():
        pl=place(i);hot=bool(pl);k=KR.get(i)
        if g[i]>=(10 if hot else 15) or (z[i]>=(3 if hot else 5) and nb[i]<1.2) or (bad[i]>=3 and bn[i]<1.3 and z[i]>=(1 if hot else 2.5)) or (hot and dz[i]>=5 and w[i]>6*hh and bn[i]<1.3):
            kn=NAMES[k[1]] if k is not None else '-';t=T[i]
            dec='' if k is None else t[::-1] if kn=='reversed' else decode_k(t,D[k[1]])
            R.append((*ID,P[pg[i]]['p'],i,pl,Z[i][1],round(z[i],1),round(nb[i],1),round(dz[i],1),int(bad[i]),round(bn[i],1),kn,round(g[i],1),k[5]/100 if k is not None else 0,round(med,2),*GR[i][:4],int(al[i]),t,dec))
    full='\n'.join(T);nl=np.flatnonzero(x==NL);hit={}
    for q,rx in (('dots',MK),('digits',MD)):
        for f in rx.finditer(full):hit.setdefault((q,int(np.searchsorted(nl,f.start()))),[]).append(f[0])
    for (q,i),f in hit.items():Mk.append((q,*ID,P[pg[i]]['p'],i,place(i),len(f),round(nb[i],1),T[i]))
    I=np.flatnonzero(main);s=0
    for e in range(1,len(I)+1):
        if e==len(I) or pg[I[e]]!=pg[I[s]] or Z[I[e]][2]!=Z[I[s]][2]:
            if e-s>=9:acro([next((c for c in base(T[i]) if c.isalpha()),'.') for i in I[s:e]],lp,rng,Ac,(*ID,P[pg[I[s]]]['p']))
            s=e
    return R,Mk,Ac
def decode_k(s,M):
    c=core.enc(s);return ''.join(A[M[v]-1] if 1<=v<=23 else h for v,h in zip(c.tolist(),s))
def work(a):
    f,vd=a;setn(vd);df=np.load(vd+'/df.npy',mmap_mode='r');lp=np.load(vd+'/lp.npy');O=np.zeros((400000,7));Q=([],[],[])
    for s in gzip.open(f,'rt',encoding='utf8'):
        for q,r_ in zip(Q,book(json.loads(s),df,lp,O)):q.extend(r_)
    return Q
if __name__=='__main__':
    pd,vd,od=sys.argv[1:4];n=int(sys.argv[4]) if len(sys.argv)>4 else 8;os.makedirs(od,exist_ok=True);t0=time.time()
    F=[open(f'{od}/{k}.tsv','w',encoding='utf8') for k in ('lines','marks','acro')];c=[0]*3
    fs=sorted(glob.glob(pd+'/*.jsonl.gz'));fs=fs[::int(os.environ.get('EVERY','1'))]
    with Pool(n) as p:
        for Q in p.imap(work,[(f,vd) for f in fs]):
            for i,(o,q) in enumerate(zip(F,Q)):o.writelines('\t'.join(str(v).replace('\t',' ') for v in r)+'\n' for r in q);c[i]+=len(q)
    print('lines, marks, acrostics:',c,round(time.time()-t0),'s')
