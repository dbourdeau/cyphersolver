import re,math,collections,unicodedata,sys
def norm(s):
    s=s.replace('VMd','M').replace('VMagd','M')
    s=''.join('*' if c=='M' and (i+1>=len(s) or not s[i+1].isalpha()) and (i==0 or not s[i-1].isalpha()) else c.lower() for i,c in enumerate(s))
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('ph','f').replace('th','t').replace('v','u').replace('j','i').replace('y','i').replace('z','c')
    s=re.sub('[^a-z*]','',s); return re.sub(r'(.)\1+',r'\1',s)
def groups(a,b):
    o=[]
    for l in open('cipher.txt'):
        if l[0]=='#':continue
        ref,*g=l.split()
        if a<=tuple(map(int,ref.split('.')))<=b:
            o+=[x.rstrip('_^') if x!='|' else x for x in g]
    return o
if __name__=='__main__':
    G=groups((1,1),(2,25))
    T=''.join(l for l in open('clear_learn.txt') if l[0]!='#')
    t=[norm(p) for p in T.split('|')]; t=t  # 5 paragraphs
    segs=[];cur=[]
    for g in G:
        if g=='|': segs.append(cur);cur=[]
        else: cur.append(g)
    segs.append(cur)
    # cipher breaks that are not paragraph breaks in the clear: merge on 409_,  589 539:, 103, 589 244
    M=[[]]
    starts=[['409','446'],['589','539:'],['103','763'],['589','244']]
    for s in segs:
        if s[:2] in starts: M.append([])
        M[-1]+=s
    print([len(x) for x in M],[len(x) for x in t]); assert len(M)==len(t)
    seed={'589':'que','244':'el','473:':'rei','199':'de','300:':'inglatera','662':'se','336':'a','626':'ri','r':'a','553:':'*','246':'en','319':'gen'}
    LM=12
    P=collections.defaultdict(lambda:collections.Counter())
    for g,v in seed.items(): P[g][v]+=3
    glob=collections.Counter();
    def lp(g,s,temp):
        L=len(s); c=P[g]; n=sum(c.values())
        base=math.exp(-0.75*abs(L-2.6))*0.25*(1/12)**min(L,3)*(0.5**max(0,L-3)) if L else 0.002
        return math.log((c[s]+temp*base)/(n+temp))
    def vit(gs,x,temp):
        n,m=len(gs),len(x); NI=-1e18
        A=[[NI]*(m+1) for _ in range(n+1)];B=[[0]*(m+1) for _ in range(n+1)];A[0][0]=0
        r=m/n
        for i in range(n):
            lo=max(0,int(i*r)-90);hi=min(m,int(i*r)+90)
            for j in range(lo,hi+1):
                a=A[i][j]
                if a<=NI/2: continue
                for L in range(0,LM+1):
                    if j+L>m:break
                    v=a+lp(gs[i],x[j:j+L],temp)
                    if v>A[i+1][j+L]:A[i+1][j+L]=v;B[i+1][j+L]=L
        out=[];j=m
        for i in range(n,0,-1):
            L=B[i][j];out.append((gs[i-1],x[j-L:j]));j-=L
        assert j==0
        return out[::-1],A[n][m]
    for it in range(14):
        al=[];tot=0
        for gs,x in zip(M,t):
            o,s=vit(gs,x,2.0 if it<6 else 1.0);al.append(o);tot+=s
        P=collections.defaultdict(lambda:collections.Counter())
        for g,v in seed.items(): P[g][v]+=1.0
        for o in al:
            for g,s in o:P[g][s]+=1
        print(it,round(tot))
    with open('align.txt','w') as f:
        for o in al:
            for k in range(0,len(o),12): f.write(' '.join(f'{g}={s or "0"}' for g,s in o[k:k+12])+'\n')
            f.write('\n')
