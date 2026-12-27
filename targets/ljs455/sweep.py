from sa import *
import sys,time
part=int(sys.argv[1]); set_num_threads(4); C=corpus(); Q,p1=lm4(C,dict(jaldaki=1,jawbari=2,biruni=1,mansuri=1)); R,S,lam=8,30000,.5
def go(seq,names,a_,ns,tag):
    K=len(names); amb,na=setup(names,a_); fq=freq(seq,K,na); p=p1x(p1,a_,na)
    b,M=anneal(seq,K,amb,na,Q,p,fq,R,S,1,lam); rng=np.random.default_rng(7)
    sh=np.array([anneal(shuf(seq,rng),K,amb,na,Q,p,fq,R,S,50+r,lam)[0].max() for r in range(ns)])
    print(tag,'real %.1f  shuffled max %.1f mean %.1f sd %.1f  z %.2f'%(b.max(),sh.max(),sh.mean(),sh.std(),(b.max()-sh.mean())/sh.std()),flush=True); return M[b.argmax()]
seq,names=load()
if part<4:
    for x in [c for c in AL if c!='ا'][part::4]: go(seq,names,{'A':'ا'+x},6,'A=ا/'+x)
elif part==4:
    # direction and context
    segs=[];cur=[]
    for x in seq:
        if x==-1 or x<=-2:
            if cur: segs.append(cur); cur=[]
        else: cur.append(x)
    if cur: segs.append(cur)
    f=[];b=[]
    for s in segs: f+=s+[-1]; b+=s[::-1]+[-1]
    whole=[x for s in segs for x in s]
    go(np.array(f),names,{},24,'forward, no context'); go(np.array(b),names,{},24,'backward by run'); 
    lines=[]
    for i in (1,2): go(np.array(whole[::i]+([-1]+whole[1::2] if i==2 else [])+[-1]),names,{},12,'every %d'%i)
else:
    M=go(seq,names,{},50,'one letter each, context'); 
