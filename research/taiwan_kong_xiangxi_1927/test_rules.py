"""Test simple hypotheses on the groups of groups.txt (README.md in this folder).

    python test_rules.py <folder with c1.txt .. c6.txt> power     known text enciphered by each family, cut into pieces
    python test_rules.py <folder with c1.txt .. c6.txt> run       the two telegrams

c1.txt .. c6.txt are the six late Qing texts named in the README (not in this repository).
"""
import os,sys,csv,re,math,random,collections,itertools,statistics,multiprocessing as mp
HERE=os.path.dirname(os.path.abspath(__file__));SUN=os.path.join(HERE,'..','..','targets','sunyatsen')
if len(sys.argv)!=3 or sys.argv[2] not in ('power','run'): sys.exit(__doc__)
CJK=re.compile(r'[\u4e00-\u9fff]')
uni=collections.Counter();bi=collections.Counter()
for i in range(1,7):
    for line in open(os.path.join(sys.argv[1],f'c{i}.txt'),encoding='utf-8'):
        prev=None
        for c in line:
            if CJK.match(c):
                uni[c]+=1
                if prev: bi[prev,c]+=1
                prev=c
            else: prev=None
V=len(uni);TOT=sum(uni.values());cp=collections.Counter()
for (a,b),n in bi.items(): cp[a]+=n
NUM=collections.defaultdict(list);PUB={}
for f in ('cn','tw'):
    for r in csv.DictReader(open(os.path.join(SUN,f+'.csv'),encoding='utf-8')):
        q=[int(x) for x in r['code'].split()]
        for x in q: NUM[x].append(r['character'])
        PUB[r['character']]=q[0]
CH=[None]*10000
for n,l in NUM.items(): CH[n]=max(l,key=lambda c:uni[c])
PU=[math.log((uni[c]+.5)/(TOT+.5*V)) if c else None for c in CH]
FL=math.log(.5/(TOT+.5*V))
LAM=[cp[c]/(cp[c]+5) if c else 0 for c in CH]
L1=[math.log(1-x) for x in LAM]
def lp(a,b):
    ca,cb=CH[a],CH[b]
    if ca is None or cb is None: return FL
    n=bi.get((ca,cb))
    if not n: return L1[a]+PU[b]
    return math.log(LAM[a]*n/cp[ca]+(1-LAM[a])*math.exp(PU[b]))
def score(N):
    s=k=0
    for a,b in zip(N,N[1:]):
        if a is None or b is None: continue
        k+=1; s+=FL if a<0 or b<0 else lp(a,b)
    return s/k
