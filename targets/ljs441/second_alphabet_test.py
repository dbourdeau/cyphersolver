"""The second alphabet of LJS 441: how rare is the pattern of repeats?
1. every 17-letter stretch of the Arabic texts (spaces ignored) with the repeats of f. 20r line 14, different signs being different letters;
   "2" and "3" may or may not be the same letter;
2. al- words of seven letters that fit f. 21r line 20, with alif and r from f. 20r and its other letters barred from the open places.
3. with --decoys N first: the power of test 1. N patterns with the same signs in random order, and 100 real 17-letter phrases with nine different
   letters: how often does any (other) stretch fit? Added 24 Dec 2026 on Brice Dudout's review. Nought every time, or nearly: test 1 is no support.
Run from the repository root: PYTHONUTF8=1 python targets/ljs441/second_alphabet_test.py lang/corpora/ar-classical-poetry.txt [...]
Fetch the texts first: python -m lang.corpora <id>, python -m lang.build_ar_poetry."""
import sys,re,collections
import numpy as np
P='4SDXVDTX2VDXm4ZTD'                          # m = the "3"
READ='عشرهدراهمدرهمعقار'
NORM=str.maketrans({'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ئ':'ي','ؤ':'و','ة':'ه','ء':None})
def ok(w,p=None):
    m={}
    for s,c in zip(p or P,w):
        if m.setdefault(s,c)!=c: return False
    v=[m[s] for s in m if s!='m']
    return len(set(v))==len(v) and ('m' not in m or m['m']==m['2'] or m['m'] not in v)
assert ok(READ),READ
decoys=0
if sys.argv[1:2]==['--decoys']: decoys=int(sys.argv[2]); del sys.argv[1:3]
T=[]
eq=[(i,j) for j in range(17) for i in [P.index(P[j])] if i<j]
tot=0; hits=collections.Counter(); words=collections.Counter()
for f in sys.argv[1:]:
    t=open(f,encoding='utf8',errors='ignore').read().translate(NORM); t=re.sub('[^ا-ي\\s]','',t).replace('ـ','')
    words.update(re.findall('ال[ا-ي]{5}\\b',t))
    s=re.sub('\\s','',t); a=np.frombuffer(s.encode('utf-16-le'),dtype=np.uint16); T.append((s,a)); n=len(a)-16; k=np.ones(n,bool); tot+=n
    for i,j in eq: k&=a[i:n+i]==a[j:n+j]
    for q in np.flatnonzero(k):
        w=s[q:q+17]
        if ok(w): hits[w]+=1
print('repeats required:',len(eq),' windows:',tot,' fitting:',sum(hits.values()),'different:',len(hits)); print(hits.most_common(15))
used=set('عشدهمق'); out=[(w,c) for w,c in words.most_common() if w[3]=='ا' and w[6]=='ر' and len({w[2],w[4],w[5]})==3 and not ({w[2],w[4],w[5]}&(used|set('ارل')))]
print('f. 21r words:',len(out),out[:40])

def fits(p):
    q=[(p.index(c),j) for j,c in enumerate(p) if p.index(c)<j]; out=set()
    for s,a in T:
        n=len(a)-16; x=np.flatnonzero(a[q[0][0]:n+q[0][0]]==a[q[0][1]:n+q[0][1]])
        for i,j in q[1:]: x=x[a[x+i]==a[x+j]]
        out|={s[k:k+17] for k in x if ok(s[k:k+17],p)}
    return out
if decoys:
    import random
    R=random.Random(441); h=[len(fits(''.join(R.sample(P,17)))) for _ in range(decoys)]
    print('patterns in random order:',decoys,' with a fitting stretch:',sum(x>0 for x in h))
    o=[]
    while len(o)<100:
        s=R.choices([s for s,_ in T],weights=[len(s) for s,_ in T])[0]; k=R.randrange(len(s)-17); w=s[k:k+17]
        if len(set(w))==9: o.append(len(fits(w)-{w}))
    print('real phrases:',len(o),' with a second phrase that fits:',sum(x>0 for x in o))
