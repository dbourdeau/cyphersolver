# match a text written by first letters against Latin texts in a zip. args: zip file(s). prints best windows per 12-token segment
import zipfile,sys,re,site,unicodedata
sys.path.append(site.getusersitepackages())
import numpy as np
# Cassino 23 p. 121: each token = set of allowed first letters ('=' whole-word start)
L1='=quidam a f mt sf sf e p sf n n d uv d c m i uv e f g a e p m f i p e =sic =quidam =frat e e p cr h i d d a e p m d c e s =ea q n a'.split()
L2='q a f n a m e s h uvn s a q p e a uv h e uv uv f uv c e m uv uv s iuv m a d d q o r c'.split()
T=L1+L2
words=[];src=[]
def texts():
    for z in sys.argv[1:]:
        if z.endswith('.zip'):
            Z=zipfile.ZipFile(z)
            for n in Z.namelist():
                if n.endswith('.txt'): yield n,Z.read(n).decode('utf8','replace')
        else: yield z,re.sub(r'<note.*?</note>|<[^>]+>',' ',open(z,encoding='utf8',errors='replace').read(),flags=re.S)
for n,raw in texts():
        t=unicodedata.normalize('NFD',raw).lower(); w=re.findall(r'[a-z]+',re.sub(r'[̀-ͯ]','',t))
        src.append((len(words),n)); words+=w+['zz']*5
print(len(words),'words',len(src),'files')
A=np.array([ord(w[0]) for w in words],dtype=np.uint8); N=len(A)
def hit(t):
    if t[0]=='=':
        h=np.zeros(N,np.int8); p=t[1:]
        for i,w in enumerate(words):
            if w.startswith(p): h[i]=2
        return h
    a=t.replace('i','ij') if 'i' in t else t
    if 'c' in a and len(a)<3: a=a
    return np.isin(A,[ord(c) for c in a]).astype(np.int8)
C={t:hit(t) for t in set(T)}
G=12; best=[]
for s in range(0,len(T)-G+1):
    S=np.zeros(N-G,np.int16)
    for k in range(G): S+=C[T[s+k]][k:N-G+k]
    mx=sum(2 if x[0]=='=' else 1 for x in T[s:s+G])
    for i in np.argsort(-S)[:3]: best.append((mx-int(S[i]),s,int(i)))
best.sort()
for m,s,i in best[:25]:
    f=[n for a,n in src if a<=i][-1]
    print('miss',m,'seg',s,f.split('/')[-1],'|',' '.join(T[s:s+G]),'|',' '.join(words[i-3:i+G+3]))