S='0864213579'
def reg(nom,n):
    m=n-1;p,t,u=m//100,m//10%10,m%10
    if m<0: return None
    if nom=='革密': return None if p>80 else ('68471352'[p//9-1]+str(p%9+1) if p>=9 else '897654321'[p]+'0')+S[u]+S[t]
    if nom=='新革密': return None if p>90 else '%02d'%(90-p)+S[u]+'2609814735'[t]
    if nom=='戰密': return None if p>89 else (str(p//9)+str(p%9+1) if p>=9 else '0'+str(9-p))+'0759368142'[t]+'0975324681'[u]
    if nom=='相密':
        i=p//2;a,b=i//9,i%9
        if a>4: return None
        h='79684'[a]+str(b+1) if p%2==0 else (str(9-b)+'0' if a==0 else '5213'[a-1]+str(9-b))
        return h+'0824359617'[u]+'3428071695'[t]
    if nom=='帷密':
        q=p+1 if p<=28 else p+2
        return None if q>79 else '23987654'[q//10]+str(q%10)+'1067892354'[t]+'4532987601'[u]
    if nom=='集密': return '%d%d%s%s'%(9-p//10,(p+1)%10 if p<10 else p%10,'1435870692'[t],'2365870914'[u])
    if nom=='平密': return None if p>80 else f"{p//9+1}{p%9+1}{'0864297531'[t]}{'2468013579'[u]}"
    if nom=='參密': return None if p>79 else '97531864'[p//10]+'1234567890'[p%10]+'1357924680'[u]+'0864297531'[t]
NOMS='革密 新革密 戰密 相密 帷密 集密 平密 參密'.split()
assert reg('革密',6511)=='5308' and reg('平密',6511)=='8382' and reg('新革密',2456)=='6611'
INV={}
for x in NOMS:
    INV[x]={}
    for n in range(1,10000):
        g=reg(x,n)
        if g and CH[n]:
            assert g not in INV[x],(x,g); INV[x][g]=n
ORD=list(itertools.permutations(range(4)))
def F0(G): return max((score([None if g is None else int(''.join(g[i] for i in o)) for g in G]),str(o)) for o in ORD)
def F1(G):
    I=[None if g is None else int(g) for g in G]
    return max((score([None if i is None else (i+k)%10000 for i in I]),k) for k in range(10000))
def F2(G):
    I=[None if g is None else tuple(map(int,g)) for g in G]
    T=[[(x+k)%10 for x in range(10)] for k in range(10)];b=(-99,0)
    for k in range(10000):
        A,Bb,C,E=T[k//1000],T[k//100%10],T[k//10%10],T[k%10]
        s=score([None if i is None else A[i[0]]*1000+Bb[i[1]]*100+C[i[2]]*10+E[i[3]] for i in I])
        if s>b[0]: b=(s,k)
    return b
def F3(G): return max((score([None if g is None else INV[x].get(g,-1) for g in G]),x) for x in NOMS)
FAM={'F0':F0,'F1':F1,'F2':F2,'F3':F3}
def nums(G,f,k):
    if f=='F0': o=eval(k);return [None if g is None else int(''.join(g[i] for i in o)) for g in G]
    if f=='F1': return [None if g is None else (int(g)+k)%10000 for g in G]
    if f=='F2': return [None if g is None else int(''.join(str((int(x)+int(y))%10) for x,y in zip(g,'%04d'%k))) for g in G]
    return [None if g is None else INV[k].get(g,-1) for g in G]
def scramble(G,R):
    P=[R.sample('0123456789',10) for _ in range(4)]
    return [None if g is None else ''.join(P[i][int(x)] for i,x in enumerate(g)) for g in G]
def un(a): f,G=a;return FAM[f](G)[0]
def trial(pool,f,G,n=200,seed=3112):
    R=random.Random(seed);s,k=FAM[f](G)
    W=pool.map(un,[(f,scramble(G,R)) for _ in range(n)],chunksize=4)
    z=(s-statistics.mean(W))/statistics.pstdev(W)
    N=nums(G,f,k);U=[x for x in N if x is not None]
    pl=sum(x>=0 and CH[x] is not None and uni[CH[x]]>=100 for x in U)/len(U)
    return dict(score=round(s,3),key=k,controls_max=round(max(W),3),controls_mean=round(statistics.mean(W),3),controls_as_good=sum(w>=s for w in W),z=round(z,2),usable=round(pl,3),ok=s>max(W) and z>=5 and pl>=.85)
CLAIR='總司令蔣總指揮何鈞鑒惟密頃據職軍張中立師長個電稱頃據昨由青島來新之馬參事登科傳述孫馨遠意氣用事誓助宗昌反攻我軍張任右路孫任中路反攻沂州褚率步三旅騎一旅飛機幾架兵艦數艘任左路攻海贛我右翼前綫刻退日照以南等情特電稟聞職李明楊叩養印'
if __name__=='__main__':
    mp.set_start_method('fork')
    with mp.Pool() as pool:
        if sys.argv[2]=='power':
            X=[PUB[c] for c in CLAIR if c in PUB];print('characters',len(X),'missing',[c for c in CLAIR if c not in PUB])
            for L in (32,25):
                Q=[X[i:i+L] for i in range(0,len(X)-L+1,L//2)];r=random.Random(7)
                for f in FAM:
                    v=[]
                    for j,q in enumerate(Q):
                        if f=='F0': G=['%04d'%n for n in q]
                        elif f=='F1': k=r.randrange(1,10000);G=['%04d'%((n+k)%10000) for n in q]
                        elif f=='F2': k='%04d'%r.randrange(1,10000);G=[''.join(str((int(a)+int(b))%10) for a,b in zip('%04d'%n,k)) for n in q]
                        else: G=[reg(NOMS[j%8],n) for n in q]
                        v.append(trial(pool,f,G,60 if f in('F1','F2') else 200))
                    print(L,f,'pass',sum(x['ok'] for x in v),'/',len(v),'z',[x['z'] for x in v],'usable',[x['usable'] for x in v],flush=True)
        else:
            d=collections.defaultdict(list)
            for l in open(os.path.join(HERE,'groups.txt'),encoding='utf-8'):
                if l[0]!='#': k,g=l.split(':');d[k]=[x for x in g.split() if x[0]!='(']
            for s,G in sorted(d.items()):
                print(s,'groups',len(G),'pairs',sum(a is not None and b is not None for a,b in zip(G,G[1:])))
                for f in FAM: print(s,f,trial(pool,f,G),flush=True)
                print(s,'public code, plain order',round(score([None if g is None else int(g) for g in G]),3))
                for x in NOMS: print('  ',s,x,round(score([None if g is None else INV[x].get(g,-1) for g in G]),3),'groups with a character',sum(g in INV[x] for g in G if g),'/',sum(g is not None for g in G))
