import sys,random,collections
import numpy as np
sys.path.insert(0,'C:/Users/dbour/cypher-hunt500b')
L={'540':['errht ptybz by','sst gek stb','srdav zjdi','tp ebgfi ctpyuneof','de ces sevi auupo','set we aovsy','efgpu','wmpputg puiabe'],
'541':['msgho uv aypaesit','depekmv odyo pgaa ysgpt','wuune msave zeh ee scysel','u ni potnvgd','eikjhaukhwf euplot','dyiauuet','siaakkd','jgeick weaovsy','zejdvev tscazvsys','anttbgu ztysnw dzsosf'],
'542':['hvtosemhuvp','zfecayewt hmobvech','ciwshgg inelel rzecks','hkzfee ileo nevnbdvhjom','uldvdvh','zvhgwecvnto du nygzss','fgmdybp intzmjnw','iknazuvp wuzvag','nanzop jow ikcotop j','advyk jeo dc hrycia rod'],
'543':['gdywa bneecu','najp kddyc izjb','c kkaeb nwbb','cvspw cmc wtwtv','kxlzne sat ksbe','oeet lv','zmonf wgg','aa kteeko','eezoy','euao yiedelien','z azmja of','ybe sz onbu','zgot kt oaj owkze ofus','wyamt bie hku','auwoy rhn','j gdojd kk psf','mvosp o']}
A='abcdefghijklmnopqrstuvwxyz'
import glob,re,unicodedata
def norm(t):
    t=t.lower().replace('ł','l'); t=unicodedata.normalize('NFD',t); return re.sub('[^a-z]',' ',''.join(c for c in t if not unicodedata.combining(c)))
from lang import corpora
txt=open('C:/Users/dbour/cypher/lang/corpora/pl-gutenberg.txt',encoding='utf8').read()
if txt is None: print(dir(corpora)); sys.exit()
if not isinstance(txt,str): txt=' '.join(txt)
t=re.sub(' ','',norm(txt[:4000000])); print(len(t))
a=np.frombuffer(t.encode(),dtype='uint8')-97; a=a.astype(int)
T=np.zeros((26,26,26)); np.add.at(T,(a[:-2],a[1:-1],a[2:]),1); P=np.log((T+.3)/(T.sum(2,keepdims=True)+8))
def fit(units,p,sg,rng,rest=20,seed=0):
    r=np.random.default_rng(seed); xs=[];ps=[];m=[]
    for u in units:
        for i,c in enumerate(u): xs.append(ord(c)-97); ps.append(i%p); m.append(i>=2)
    x=np.array(xs);j=np.array(ps); ii=np.nonzero(np.array(m))[0]
    def s(k):
        v=(x-sg*k[j])%26; return P[v[ii-2],v[ii-1],v[ii]].sum()/len(ii)
    b=(-99,None)
    for _ in range(rest):
        k=r.integers(0,rng,p); c=s(k); imp=1
        while imp:
            imp=0
            for q in r.permutation(p):
                for w in range(rng):
                    z=k.copy(); z[q]=w; d=s(z)
                    if d>c+1e-9: k,c,imp=z,d,1
        if c>b[0]: b=(c,k)
    v=(x-sg*b[1][j])%26
    return round(b[0],3),b[1].tolist(),''.join(A[q] for q in v)[:110]
alln=[l for v in L.values() for l in v]
allc=''.join(alln).replace(' ',''); c=collections.Counter(allc); n=len(allc); print(n,'IC',sum(v*(v-1) for v in c.values())/n/(n-1),c.most_common())
random.seed(1); sh=list(allc); random.shuffle(sh); it=iter(sh); ctl=[''.join(next(it) if ch!=' ' else ' ' for ch in l) for l in alln]
def units(ls,mode):
    if mode=='run': return [''.join(ls).replace(' ','')]
    if mode=='line': return [l.replace(' ','') for l in ls]
    return [w for l in ls for w in l.split()]
# positive control: Polish text enciphered with a digit key, same lengths
pt=iter(t[500000:]); K=[2,7,1,9,4,3,5]
pos=[''.join(next(pt) for ch in l if ch!=' ') for l in alln]; pos=[''.join(A[(ord(c)-97+K[i%7])%26] for i,c in enumerate(w)) for w in pos]
print('POS',fit(pos,7,1,10)[:3])
for nm,ls in [('all',alln),('ctl',ctl)]+[(k,v) for k,v in L.items()]:
    R=[]
    for mode in('run','line','word'):
        for p in range(1,11):
            for sg in(1,-1):
                for rng in((10,) if sg<0 else (10,26)): R.append((fit(units(ls,mode),p,sg,rng,6),mode,p,sg,rng))
    R.sort(key=lambda r:-r[0][0]); print(nm); [print('  ',r) for r in R[:3]]
