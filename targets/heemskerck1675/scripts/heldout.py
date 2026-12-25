import re,random,decode
from difflib import SequenceMatcher
# passages of scans 0129-0130 (left pages), numbers and period gloss as copied by reader H; u=v
t=open('lecteur_H.txt',encoding='utf-8').read()
L=t.splitlines();nums=[];gl=[];seen=set();cur=None;pairs=[]
N=None
for l in L:
    if l.startswith('N:'): N=l[2:]
    if l.startswith('G:') and N:
        if N in seen or '[...]' in N: N=None;continue
        seen.add(N)
        pairs.append(([int(x) for x in re.findall(r'\d+',re.sub(r'\{[^}]*\}',' ',N))],'' if 'none' in l else re.sub('[^a-z]','',l[2:].lower().replace('v','u'))));N=None
# lines without gloss continue the gloss of the line above
P=[]
for n,g in pairs:
    if not g and P: P[-1][0].extend(n)
    else: P.append([list(n),g])
nums=[p[0] for p in P];gl=[p[1] for p in P]
def lcs(a,b):
    r=[0]*(len(b)+1)
    for x in a:
        q=r[:]
        for j,y in enumerate(b): r[j+1]=q[j]+1 if x==y else max(q[j+1],r[j])
    return r[-1]
# whole passage per image kept as one string so that a word may run over a line
A=[x for n in nums for x in n];G=''.join(gl)
def score(K): return lcs(''.join(K.get(x,'?') for x in A),G)/len(A)
print('numbers',len(A),'gloss letters',len(G));s=score(decode.K);print('key %.4f'%s)
random.seed(20261223);ks=list(decode.K);v=[decode.K[k] for k in ks];r=[]
for _ in range(200):
    w=v[:];random.shuffle(w);r.append(score(dict(zip(ks,w))))
print('200 shuffled keys: max %.4f mean %.4f'%(max(r),sum(r)/200))
print(''.join(decode.K.get(x,'?') for x in A));print(G)
