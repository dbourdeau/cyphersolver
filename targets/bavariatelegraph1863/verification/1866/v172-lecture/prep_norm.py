import json,random,re,sys,math,glob,collections,unicodedata
import os;sys.path.insert(0,os.path.abspath('..'));H=os.getcwd();os.chdir('..')
from compare import A,B,ga,gb
os.chdir(H)
import difflib
F=json.load(open('../table-finale.json'))['T'];M=json.load(open('../table1866.json'))['T']
_n0=lambda s:re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)))
n=lambda s:_n0(s).replace('j','i').replace('v','u').replace('y','i')
g=json.load(open('../../bayhsta-wien1705-1864/transcriptions.json'))['1704_v172']['g'].split();assert len(g)==79
R={k:x['v'] for k,x in F.items()};M1={k:x['v'] for k,x in M.items()}
def perm(t,r):
    ks=sorted(t);v=[t[k] for k in ks];r.shuffle(v);return dict(zip(ks,v))
def sheet(gs,t):
    ids={};o=[]
    for i,x in enumerate(gs,1):
        if x in t:o.append(f'{i}:{t[x]}')
        else:
            if x is None:k='?%d'%i
            else:k=x
            ids.setdefault(k,len(ids)+1);o.append(f'{i}:<{ids[k]}>')
    return '\n'.join('  '.join(o[i:i+10]) for i in range(0,len(o),10))
a,b=ga(A['340']),gb(B['340']);e=[None]*len(a)
for m in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
    for i in range(m.size):e[m.a+i]=a[m.a+i]
S={'R':sheet(g,R),'D1':sheet(g,perm(R,random.Random(17203))),'D2':sheet(g,perm(R,random.Random(17204))),'E':sheet(e,M1)}
if __name__=='__main__':
    o=['R','D1','D2','E'];random.Random(17202).shuffle(o)
    json.dump({'ordre':o,'E':e},open('/tmp/claude-501/zz-ordre.json','w'))
    open('/tmp/claude-501/zz-f.txt','w').write('\n\n'.join(f'TEXTE {i}\n{S[k]}' for i,k in enumerate(o,1)))
    C=''.join(n(open(f,errors='ignore').read()) for f in sys.argv[1:])
    print('corpus',len(C));N=5;ct=collections.Counter(C[i:i+N] for i in range(len(C)-N+1));cx=collections.Counter()
    for k,v in ct.items():cx[k[:-1]]+=v
    lo={};K4=collections.Counter(C[i:i+3] for i in range(len(C)-2));K2=collections.Counter(C[i:i+2] for i in range(len(C)-1))
    def lp(w):
        if w not in lo:
            p3=(K4[w[2:]]+.1)/(K2[w[2:4]]+2.6);lo[w]=math.log10((ct[w]+5*p3)/(cx[w[:4]]+5))
        return lo[w]
    def score(t):
        s=k=0;run=[]
        for x in g+[None]:
            if x in t:run.append(n(t[x]));continue
            if len(run)>1:
                q=''.join(run)
                for i in range(len(q)-4):s+=lp(q[i:i+5]);k+=1
            run=[]
        return s/k,k
    for nom,t in(('489',R),('364',M1)):
        r=random.Random(17201);o=score(t);w=[score(perm(t,r))[0] for _ in range(5000)];mu=sum(w)/5000;sd=(sum((x-mu)**2 for x in w)/5000)**.5
        print('T1',nom,'score %.3f (%d) temoins moy %.3f max %.3f z %.2f p=%.4f'%(*o,mu,max(w),(o[0]-mu)/sd,(1+sum(x>=o[0] for x in w))/5001))
