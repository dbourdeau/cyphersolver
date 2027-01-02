"""Stock phrases and names in cipher, misreadings allowed. usage: cribs.py flat_dir vocab_dir out.tsv workers
Each phrase is put in cipher with real keys (vowels moved one or two on, one back; whole alphabet one on or back, two on) and with as many wrong keys of the same kind. Places where three letters in a row of a
coded phrase stand, with few plain vowels about, are aligned with it letter by letter; a letter pair scores by how often the machine takes one for the other (CONF, from the planted tests and the usual look-alikes).
Score: log odds of 'this is the misread coded phrase' against 'these are ordinary letters here'. Columns: score, kind (real/ctl), key, phrase, coded, read, id, date, man, page, line, line text."""
import fl,sys,math,numpy as np
core=fl.core;njit=core.njit;A=core.A;IX=core.IX
PH='''deogratias deogratiasamen finitohocopere explicitliber explicit expliciunt paternoster auemaria auemariagratiaplena dominus dominetecum innominedomini laudeturdeus laudateeum benedictus miserere misereremei
scripsit mescripsit quimescripsit quiscripsit nomenscriptoris scriptor fecitmefecit istelibereest liberiste librumistum orapro orateprome propeccatore fratris frater monachus presbiter sacerdos magister clericus canonicus
iohannes iohannis petrus petri paulus guillelmus willelmus henricus nicolaus robertus ricardus bernardus hugo stephanus iacobus gerardus conradus fridericus thomas andreas martinus michael laurentius philippus antonius franciscus
simon albertus rodulfus odo anselmus gregorius benedicta maria margareta katherina elisabeth agnes amica amor amoremei mulier femina puella uirgo meretrix uxor coitus uulua uirga uentrem menstrua testiculos diabolus demones
sanctusspiritus christus ihesus ihesuschristus sanctamaria quilegitintelligat lectorintende nemosciat secretum probatumest contrafebrem aurum argentum mercurius sulphur sal anno millesimo finis finislibri uinum detur proemio
merci grace damedieu madame monamour dieu iesus nostredame cestliureest appartient quiletrouue rendre ille scito uale ualete legenti scribenti omnibus semper'''.split()
PH=[p.replace('v','u').replace('j','i').replace('w','u') for p in PH if len(p)>=6]
def vk(t):return dict(zip('aeiou',t))
def sh(k):return {c:A[(i+k)%23] for i,c in enumerate(A)}
rng=np.random.default_rng(11)
def wrong():
    p=rng.permutation(23);return {c:A[p[i]] for i,c in enumerate(A)}
KEYS=[('vowel+1',1,vk('bfkpx')),('vowel+2',1,vk('cglqy')),('vowel-1',1,vk('zdhnt')),('shift+1',1,sh(1)),('shift-1',1,sh(-1)),('shift+2',1,sh(2)),
 ('ctl v1',0,vk('fxbkp')),('ctl v2',0,vk('gqcyl')),('ctl v3',0,vk('hztdn')),('ctl s1',0,wrong()),('ctl s2',0,wrong()),('ctl s3',0,wrong())]   # the vowel controls use the same letters in another order
CONF=np.full((24,24),.006);np.fill_diagonal(CONF,.74)
for a,bs in {'b':'hlu','f':'spt','k':'hblr','p':'nr','x':'rzyu','h':'bln','l':'bi','s':'f','t':'cr','c':'te','n':'urm','u':'nba','m':'n','r':'ti','d':'ao','g':'yq','q':'g','y':'gx','z':'x','i':'rl','a':'u','e':'co','o':'e'}.items():
    for c in bs:CONF[IX[a],IX[c]]=.05
CONF/=CONF[1:,1:].sum(1).max()
def tables():
    P=[];M=[]
    for kn,real,k in KEYS:
        for p in PH:
            c=''.join(k.get(z,z) for z in p);ch=sum(a!=b for a,b in zip(c,p))
            if ch<3 or len(set(c))<4:continue
            P.append([IX[z] for z in c]);M.append((kn,real,p,c))
    n=max(map(len,P));X=np.zeros((len(P),n),np.int64);ln=np.array([len(p) for p in P])
    for i,p in enumerate(P):X[i,:len(p)]=p
    G={}
    for i,p in enumerate(P):
        for j in range(len(p)-2):G.setdefault(p[j]*576+p[j+1]*24+p[j+2],[]).append((i,j))
    st=np.zeros(24**3+1,np.int64);E=[]
    for g in range(24**3):
        st[g]=len(E);E+=G.get(g,[])
    st[-1]=len(E);return X,ln,M,st,np.array(E,np.int64)
