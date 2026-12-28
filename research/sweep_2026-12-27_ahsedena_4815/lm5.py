# five-letter table from the OCR of the same archive; '#' (26) marks a word edge kept at random, other spaces are dropped
import re,glob,numpy as np,collections,unicodedata,random
W=collections.Counter();T=[]
for f in glob.glob('../ocr_*.txt'):
    for L in open(f,encoding='utf-8'):
        t=L.partition('\t')[2].lower().replace('ß','ss')
        t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
        w=re.findall(r'[a-z]+|[^a-z\s]+',t);T.append(w);W.update(x for x in w if x.isascii() and x.isalpha())
q=re.sub(r'[^a-z]+',' ',''.join(c for c in unicodedata.normalize('NFD',open('q.txt',encoding='utf-8').read().lower()) if not unicodedata.combining(c))).split() if __import__('os').path.exists('q.txt') else []
Q=set(q);print(len(T),'pages',sum(W.values()),'words; quijote',len(q))
ok={x for x,c in W.items() if (c>=3 and x in Q) or (c>=25 and len(x)>4) or x in 'gral telegrama telegrafos general mausser caballeria infanteria respetuosamente honrome ud vd'.split()};ok={x for x in ok if len(x)>1 or x in 'aeoyu'}
rng=random.Random(1);S=[]
def add(run):
    s='#'
    for x in run: s+=x+('#' if rng.random()<.25 else '')
    S.append(s if s[-1]=='#' else s+'#')
n=0
for w in T:
    r=[]
    for x in w:
        if x in ok:r.append(x)
        else:
            if x.isalpha() or x.isdigit():
                if len(r)>=3:add(r);n+=len(r)
                r=[]
    if len(r)>=3:add(r);n+=len(r)
print(n,'words kept');S='#'.join(S);print(S[5000:5300])
a=np.frombuffer(S.encode(),np.uint8).astype(np.int64)-97;a[a<0]=26
P=np.bincount(a,minlength=27)/len(a)
for k in range(2,6):
    N=len(a)-k+1;c=np.zeros(N,np.int64)
    for j in range(k):c=c*27+a[j:j+N]
    C=np.bincount(c,minlength=27**k).reshape(-1,27).astype(np.float32);ctx=C.sum(1,keepdims=True);u=(C>0).sum(1,keepdims=True)
    low=np.tile(P.reshape(-1,27),(27,1)) if k>2 else np.tile(P,(27,1))
    P=((C+u*low+1e-3*low)/(ctx+u+1e-3)).astype(np.float32)   # Witten-Bell
np.save('L5.npy',np.log(np.maximum(P,1e-7)).astype(np.float32).reshape((27,)*5));print('mean log per letter',np.log(P.reshape(-1)[c]).mean())
f=np.bincount(a[a<26],minlength=26)/ (a<26).sum();np.save('F1.npy',np.maximum(f,.0005)/np.maximum(f,.0005).sum())
