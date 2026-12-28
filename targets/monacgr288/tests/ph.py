import numpy as np,unicodedata,glob,sys,time,random
from numba import njit
A='αβγδεζηθικλμνξοπρστυφχψω';IX={c:i for i,c in enumerate(A)}
P='aeiouβγδζθκλμνξπρστφχψ';PX={c:i for i,c in enumerate(P)}
def nm(t):
    t=unicodedata.normalize('NFD',t.lower());return np.array([IX[c] for c in t.replace('ς','σ').replace('ϲ','σ') if c in IX],dtype=np.int64)
a,b,e,h,i_,o,y,w=[IX[c] for c in 'αβεηιουω']
CMAP=np.full(24,-1,dtype=np.int64)
for c in A:
    if c in PX: CMAP[IX[c]]=PX[c]
pa,pe,pi,po,pu,pb=0,1,2,3,4,PX['β']
# spelling costs (natural log prob of the spelling given the sound), flattened: writer spells by ear
L=np.log
cost={'ι':L(.34),'η':L(.24),'υ':L(.1),'ει':L(.2),'οι':L(.12),'ε':L(.75),'αι':L(.25),'ο':L(.68),'ω':L(.32)}
ci,ch,cy,cei,coi,ce,cai,co,cw=[float(cost[k]) for k in ['ι','η','υ','ει','οι','ε','αι','ο','ω']]
@njit(cache=True)
def phon(x,n,out):
    j=0;m=0;c=0.0
    while j<n:
        v=x[j];nx=x[j+1] if j+1<n else -1;s=1
        if v==a and nx==i_: q=pe;c+=cai;s=2
        elif v==e and nx==i_: q=pi;c+=cei;s=2
        elif v==o and nx==i_: q=pi;c+=coi;s=2
        elif v==o and nx==y: q=pu;s=2
        elif v==y and j>0 and (x[j-1]==a or x[j-1]==e): q=pb;c+=-.5
        elif v==a:q=pa
        elif v==e:q=pe;c+=ce
        elif v==h:q=pi;c+=ch
        elif v==i_:q=pi;c+=ci
        elif v==y:q=pi;c+=cy
        elif v==o:q=po;c+=co
        elif v==w:q=po;c+=cw
        else:
            q=CMAP[v]
            if j>0 and x[j-1]==v: c+=-1.5;j+=1;continue
        out[m]=q;m+=1;j+=s
    return m,c
def build():
    C=np.zeros((22,)*4)
    X=[(nm(open('../../../lang/corpora/el-gutenberg-demotic.txt',encoding='utf8').read()),1.0)]
    for f in glob.glob('sblgnt/6*.txt'):
        X.append((nm(' '.join(l.split()[4] for l in open(f,encoding='utf8') if len(l.split())>4)),1.0))
    for x,wt in X:
        out=np.zeros(len(x)+1,dtype=np.int64);m,_=phon(x,len(x),out);p=out[:m];np.add.at(C,(p[:-3],p[1:-2],p[2:-1],p[3:]),wt)
    c3=C.sum(0);c2=c3.sum(0);c1=c2.sum(0);p1=(c1+1)/(c1+1).sum();p2=(c2+5*p1)/(c2.sum(1,keepdims=True)+5);p3=(c3+5*p2)/(c3.sum(2,keepdims=True)+5);p4=(C+4*p3)/(C.sum(3,keepdims=True)+4)
    np.savez('m.npz',g=np.log(p4),t=np.log(p3),b=np.log(p2),u=np.log(p1))
@njit(cache=True)
def total(ct,brk,key,g,t3,b2,u1,buf,out):
    s=0.0
    for r in range(len(brk)-1):
        n=0
        for j in range(brk[r],brk[r+1]): buf[n]=key[ct[j]];n+=1
        m,c=phon(buf,n,out);s+=c
        for j in range(m):
            if j==0:s+=u1[out[0]]
            elif j==1:s+=b2[out[0],out[1]]
            elif j==2:s+=t3[out[0],out[1],out[2]]
            else:s+=g[out[j-3],out[j-2],out[j-1],out[j]]
    return s
