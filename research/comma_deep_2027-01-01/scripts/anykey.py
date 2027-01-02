"""Any letter-for-letter key: solves every passage of odd lines from nothing. usage: anykey.py flat_dir vocab_dir out.tsv workers
Passage: 3 to 12 lines in a row, 70+ letters, where 65% or more of the letters stand in words no other book has, in a book where the usual share is under 30%; not Roman numerals, 10+ different letters.
Solver: hill climbing with restarts on letter triples with the word breaks kept (the model of all books). The test is independent of it: the share of letters (words as divided on the page, 3+ letters, longer words weigh more) that become words found in 100+ books,
after solving, against the same passage with its letters shuffled and solved again (control), and against the passage as written. Columns: margin, solved share, shuffled share, as written, gain of the letter model, letters, id, date, man, page, line, solved text, text."""
import fl,sys,os,glob,numpy as np
core=fl.core;njit=core.njit;A=core.A
@njit(cache=True)
def solve(z,lp,seed,tries):
    """z: codes 0 (break), 1-23, 24 (sign), no double breaks. key k: cipher letter -> plain letter"""
    np.random.seed(seed);n=len(z);best=-1e18;bk=np.arange(25);cnt=np.zeros(25);k=np.arange(25);k[24]=24
    for v in z:cnt[v]+=1
    cnt[0]=0;cnt[24]=0
    P=np.zeros((25,n),np.int64);np_=np.zeros(25,np.int64)      # triples that hold each letter
    for i in range(n-2):
        for v in {z[i],z[i+1],z[i+2]}:P[v,np_[v]]=i;np_[v]+=1
    occ=np.argsort(-cnt[1:24])+1;fr=np.array([9,5,19,1,20,18,13,14,3,12,4,15,16,6,2,7,8,17,21,22,10,23,11])
    for t in range(tries):
        for i in range(23):k[occ[i]]=fr[i]
        for _ in range(0 if t==0 else 4+3*(t%8)):
            a=1+np.random.randint(23);b=1+np.random.randint(23);k[a],k[b]=k[b],k[a]
        im=True
        while im:
            im=False
            for a in range(1,23):
                for b in range(a+1,24):
                    if cnt[a]==0 and cnt[b]==0:continue
                    o=0.;w=0.
                    for v,u in((a,b),(b,a)):
                        for q in range(np_[v]):
                            i=P[v,q]
                            if v==b and (z[i]==a or z[i+1]==a or z[i+2]==a):continue
                            x0,x1,x2=z[i],z[i+1],z[i+2];o+=lp[(k[x0]*25+k[x1])*25+k[x2]]
                            y0=b if x0==a else (a if x0==b else x0);y1=b if x1==a else (a if x1==b else x1);y2=b if x2==a else (a if x2==b else x2)
                            w+=lp[(k[y0]*25+k[y1])*25+k[y2]]
                    if w>o+1e-9:k[a],k[b]=k[b],k[a];im=True
        s=0.
        for i in range(n-2):s+=lp[(k[z[i]]*25+k[z[i+1]])*25+k[z[i+2]]]
        if s>best:best=s;bk=k.copy()
    return best/(n-2),bk
@njit(cache=True)
def cover(x,df,f):
    i=0;n=len(x);al=0;h=0;d=0
    while i<n:
        if x[i]==0 or x[i]==25:i+=1;continue
        j=i
        while j<n and x[j]!=0 and x[j]!=25:j+=1
        if 3<=j-i<=24:
            al+=j-i-2
            if core.wdf(x,i,j,df)>=f*(10 if j-i==3 else 1):h+=j-i-2
        i=j
    return h/max(al,1)
@njit(cache=True)
def lines(x,df,o):
    n=len(x);s=0;m=0
    while s<n:
        e=s
        while e<n and x[e]!=25:e+=1
        i=s;al=0;u=0;t=0
        while i<e:
            if x[i]==0:i+=1;continue
            j=i
            while j<e and x[j]!=0:j+=1
            t+=j-i
            if 4<=j-i<=24:
                al+=j-i
                if core.wdf(x,i,j,df)<=2:u+=j-i
            i=j
        o[m,0]=t;o[m,1]=al;o[m,2]=u;m+=1;s=e+1
    return m
