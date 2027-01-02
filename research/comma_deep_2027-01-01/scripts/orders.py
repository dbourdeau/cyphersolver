"""Words or lines in another order. usage: orders.py flat_dir vocab_dir out.tsv workers   (first run makes vocab_dir/bi.npy: in how many of 6,000 books a pair of words stands side by side)
For every stretch of three lines: how often its neighbouring pairs of words are pairs known from other books, read forwards and read in another way.
 rev words      each pair turned (w2 w1)                 control: words three apart
 every second   w1 w3, w2 w4                            control: words four apart
For every stretch of 12 lines on a page, pairs over the line end:
 lines up       last word of a line + first word of the line above     control: two lines above
 lines 2nd      last word of a line + first word of the line after next       control: line after that
Columns: score, other, forwards, pairs, system, id, date, man, page, line, text."""
import fl,sys,os,numpy as np
core=fl.core;njit=core.njit;H=1<<28
@njit(cache=True)
def toks(x,df,st,en,hh,ln):
    n=len(x);i=0;c=0;l=0
    while i<n:
        if x[i]==25:l+=1;i+=1;continue
        if x[i]==0:i+=1;continue
        j=i
        while j<n and x[j]!=0 and x[j]!=25:j+=1
        st[c]=i;en[c]=j;ln[c]=l
        h=np.uint64(1469598103934665603);k=0
        for q in range(i,j):
            if x[q]<24:h=(h^np.uint64(x[q]))*np.uint64(1099511628211);k+=1
        hh[c]=h if k>=2 else 0
        c+=1;i=j
    return c
@njit(cache=True)
def pr(a,b):
    h=(a*np.uint64(0x9E3779B97F4A7C15))^(b+np.uint64(0x7F4A7C15)+(a<<np.uint64(6))+(a>>np.uint64(2)));h^=h>>np.uint64(31);h*=np.uint64(0xBF58476D1CE4E5B9);h^=h>>np.uint64(29);return np.int64(h&np.uint64(H-1))
@njit(cache=True)
def addbi(hh,c,doc,last,bi):
    for i in range(c-1):
        if hh[i] and hh[i+1] and hh[i]!=hh[i+1]:
            k=pr(hh[i],hh[i+1])
            if last[k]!=doc:
                last[k]=doc
                if bi[k]<255:bi[k]+=1
@njit(cache=True)
def val(a,b,bi):
    """known pair: 1 from 4 books, 1.5 from 20; the same two words seen in both orders count nothing"""
    if a==0 or b==0 or a==b:return 0.
    f=bi[pr(a,b)];g=bi[pr(b,a)]
    return 0. if f<4 or f<4*g else (1.5 if f>=20 else 1.)
@njit(cache=True)
def scan(hh,ln,c,nl,bi,S,fs,la):
    """S[line,system]: sums; systems 0 forwards 1 reversed 2 ctl3 3 second 4 ctl4 5 pairs; 6 lines fwd 7 up 8 ctl 2 up 9 second 10 third 11 line pairs"""
    for l in range(nl):fs[l]=-1;la[l]=-1
    for i in range(c):
        l=ln[i]
        if fs[l]<0:fs[l]=i
        la[l]=i
        if i+1<c:
            S[l,0]+=val(hh[i],hh[i+1],bi);S[l,1]+=val(hh[i+1],hh[i],bi);S[l,5]+=1
        if i+2<c:S[l,3]+=val(hh[i],hh[i+2],bi)
        if i+3<c:S[l,2]+=val(hh[i+3],hh[i],bi)
        if i+4<c:S[l,4]+=val(hh[i],hh[i+4],bi)
    for l in range(nl):
        if la[l]<0:continue
        a=hh[la[l]];S[l,11]+=1
        for q,d in((6,1),(7,-1),(8,-2),(9,2),(10,3)):
            if 0<=l+d<nl and fs[l+d]>=0:S[l,q]+=val(a,hh[fs[l+d]],bi)
def tk(b):
    m=(len(b.x)//2)+2;st=np.zeros(m,np.int64);en=st.copy();ln=st.copy();hh=np.zeros(m,np.uint64);c=toks(b.x,None_,st,en,hh,ln);return st,en,hh,ln,c
None_=np.zeros(1,np.uint16)
def build(d,o):
    bi=np.zeros(H,np.uint8);last=np.zeros(H,np.uint16);doc=0
    for f in sorted(fl.files(d))[::5]:
        for b in fl.books(f):
            doc+=1;st,en,hh,ln,c=tk(b);addbi(hh,c,doc,last,bi)
        print('pairs',f,doc,flush=True)
    np.save(o,bi)
def init(vd):
    global BI;BI=np.load(vd+'/bi.npy',mmap_mode='r')
def work(f):
    R=[]
    for b in fl.books(f):
        nl=len(b.L)
        if nl<12:continue
        st,en,hh,ln,c=tk(b);S=np.zeros((nl,12));scan(hh,ln,c,nl,BI,S,np.zeros(nl,np.int64),np.zeros(nl,np.int64));K=np.vstack([np.zeros(12),S.cumsum(0)])
        for w,sy in((3,((1,'rev words',0,5),(2,'ctl three apart',0,5),(3,'every second',0,5),(4,'ctl four apart',0,5))),(12,((7,'lines up',6,11),(8,'ctl lines two up',6,11),(9,'lines 2nd',6,11),(10,'ctl lines 3rd',6,11)))):
            if nl<=w:continue
            Z=K[w:]-K[:-w]
            for q,nm,fw,pn in sy:
                sc=Z[:,q]-1.5*Z[:,fw];th=4 if w==3 else 3;I=np.flatnonzero(sc>=th);I=I[np.argsort(-sc[I],kind='stable')];u=[]
                for i in I:
                    if any(abs(i-k)<w for k in u):continue
                    u.append(i)
                    if len(u)>3:break
                    R.append((round(sc[i],1),round(Z[i,q],1),round(Z[i,fw],1),int(Z[i,pn]),nm,*b.head(),b.PG[i],int(i),' / '.join(b.L[i:i+min(w,6)])))
    return R
if __name__=='__main__':
    d,v,o,n=sys.argv[1:5]
    if not os.path.exists(v+'/bi.npy'):build(d,v+'/bi.npy')
    # planted: three ordinary lines with the words in reverse order, every second word moved away, or twelve lines from the bottom up
    init(v);r=np.random.default_rng(3);B=[b for _,b in zip(range(30),fl.books(fl.files(d)[1%len(fl.files(d))])) if len(b.L)>300];C={}
    for q in range(300):
        b=B[q%len(B)];i=int(r.integers(50,len(b.L)-60));T=b.L[i:i+12]
        for nm,X,w,k,fw in(('rev words',[' '.join(l.split()[::-1]) for l in T[:3][::-1]],3,1,0),('every second',[' '.join(z) for z in [(lambda a:[c for p in zip(a[:len(a)//2],a[len(a)//2:]) for c in p])(' '.join(T[:3]).split())]],1,3,0),('lines up',T[::-1],12,7,6)):
            u=fl.Book('x',X,['']*len(X)).prep();st,en,hh,ln,c=tk(u);S=np.zeros((len(X),12));scan(hh,ln,c,len(X),BI,S,np.zeros(len(X),np.int64),np.zeros(len(X),np.int64));z=S.sum(0);C.setdefault(nm,[]).append(z[k]-1.5*z[fw])
    for nm,z in C.items():print('planted',nm,{t:round(float(np.mean(np.array(z)>=t)),2) for t in(3,4,6,8)},flush=True)
    fl.run(work,d,n,o,key=lambda r:-r[0],init=init,args=(v,))
