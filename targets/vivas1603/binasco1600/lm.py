# letter-trigram model of Spanish, trained on words drawn from lang/lexicons/es.json.gz; score = mean log2 p per letter
import gzip,json,random,math,collections,re,unicodedata,sys
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('ç','z')); s=re.sub('[^a-z]','',s)
    s=s.replace('v','u').replace('j','i').replace('y','i'); return re.sub(r'(.)\1+',r'\1',s)
def train(path,n=400000):
    L=json.load(gzip.open(path)); r=random.Random(1600); w=list(L); t=norm(''.join(r.choices(w,[L[x] for x in w],k=n)))
    T=collections.Counter(t[i:i+3] for i in range(len(t)-2)); B=collections.Counter(t[i:i+2] for i in range(len(t)-1))
    return lambda a:math.log2((T[a]+.1)/(B[a[:2]]+2.6))
def score(f,runs):
    s=n=0
    for x in runs:
        x=norm(x)
        for i in range(len(x)-2): s+=f(x[i:i+3]); n+=1
    return s/max(n,1)
