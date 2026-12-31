"""Permuted-key control on the finished transcription (post hoc, NOT a held-out test: the transcription was settled with the decode in view).
Score = log-probability per letter of the best split of the decode into Italian words (unigram model on the project's lang/lexicons/it.json.gz;
unknown letters cost a fixed penalty), so long real words count and a string of short filler words does not saturate it.
Controls: the values of the key are shuffled among its labels, 200 times, seed 11291 (as in protocol/measure.py).
Usage: control.py KEY transcription it.json.gz"""
import sys,json,gzip,math,random,re
K={}
for l in open(sys.argv[1],encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    f=l.rstrip('\n').split('\t'); K[f[0]]=f[1].split('|')[0]
K={a:('' if b=='-' else re.sub(r'[^a-z]','',b)) for a,b in K.items()}
norm=lambda s: s.replace('v','u').replace('j','i').replace('y','i')
lex=json.load(gzip.open(sys.argv[3],'rt',encoding='utf8'))
items=lex.items() if isinstance(lex,dict) else [(w,1) for w in lex]
W={}
for w,c in items:
    w=norm(w.lower())
    if re.fullmatch('[a-z]+',w):
        c=c if isinstance(c,(int,float)) else 1
        W[w]=W.get(w,0)+max(float(c),1e-9)
T=sum(W.values()); LP={w:math.log(c/T) for w,c in W.items() if len(w)>1 or w in 'aeio'}
ML=min(18,max(map(len,LP))); UNK=-13.0   # cost of one letter outside any word
lines=[]
for l in open(sys.argv[2],encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    lines+= [t if t=='n_?' else t.rstrip('?') for t in l.partition(':')[2].split()]
toks=[t for t in lines if t in K]
def score(k):
    s=norm(''.join(k[t] for t in toks)); n=len(s); best=[0.0]+[-1e18]*n; back=[0]*(n+1)
    for i in range(1,n+1):
        b=best[i-1]+UNK; bk=1
        for L in range(1,min(ML,i)+1):
            p=LP.get(s[i-L:i])
            if p is not None and best[i-L]+p>b: b=best[i-L]+p; bk=L
        best[i]=b; back[i]=bk
    words=[]; i=n
    while i>0: words.append(s[i-back[i]:i]); i-=back[i]
    long5=sum(len(w) for w in words if len(w)>=5 and w in LP)/n
    return best[n]/n, long5, n
a=score(K); rng=random.Random(11291); ks=list(K); vs=[K[x] for x in ks]; c=[]
for i in range(200):
    v=vs[:]; rng.shuffle(v); c.append(score(dict(zip(ks,v)))[:2])
s=sorted(x[0] for x in c); q=sorted(x[1] for x in c)
print('signs %d, letters %d'%(len(toks),a[2]))
print('log-prob per letter: key %.3f | 200 permuted keys: best %.3f, mean %.3f'%(a[0],s[-1],sum(s)/200))
print('letters inside dictionary words of 5+ letters: key %.3f | 200 permuted keys: best %.3f, mean %.3f'%(a[1],q[-1],sum(q)/200))
print('controls at or above the key: %d (log-prob), %d (long words)'%(sum(x>=a[0] for x in s),sum(x>=a[1] for x in q)))
