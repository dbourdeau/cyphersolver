import sys,re,random,math,unicodedata,collections
from decode import *
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('ç','z')); s=re.sub('[^a-z]','',s); return s.replace('v','u').replace('j','i').replace('y','i')
corp=norm(open('corpus-es1900-letters.txt',encoding='utf-8').read())
c3=collections.Counter(corp[i:i+3] for i in range(len(corp)-2)); c2=collections.Counter(corp[i:i+2] for i in range(len(corp)-2))
def score(s): return sum(math.log((c3[s[i:i+3]]+.1)/(c2[s[i:i+2]]+2.6)) for i in range(len(s)-2))/(len(s)-2)
k=load('../../key_frozen.tsv'); T=[x for _,t in lines('transcription_A.txt') for x in t if x!='/']
def dec(k): return norm(re.sub(r'\[.*?\]|\?','',''.join(tok(x,k,False) for x in T)))
s0=score(dec(k)); rnd=random.Random(1577); w=[]
for _ in range(200):
    q={a:dict(b) for a,b in k.items()}
    for kind in('cons','vowel','mark'):
        v=list(q[kind].values()); rnd.shuffle(v); q[kind]=dict(zip(q[kind],v))
    w.append(score(dec(q)))
w.sort(); print('corpus',len(corp),'signes',len(T),'car.',len(dec(k)),'sans valeur',sum(tok(x,k,False)=='?' for x in T))
print('cle gelee %.3f ; meilleur temoin %.3f ; mediane %.3f ; ecart %.3f'%(s0,w[-1],w[100],s0-w[-1]), 'REUSSI' if s0>w[-1] and s0-w[-1]>=.20 else 'ECHEC')
