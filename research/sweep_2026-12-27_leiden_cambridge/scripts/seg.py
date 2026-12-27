"""B.16.3 cryptogram: vowel = next consonant, b f k p x each either; best segmentations by the Latin lexicon"""
import gzip,json,math,itertools
d=json.load(gzip.open('lang/lexicons/la.json.gz','rt',encoding='utf8'))
if isinstance(d,list): d={w:1 for w in d}
print(type(d),len(d),list(d.items())[:3])
if not all(isinstance(v,(int,float)) for v in list(d.values())[:50]):
    k=[k for k in d if isinstance(d[k],(dict,list))]; print(k); d=d[k[0]]; d=d if isinstance(d,dict) else {w:1 for w in d}
T=sum(d.values()); L={}
for w,c in d.items():
    w=w.lower().replace('v','u').replace('j','i'); L[w]=L.get(w,0)+c
M={'b':'ab','f':'ef','k':'ik','p':'op','x':'ux'}
def best(s,n=8):
    B=[[] for _ in range(len(s)+1)]; B[0]=[(0,())]
    for i in range(len(s)):
        if not B[i]: continue
        for j in range(i+1,min(len(s),i+12)+1):
            for v in map(''.join,itertools.product(*[M.get(c,c) for c in s[i:j]])):
                if v in L and (len(v)>1 or v in 'aeo'):
                    p=math.log(L[v]/T)-2
                    B[j]+=[(q+p,w+(v,)) for q,w in B[i]]
        for j in range(i+1,len(s)+1): B[j]=sorted(set(B[j]),reverse=True)[:n*4]
    return B[-1][:n]
for s in ('bstcbpkbt','ktfpr','ktfprm','bpfrp','bpfrptxf','txf','mbpfrp','bstcbpkbtktfprmbpfrptxf','bstcbpkbtktfpr','ktfprmbpfrp'):
    print(s,best(s)); print(s+' reversed',best(s[::-1],5))