@njit(cache=True)
def align(y,n,s,c,L,S,gap,buf):
    """local band: coded phrase c (all of it) against y from s-3 on; best end"""
    W=L+6;a=max(0,s-3);m=min(W,n-a);pr=buf[0];cu=buf[1]
    for j in range(m+1):pr[j]=-gap*max(0,j-6)
    for i in range(1,L+1):
        cu[0]=-gap*i
        for j in range(1,m+1):
            v=pr[j-1]+S[c[i-1],y[a+j-1]];w=pr[j]-gap;z=cu[j-1]-gap
            if w>v:v=w
            if z>v:v=z
            cu[j]=v
        pr,cu=cu,pr
    b=-1e9;e=0
    for j in range(1,m+1):
        if pr[j]>b:b=pr[j];e=a+j
    return b,e
@njit(cache=True)
def scan(y,X,ln,st,E,S,out,th):
    n=len(y);m=0;buf=np.zeros((2,64));V=np.zeros(24,np.int64)
    for v in(1,5,9,14,20):V[v]=1
    cv=0;W=10;last=np.full(len(X),-99,np.int64)
    for i in range(n-2):
        cv+=V[y[min(n-1,i+W-1)]] if i+W-1<n else 0
        if i>=1:cv-=V[y[i-1]]
        if i==0:
            cv=0
            for q in range(min(W,n)):cv+=V[y[q]]
        if cv>2:continue
        g=y[i]*576+y[i+1]*24+y[i+2]
        for q in range(st[g],st[g+1]):
            p,j=E[q,0],E[q,1];s=i-j
            if s<0 or abs(s-last[p])<4:continue
            last[p]=s;b,e=align(y,n,s,X[p],ln[p],S,2.2,buf)
            if b>=th and m<len(out):out[m,0]=b*100;out[m,1]=p;out[m,2]=max(0,s);out[m,3]=e;m+=1
    return m
def init(vd):
    global X,ln,M,st,E,DF;X,ln,M,st,E=tables();DF=np.load(vd+'/df.npy',mmap_mode='r')
def work(f):
    R=[];out=np.zeros((400000,4),np.int64)
    for b in fl.books(f):
        k=np.flatnonzero((b.x>0)&(b.x<24));y=b.x[k].astype(np.int64)
        if len(y)<50:continue
        bg=np.bincount(y,minlength=24)[1:]+5.;bg/=bg.sum();S=np.zeros((24,24));S[1:,1:]=np.log(CONF[1:,1:]/bg)
        m=scan(y,X,ln,st,E,S,out,14.);B={}
        for s,p,a,e in out[:m]:
            n=b.line(k[a]);t=(s/100,p,a,e);q=(n,M[p][1])
            if q not in B or B[q][0]<t[0]:B[q]=t
        for (n,_),(s,p,a,e) in B.items():
            # drop places made of ordinary words
            i,j=k[a],k[min(e,len(k)-1)];w=b.x[max(0,i-12):j+12];al,u=fl_unk(b.x,b.ls[n],b.ls[n+1] if n+1<len(b.ls) else len(b.x),DF)
            kk=kn2(b.x,i,j+1,DF);rd=''.join(A[v-1] for v in y[a:e])
            if kk>.45 or sum(c in 'iuxlcdm' for c in rd)>.8*len(rd):continue
            kn,real,ph,c=M[p];R.append((round(s,1),'real' if real else 'ctl',kn,ph,c,''.join(A[v-1] for v in y[a:e]),round(u/max(al,1),2),*b.head(),b.PG[n],n,b.L[n]+(' / '+b.L[n+1] if n+1<len(b.L) else '')))
    return R
@njit(cache=True)
def kn2(x,a,b,df):
    """share of the letters a..b that stand in words found in more than 20 books, or in words of 1-2 letters"""
    i=a;t=0;h=0
    while i>0 and x[i-1]!=0 and x[i-1]!=25:i-=1
    while i<b:
        if x[i]==0 or x[i]==25:i+=1;continue
        j=i
        while j<len(x) and x[j]!=0 and x[j]!=25:j+=1
        n=min(j,b)-max(i,a);t+=n
        if (j-i>=3 and core.wdf(x,i,j,df)>20):h+=n
        i=j
    return h/max(t,1)
from announce import unk as fl_unk
if __name__=='__main__':
    d,v,o,n=sys.argv[1:5];init(v);print(len(M),'coded phrases');fl.run(work,d,n,o,key=lambda r:-r[0],init=init,args=(v,))
