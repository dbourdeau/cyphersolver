import sys,re,html,random,math,csv,statistics as st
from collections import Counter
P,W=sys.argv[1:3]
key={r['code']:r['plain'] for r in csv.DictReader(open(P+'/key_marinus1641_origin-main.tsv'),delimiter='\t')}
def fold(s): return s.lower().replace('v','u').replace('j','i')
txt=''
for n in ('0119','0130','0139'):
    t=open(f'{W}/{n}.html',encoding='utf8',errors='replace').read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
    t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t)))
    t=re.sub(r'Ga naar voetnoot \d+','',t)
    i=t.find('Volgende -->'); i=max(i,0); j=t.find('voetnoot 1 ',i)
    txt+=t[i:j if j>0 else None]
txt=re.sub('[^a-z]','',fold(txt)); print('corpus',len(txt))
C3=Counter(txt[i:i+3] for i in range(len(txt)-2));C2=Counter(txt[i:i+2] for i in range(len(txt)-1));C1=Counter(txt);N=len(txt)
def lp(a,b,c):
    p1=(C1[c]+.5)/(N+13); p2=(C2[b+c]+5*p1)/(C1[b]+5)
    return math.log((C3[a+b+c]+5*p2)/(C2[a+b]+5))
def score(ws):
    v=[lp(*w[i:i+3]) for w in ws for i in range(len(w)-2)]; return sum(v)/len(v)
def rd(f):
    L=[l.split('\t')[1].split() for l in open(P+'/'+f).read().splitlines()[1:]]; L[0]=L[0][:-1]; return L
base=[key[str(c)] for c in range(20,43)]; rng=random.Random(1637)
for c in range(20,89): assert key[str(c)]==base[(c-20)%23]
def dec(L,b): return [fold(''.join(b[(int(x)-20)%23] for x in w)) for w in L]
L=rd('transcription_aveugle.tsv'); s=score(dec(L,base)); T=[]
for _ in range(200):
    b=base[:];rng.shuffle(b);T.append(score(dec(L,b)))
z=(s-st.mean(T))/st.stdev(T)
print('aveugle',dec(L,base)); print(f'cle {s:.3f} temoins {st.mean(T):.3f}+-{st.stdev(T):.3f} max {max(T):.3f} z={z:.2f}','PASSE' if s>max(T) and z>=4 else 'ECHEC')
print('retenue (non mesuree)',dec(rd('transcription_retenue.tsv'),base))
