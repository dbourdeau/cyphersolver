"""Held-out test. usage: python3 measure.py cipher_D0043.txt clear_D0045.txt
Arm A (decisive): key.py KEY. Arm L (secondary): the table posted by lskarada in issue #2953 for D/0086, single letters, syllabary, 27, 110, 116; no code words.
Score = 1 - Levenshtein(decode, clear)/max(len), letters only, v->u, j->i, y->i, accents dropped, '#' comment lines and [..] editorial marks of the clear dropped.
An unknown number counts as one wrong letter ('?'). Controls: 200 keys with values shuffled inside each class (single / syllable / code), seed 2212."""
import sys,re,random,unicodedata
from key import KEY,single,grid,code,toks,num
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub('[^a-z?]','',s).replace('v','u').replace('j','i').replace('y','i')
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
T=[t for l in toks(sys.argv[1]) for t in l if t!='/' and not t.endswith('x')]
def decode(K): return ''.join('?' if num(t) is None else K.get(num(t),'?') for t in T)
clear=norm(re.sub(r'\[[^\]]*\]','',''.join(l for l in open(sys.argv[2]) if not l.startswith('#'))))
def score(K):
    d=norm(decode(K)); return 1-lev(d,clear)/max(len(d),len(clear))
L={**single,**grid,27:'et',110:'che',116:'con'}
for a in (28,): L.pop(a,None)
if __name__=='__main__':
    print('groups',len(T),'clear letters',len(clear))
    a=score(KEY); l=score(L); print('arm A %.4f'%a); print('arm L %.4f'%l)
    r=random.Random(2212); c=[]
    for _ in range(200):
        K={}
        for cl in (single,grid,code):
            v=list(cl.values()); r.shuffle(v); K.update(zip(cl,v))
        c.append(score(K))
    m=max(c); print('controls max %.4f mean %.4f'%(m,sum(c)/200))
    print('MET' if a>=.85 and a-m>=.30 else 'NOT MET')
