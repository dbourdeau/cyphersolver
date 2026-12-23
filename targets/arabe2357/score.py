"""Word cover and trigram score shared by control.py here and in targets/arabe1224 (tables cached in the temp folder)."""
import csv,sys,gzip,json,re,random,math,os,pickle,tempfile
from collections import Counter,defaultdict
sys.stdout.reconfigure(encoding='utf8')
# corpora are git-ignored: point CYPHER_LANG at a lang/ folder that holds them
L=os.environ.get('CYPHER_LANG',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','lang'))+'/'
def norm(w):
    w=re.sub('[\u064b-\u0652\u0670\u0640ء]','',w)
    for a,b in (('أإآٱ','ا'),('ى','ي'),('ئ','ي'),('ؤ','و'),('ة','ه')):
        for c in a: w=w.replace(c,b)
    return w
CL=str.maketrans('خجذزشضظغف','ححدرسصطعق')
fold=lambda w:norm(w).translate(CL)
vc=os.path.join(tempfile.gettempdir(),'voc2764.pkl')
if os.path.exists(vc): V=pickle.load(open(vc,'rb'))
else:
    c=Counter(); f2=Counter()
    for f in ('ar-classical-poetry','ar-safadi-alhan','ar-safadi-kashf','ar-umari-tarif','ar-safi-hilli-diwan','ar-ibn-nubata-diwan'):
        for line in open(L+'corpora/'+f+'.txt',encoding='utf8'): c.update(line.split())
    for w,n in c.items():
        w=re.sub('[^ء-ي]','',fold(w))
        if len(w)>=3: f2[w]+=n
    V={w for w,_ in f2.most_common(20000)}; pickle.dump(V,open(vc,'wb'))
cache=os.path.join(tempfile.gettempdir(),'tri2764.pkl')
if os.path.exists(cache): tri,bi=pickle.load(open(cache,'rb'))
else:
    tri,bi=Counter(),Counter()
    for f in ('ar-safadi-alhan','ar-safadi-kashf','ar-umari-tarif','ar-safi-hilli-diwan','ar-ibn-nubata-diwan'):
        t=re.sub('[^ء-ي]','',fold(open(L+'corpora/'+f+'.txt',encoding='utf8').read()))
        tri.update(t[i:i+3] for i in range(len(t)-2)); bi.update(t[i:i+2] for i in range(len(t)-1))
    pickle.dump((tri,bi),open(cache,'wb'))
def cover(s):
    b=[0]*(len(s)+1)
    for i in range(1,len(s)+1):
        b[i]=b[i-1]
        for k in range(3,min(9,i)+1):
            if s[i-k:i] in V: b[i]=max(b[i],b[i-k]+k)
    return b[-1]
def lp(p):
    s=n=0
    for x in p:
        for i in range(len(x)-2):
            if '_' in x[i:i+3]: continue
            s+=math.log((tri[x[i:i+3]]+.1)/(bi[x[i:i+2]]+3)); n+=1
    return s/max(n,1)
