"""Do the sigla equal the word initials of a passage in a Latin corpus? usage: initials.py latlib.zip
Finds the best Hamming match of each sigla row against the word initials of every file, with shuffled rows as control."""
import sys,zipfile,re,random,unicodedata
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
rows={'A':'NTSCLPTFGRS','B':'TRSHPNTTRSHPRTGVB','C':'LCLTNRSOCNST','C2':'ICLTMRMRSQCNST','C2a':'ICLTMRMRSOCNST','D2':'NDDFS','D':'NDDTDDFS','A+B':'NTSCLPTFGRS'+'TRSHPNTTRSHPRTGVB','C+B':'ICLTMRMRSQCNST'+'TRSHPNTTRSHPRTGVB','moissac':'VVVMDMRRRFFF'}
z=zipfile.ZipFile(sys.argv[1]); words=[];src=[]
for n in z.namelist():
    if not n.endswith('.txt'): continue
    t=z.read(n).decode('utf-8','replace'); t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c))
    w=re.findall(r'[a-z]+',t); words+=w; src+=[n.split('/',1)[-1]]*len(w)
print('words',len(words))
m={'j':'i','u':'v','k':'c'}
ini=np.frombuffer(''.join(m.get(w[0],w[0]) for w in words).encode(),dtype=np.uint8)
def best(s,top=0):
    q=np.frombuffer(s.replace('U','V').lower().encode(),dtype=np.uint8); L=len(q); N=len(ini)-L
    sc=np.zeros(N,dtype=np.int8)
    for i in range(L): sc+=(ini[i:i+N]==q[i])
    b=int(sc.max())
    return (b,int((sc==b).sum()),np.argsort(-sc,kind='stable')[:top]) if top else b
random.seed(1)
for k,s in rows.items():
    for tag,t in (('fwd',s),('rev',s[::-1])):
        b,c,ix=best(t,4)
        sh=[best(''.join(random.sample(t,len(t)))) for _ in range(12)]
        print(k,tag,len(s),'best',b,'x',c,'| shuffled',sorted(sh))
        for i in ix[:3 if tag=='fwd' else 1]: print('    ',src[i],':',' '.join(words[i:i+len(s)]))
