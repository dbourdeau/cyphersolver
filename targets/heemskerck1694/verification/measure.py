import random,re,difflib
from decode import *
T=toks('cipher_A.txt'); i=[k for k,t in enumerate(T) if t.startswith('{toe doende')][0]
H=T[i+1:]
c=''.join(l for l in open('clear_A.txt') if l[0]!='#').replace('=\n','').lower()
c=c[c.index('voor den\n')+8:]
def n(s): return re.sub('[^a-z]','',s).replace('v','u').replace('w','u').replace('j','i').replace('y','i')
C=n(c)
def score(p):
    s=''.join(n(x) for x in decode(H,p) if x.isalpha() and x[0]!='{')
    m=sum(b.size for b in difflib.SequenceMatcher(None,s,C,autojunk=False).get_matching_blocks())
    return m/len(s),len(s)
t,N=score(AL); random.seed(1694); w=[]
for _ in range(200):
    p=list(AL);random.shuffle(p);w.append(score(p)[0])
print(f'held-out letters {N}; true key {t:.3f}; 200 shuffled keys best {max(w):.3f} mean {sum(w)/200:.3f}')
