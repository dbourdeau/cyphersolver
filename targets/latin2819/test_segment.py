# segmentation test: how well does the 30-letter string split into words of a language, against shuffles of its own letters
import re,math,random,sys,collections,unicodedata
S='eravadapascantazseiorkefestaes'
def words(f,a=0,b=1):
    t=open(f,encoding='utf8',errors='ignore').read();t=t[int(len(t)*a):int(len(t)*b)]
    t=unicodedata.normalize('NFD',t.lower());t=''.join(c for c in t if unicodedata.category(c)!='Mn')
    return re.findall(r'[a-z]+',t)
def model(ws):
    c=collections.Counter(w for w in ws if len(w)<15);n=sum(c.values())
    ones={'a','e','o','d','y','s','l'}
    return {w:math.log(k/n) for w,k in c.items() if (k>=3 and len(w)>1) or w in ones},n
def score(s,m):
    b=[0]+[-1e9]*len(s);p=[None]*(len(s)+1)
    for i in range(1,len(s)+1):
        for j in range(max(0,i-14),i):
            w=s[j:i];v=m.get(w)
            if v is None:
                if i-j==1: v=-12.5
                else: continue
            if b[j]+v>b[i]: b[i]=b[j]+v;p[i]=(j,w if w in m else w.upper())
    o=[];i=len(s)
    while i: j,w=p[i];o.append(w);i=j
    return b[-1],o[::-1]
if __name__=='__main__':
    random.seed(1)
    for a in sys.argv[1:]:
        name,f,lo,hi=a.split('@');w=words(f,float(lo),float(hi));w=w[:400000];m,n=model(w);s,o=score(S,m);r=[]
        for _ in range(500):
            l=list(S);random.shuffle(l);r.append(score(''.join(l),m)[0])
        mu=sum(r)/len(r);sd=(sum((x-mu)**2 for x in r)/len(r))**.5
        print(f'{name:12} words {n:7} score {s:7.1f} shuffled {mu:7.1f} z {(s-mu)/sd:5.2f} best shuffle {max(r):7.1f} |',' '.join(o))
