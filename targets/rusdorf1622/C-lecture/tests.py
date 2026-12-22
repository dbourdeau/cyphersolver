import json,re,math,random,unicodedata,collections
R="/Users/bdudout/Documents/cypher/dechiffrements-europe/"
K=json.load(open(R+'rusdorf-clm10421/B-mesure-cle/cle-etendue.json'))['lettres']
AL='abcdefghilmnopqrstuxyz'
def norm(t):
    i=t.find('*** START');t=t[i:t.find('*** END')] if i>=0 else t
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c)).replace('j','i').replace('v','u').replace('ß','ss')
    return re.sub('[^'+AL+']+',' ',t)
C='cistarelli-1520/sources/corpus/pg'
corp={'it':[C+x+'.txt' for x in('56498','61704','61705','61706','45334')],
 'fr':['cambrai-luxembourg-1710/test-villars1710/corpus_fr_1700_rakoczi.txt'],'la':['moronus-1511/cribs-2026-11-05/tools/latin_corpus.txt']}
class LM:
    def __init__(s,t):
        t=t.replace(' ','')          # les series n'ont pas d'espaces
        s.c=[collections.Counter(t[i:i+n] for i in range(len(t)-n+1)) for n in range(1,5)];s.N=len(t);s.m={}
    def p(s,h,x):
        if (h,x) in s.m: return s.m[h,x]
        q=(s.c[0][x]+1)/(s.N+len(AL))
        for n in range(1,len(h)+1):
            g=h[-n:];q=(s.c[n][g+x]+5*q)/(s.c[n-1][g]+5)
        s.m[h,x]=math.log10(q);return s.m[h,x]
    def sc(s,w):  # liste de lettres/None ; None = coupure
        t=0;h='';k=0
        for x in w:
            if x is None: h='';continue
            t+=s.p(h,x);k+=1;h=(h+x)[-3:]
        return t,k
L={k:LM(norm(' '.join(open(R+f,errors='replace').read() for f in v))) for k,v in corp.items()}
pos=[p for p in json.load(open('positions.json')) if p['lettre']]
S=collections.OrderedDict()
for p in pos: S.setdefault(p['serie'],[]).append(p['num'] if p['accord'] else None)
S=list(S.values())
cnt=collections.Counter(x for s in S for x in s if x)
def rank(n,key):
    key={a:b for a,b in key.items() if a!=n};T=[s for s in S if n in s];r=[]
    for x in AL:
        k=dict(key);k[n]=x;r.append((sum(L['it'].sc([k.get(q) for q in s])[0] for s in T),x))
    r.sort(reverse=True);return r
res={}
cal=[]
for n in sorted(K,key=int):
    if cnt[n]>=4:
        r=rank(n,K);cal.append((n,cnt[n],K[n],r[0][1],round(r[0][0]-r[1][0],2)))
rate=sum(c[2]==c[3] for c in cal)/len(cal)
r=rank('15',K);res['T1']=dict(n15=cnt['15'],premier=r[0][1],second=r[1][1],marge=r[0][0]-r[1][0],etalonnage=[sum(c[2]==c[3] for c in cal),len(cal),rate],detail=cal,
  REUSSI=r[0][1]=='a' and r[0][0]-r[1][0]>=2 and rate>=.8)
K2=dict(K,**({'15':'a'} if res['T1']['REUSSI'] else {}))
res['secondaire']=[]
for n in sorted(cnt,key=int):
    if n not in K2 and cnt[n]>=2:
        q=rank(n,K2);res['secondaire'].append((n,cnt[n],q[0][1],q[1][1],round(q[0][0]-q[1][0],2),q[0][0]-q[1][0]>=2))
ks=sorted({x for s in S for x in s if x in K});vs=[K[x] for x in ks]
for la in L:
    def f(k): 
        t=n=0
        for s in S:
            a,b=L[la].sc([k.get(q) for q in s]);t+=a;n+=b
        return t/n,n
    real,n=f(K);rnd=random.Random(20261222);v=vs[:];W=[]
    for _ in range(5000): rnd.shuffle(v);W.append(f(dict(zip(ks,v)))[0])
    m=sum(W)/5000;sd=(sum((x-m)**2 for x in W)/5000)**.5
    res['T2_'+la]=dict(lettres=n,reel=real,temoin_moyen=m,temoin_max=max(W),z=(real-m)/sd,temoins_ge=sum(x>=real for x in W))
res['T2_REUSSI']=res['T2_it']['temoins_ge']==0 and res['T2_it']['z']>=5
json.dump(res,open('resultat-tests.json','x'),indent=1);print(json.dumps(res))