def init(vd):
    global DF,T;DF=np.load(vd+'/df.npy',mmap_mode='r');T=np.load(vd+'/lp.npy')
def sq(x):
    z=np.where(x>24,0,x).astype(np.int64);z=np.r_[0,z,0];return z[~((z==0)&(np.r_[1,z[:-1]]==0))] if len(z) else z
def sc(z):return float(T[(z[:-2]*25+z[1:-1])*25+z[2:]].mean())
def try_(x,seed):
    """x: core codes with breaks. returns share solved, share shuffled, as written, gain, solved codes"""
    k=np.flatnonzero((x>0)&(x<24));r=np.random.default_rng(seed);z=sq(x);s,q=solve(z,T,seed,24);q=np.r_[q,25].astype(np.uint8);c=[]
    for g in range(2):
        w=x.copy();w[k]=r.permutation(x[k]);_,q2=solve(sq(w),T,seed+1+g,24);c.append(cover(np.r_[q2,25].astype(np.uint8)[w],DF,100))
    return cover(q[x],DF,100),max(c),cover(x,DF,100),s-sc(z),q[x]
def work(f):
    R=[]
    for b in fl.books(f):
        o=np.zeros((len(b.L)+2,3),np.int64);m=lines(b.x,DF,o);o=o[:m]
        if o[:,1].sum()<2000 or o[:,2].sum()/o[:,1].sum()>.3:continue
        bad=(o[:,0]>=8)&(o[:,2]>=.65*o[:,1])&(o[:,1]>=.4*o[:,0]);i=0;got=0
        while i<m:
            if not bad[i]:i+=1;continue
            j=i
            while j<m and bad[j] and j-i<12:j+=1
            if j-i>=3 and got<40:
                x=b.x[b.ls[i]:(b.ls[j] if j<len(b.ls) else len(b.x))];y=x[(x>0)&(x<24)];c=np.bincount(y,minlength=24);n=len(y)
                if n>=70 and (c>0).sum()>=10 and c[[9,20,21,10,11,3,4,22-1]].sum()<.75*n and (x==24).sum()<.25*n:
                    got+=1;a,s,w,g,z=try_(x,i+1);R.append((round(a-max(s,w),2),round(a,2),round(s,2),round(w,2),round(g,2),n,*b.head(),b.PG[i],i,''.join(A[v-1] if 0<v<24 else ('~' if v==24 else ' ') for v in z)[:300],' / '.join(b.L[i:j])[:400]))
            i=max(j,i+1)
    return R
if __name__=='__main__':
    d,v,o,n=sys.argv[1:5]
    init(v);r=np.random.default_rng(2)   # planted: real text, random key, letters misread
    bk=[b for _,b in zip(range(8),fl.books(fl.files(d)[len(fl.files(d))//2]))]
    for nl in(3,6,12):
        for e in(0,.1,.2):
            H=[]
            for q in range(14):
                b=bk[q%len(bk)];i=int(r.integers(50,max(51,len(b.L)-20)));x=b.x[b.ls[i]:b.ls[min(len(b.ls)-1,i+nl)]].copy();p=np.r_[0,r.permutation(23)+1,24,25];x=p[x].astype(np.uint8);k=np.flatnonzero((x>0)&(x<24));w=k[r.random(len(k))<e];x[w]=r.integers(1,24,len(w))
                if len(k)>40:a,s,w0,g,_=try_(x,q);H.append(a-max(s,w0))
            print('planted',nl,'lines',e,'misread: median margin',round(float(np.median(H)),2),'share over .15:',round(float(np.mean(np.array(H)>.15)),2),flush=True)
    fl.run(work,d,n,o,key=lambda r:-r[0],init=init,args=(v,))
