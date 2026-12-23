import gzip,re,numpy as np,os
A='абвгдежзиклмнопрстуфхцчшщьыэюя'
IX={c:i for i,c in enumerate(A)}
P='ru4.npy'
if not os.path.exists(P):
    t=gzip.open('C:/Users/dbour/cypher-hunt500b/targets/stomoniakov1921/ru_wiki_corpus.txt.gz','rt',encoding='utf8').read().lower()
    t=t.replace('ё','е').replace('й','и').replace('ъ','ь'); x=np.array([IX[c] for c in t if c in IX])
    n=30; c=np.bincount(((x[:-3]*n+x[1:-2])*n+x[2:-1])*n+x[3:],minlength=n**4).reshape(n**3,n)+0.1
    np.save(P,np.log(c/c.sum(1,keepdims=True)).ravel())
TB=np.load(P)
def score(s):
    s=s.replace('ё','е').replace('й','и').replace('ъ','ь')
    x=np.array([IX[c] for c in s if c in IX])
    if len(x)<5: return -9
    return TB[((x[:-3]*30+x[1:-2])*30+x[2:-1])*30+x[3:]].mean()
