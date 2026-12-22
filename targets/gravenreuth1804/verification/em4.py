import re,sys,math,collections,unicodedata,json
def norm(s):
    s=unicodedata.normalize('NFD',s.lower());s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9?]+',' ',s).split()
docs={}
for d in ['n05e','n05d','n06e','n06d','n08','n09','n10','n11','n11b','n12']:
    G=[];W=[];gl=[];pos=0;lines=[]
    for l in open(f'data/{d}.txt'):
        if l[0]=='P':
            w=norm(l[2:]);lines.append([pos,None,len(G)]);
            for x in w:W.append(x);pos+=len(x)
            lines[-1][1]=pos
        elif l[0]=='C':
            g=l[2:].split();a,b,_=lines[-1]
            for i,x in enumerate(g):
                G.append(x);gl.append((a+(b-a)*(i+.5)/len(g)))
    T=''.join(W);B=set();p=0
    for x in W:B.add(p);p+=len(x)
    B.add(p)
    docs[d]=(G,gl,T,B)
    print(d,len(G),len(T),round(len(T)/len(G),2))
L=16;BAND=100
SF=collections.Counter()
def p0(T,B,i,j):
    n=j-i
    if n==0:return 0.004
    inner=sum(1 for k in range(i+1,j) if k in B)
    s,e=i in B,j in B
    q=[0,.05,.16,.14,.13,.11,.09,.08,.06,.05,.04,.03,.02,.015,.01,.008,.006][n]
    if s and e:q*= (6 if inner==0 else 1.5 if inner==1 else .25)
    elif inner>0:q*=.02
    elif s or e:q*=.6
    else:q*=.35
    return q
cnt=collections.defaultdict(collections.Counter)
NUL=set('2643 2752 2925 3276 4620 7834 2508 9075 1554 2588 3721 3188 3141 3119 1077 2759 3479 2971 2130 1046 3679 1310 1250 3457 3208'.split())
SEED={'3564':'lempereur','1068':'des','1533':'francais','2519':'dans','1674':'la','2649':'roi','2413':'au','1877':'avec','3376':'plus'}
SEED.update({'1339':'de','2509':'que','3034':'a','1807':'a','1348':'et','1498':'en','1867':'l','3174':'s','3196':'le','2715':'d','2535':'sur','3002':'la','1036':'du','1138':'pour','2779':'par','1433':'le','2097':'et','2106':'et','1080':'paris','2820':'qui','1528':'cette','1739':'on','1656':'dela','1639':'lafrance','3458':'dont','1462':'ce','1526':'elle','2275':'um','2674':'bo','2942':'l','3362':'d','2412':'les','2769':'les','3247':'les','2494':'n','1812':'la','1473':'mais','3389':'politique','1121':'ministre','1132':'envoye','2053':'berlin','1843':'mon','2701':'a','1662':'maniere','3728':'de','3357':'ne','2466':'des','1077':'donne','3394':'les','1286':'de','2596':'sexplique','3273':'son','3021':'ment','2508':'','3372':'er'})
for k,v in SEED.items():
    if v:cnt[k][v]=4.0
import csv
for r in csv.DictReader(open('data/key.tsv'),delimiter='\t'):
    vs=r['value'].split('|')
    if r['grade']=='A':
        for v in vs:cnt[r['group']][v]+=2
    elif r['grade']=='B' and r['group'] not in SEED:cnt[r['group']][vs[0]]+=.25
NUL|=set('2206 2088 2732 1709 2897 3372 2264 3079 3290 3520 3552 3314 3344 1398 1632 2100'.split())
def run(beta,alpha,final=False):
    global cnt
    new=collections.defaultdict(collections.Counter);out={}
    for d,(G,gl,T,B) in docs.items():
        N=len(G);M=len(T)
        def em(g,i,j):
            q=p0(T,B,i,j)
            if g=='?':return q
            if i==j:return .3 if g in NUL else .002
            c=cnt[g];n=sum(c.values())
            return (c[T[i:j]]*1.0+alpha*q*.3)/(n+alpha)
        lo=[max(0,int(x-BAND)) for x in gl]+[M-90 if M>90 else 0];hi=[min(M,int(x+BAND+20)) for x in gl]+[M]
        lo[0]=0
        # forward: F[g][i] = debut du groupe g en i
        F=[dict() for _ in range(N+1)];F[0]={0:1.0};E=[None]*N
        for g in range(N):
            tot=0;nx=collections.defaultdict(float);ee={}
            for i,f in F[g].items():
                for n in range(0,L+1):
                    j=i+n
                    if j>M:break
                    if g+1<N and not(lo[g+1]-5<=j<=hi[g+1]+5):continue
                    v=em(G[g],i,j)**beta
                    ee[i,j]=v
                    if final:
                        if f*v>nx[j]:nx[j]=f*v
                    else:nx[j]+=f*v
            E[g]=ee;z=sum(nx.values()) or 1
            F[g+1]={j:v/z for j,v in nx.items() if v/z>1e-12}
        endw=lambda j:math.exp(-(M-j)/3)
        if final:
            j=max(F[N],key=lambda j:F[N][j]*endw(j));seg=[None]*N
            for g in range(N-1,-1,-1):
                i=max((i for i in F[g] if (i,j) in E[g]),key=lambda i:F[g][i]*E[g][i,j])
                seg[g]=(i,j);j=i
            out[d]=seg
        else:
            Bk={j:endw(j) for j in F[N]}
            for g in range(N-1,-1,-1):
                nb=collections.defaultdict(float);z=0;post=[]
                for (i,j),v in E[g].items():
                    b=Bk.get(j)
                    if not b:continue
                    nb[i]+=v*b;p=F[g].get(i,0)*v*b
                    if p:post.append((i,j,p));z+=p
                if G[g]!='?':
                    for i,j,p in post:
                        if i<j and p/z>.003:new[G[g]][T[i:j]]+=p/z
                mz=max(nb.values());Bk={i:v/mz for i,v in nb.items()}
    if not final:cnt=new
    if not final:
        for k,v in SEED.items():
            if v:cnt[k][v]+=1.5
    return out
if __name__=='__main__':
    import os
    for it in range(8):
        run(min(1,.65+it*.07),1.5)
    out=run(1,1.0,True)
    json.dump({g:c.most_common(4) for g,c in cnt.items()},open('data/em_cnt4.json','w'))
    with open('data/em_align4.txt','w') as f:
        for d,seg in out.items():
            G,gl,T,B=docs[d];f.write('## '+d+'\n');k=0
            for g,(i,j) in zip(G,seg):
                f.write(f'{g}={T[i:j]} ');k+=1
                if k%17==0:f.write('\n')
            f.write('\n')
    res=collections.defaultdict(list)
    for d,seg in out.items():
        G,_,T,_=docs[d]
        for g,(i,j) in zip(G,seg):res[g].append(T[i:j])
    for g,c in sorted(res.items(),key=lambda x:-len(x[1])):
        if len(c)>2 and g!='?':print(g,len(c),collections.Counter(c).most_common(5))