@njit(cache=True)
def anneal(ct,brk,ns,g,t3,b2,u1,N,T0,seed):
    np.random.seed(seed);key=np.random.permutation(24);buf=np.zeros(400,np.int64);out=np.zeros(400,np.int64)
    cur=total(ct,brk,key,g,t3,b2,u1,buf,out);best=cur;bk=key.copy()
    for it in range(N):
        T=T0*(1-it/N)+.2;x=np.random.randint(ns);y_=np.random.randint(24)
        if x==y_:continue
        key[x],key[y_]=key[y_],key[x];n=total(ct,brk,key,g,t3,b2,u1,buf,out)
        if n>=cur or np.random.random()<np.exp((n-cur)/T):
            cur=n
            if n>best:best=n;bk=key.copy()
        else: key[x],key[y_]=key[y_],key[x]
    return best,bk
def load(variant):
    T=[];cur=None
    for l in open('../../../research/sweep_2026-12-27_bodleian_munich_greek/codgraec288_transcription.tsv',encoding='utf8'):
        if l[0]=='#':continue
        ln,x,s=l.rstrip('\n').split('\t')[:3]
        if s in('+','|','mark'):continue
        if s=='[blot]':T.append(None);continue
        T.append(s.rstrip('~'))
    if variant=='SA':T=['S' if c=='A' else c for c in T]
    if variant=='nul':T=[c for c in T if c is None or c not in 'SA']
    if variant=='Anul':T=[c for c in T if c!='A']
    if variant=='Snul':T=[c for c in T if c!='S']
    if variant=='noQ':T=[c for c in T if c!='Q']
    if variant=='par':T=[c for i,c in enumerate(T) if not(c=='ψ' and i and T[i-1]=='(')]
    if variant=='rev':T=T[::-1]
    return T
def run(T,sec,seed):
    d=np.load('m.npz');g,t3,b2,u1=d['g'],d['t'],d['b'],d['u']
    segs=[[]]
    for c in T:
        if c is None:segs.append([])
        else:segs[-1].append(c)
    segs=[s for s in segs if s];fl=[c for s in segs for c in s];sy=sorted(set(fl));ix={c:i for i,c in enumerate(sy)}
    ct=np.array([ix[c] for c in fl]);brk=np.cumsum([0]+[len(s) for s in segs]);R=[];t=time.time();k=seed*1000
    while time.time()-t<sec:
        k+=1;s,key=anneal(ct,brk,len(sy),g,t3,b2,u1,60000,9.0,k);R.append((s/len(fl),' '.join(''.join(A[key[ix[c]]] for c in q) for q in segs),dict(zip(sy,(A[key[i]] for i in range(len(sy)))))))
    R.sort(key=lambda r:-r[0]);return R,len(fl),len(sy)
if __name__=='__main__':
    v=sys.argv[1];sec=float(sys.argv[2])
    if v=='build':build();sys.exit()
    if v.startswith('ctl') or v.startswith('sh'):
        if v[:2]=='sh':
            T=load('base');f=[c for c in T if c];random.Random(int(v[2:])).shuffle(f);T=f
        else:
            t=nm(open('../../../lang/corpora/el-gutenberg-demotic.txt',encoding='utf8').read());rg=random.Random(int(v[3:]));i=rg.randrange(9000,len(t)-300);p=list(range(24));rg.shuffle(p);T=[str(p[c]) for c in t[i:i+111]];print('TRUE',''.join(A[c] for c in t[i:i+111]))
            if len(v)>4:
                for z in range(8):T[rg.randrange(111)]=str(rg.randrange(24))
    else:T=load(v)
    R,n,k=run(T,sec,1);print(v,n,k,'runs',len(R))
    seen=set()
    for s,x,key in R:
        if x in seen:continue
        seen.add(x);print('  %.3f %s'%(s,x))
        if len(seen)>=4:break
