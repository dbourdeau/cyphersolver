"""The second alphabet of LJS 441: how rare is the pattern of repeats?
1. every 17-letter stretch of the Arabic texts (spaces ignored) with the repeats of f. 20r line 14, different signs being different letters;
   "2" and "3" may or may not be the same letter;
2. al- words of seven letters that fit f. 21r line 20, with alif and r from f. 20r and its other letters barred from the open places.
Run from the repository root: PYTHONUTF8=1 python targets/ljs441/second_alphabet_test.py lang/corpora/ar-classical-poetry.txt [...]
Fetch the texts first: python -m lang.corpora <id>, python -m lang.build_ar_poetry."""
import sys,re,collections
import numpy as np
P='4SDXVDTX2VDXm4ZTD'                          # m = the "3"
READ='عشرهدراهمدرهمعقار'
NORM=str.maketrans({'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ئ':'ي','ؤ':'و','ة':'ه','ء':None})
def ok(w,free=True):
    m={}
    for s,c in zip(P,w):
        if m.setdefault(s,c)!=c: return False
    v=[m[s] for s in m if s!='m']
    return len(set(v))==len(v) and (m['m']==m['2'] or m['m'] not in v)
assert ok(READ),READ
eq=[(i,j) for j in range(17) for i in [P.index(P[j])] if i<j]
tot=0; hits=collections.Counter(); words=collections.Counter()
for f in sys.argv[1:]:
    t=open(f,encoding='utf8',errors='ignore').read().translate(NORM); t=re.sub('[^ا-ي\\s]','',t).replace('ـ','')
    words.update(re.findall('ال[ا-ي]{5}\\b',t))
    s=re.sub('\\s','',t); a=np.frombuffer(s.encode('utf-16-le'),dtype=np.uint16); n=len(a)-16; k=np.ones(n,bool); tot+=n
    for i,j in eq: k&=a[i:n+i]==a[j:n+j]
    for q in np.flatnonzero(k):
        w=s[q:q+17]
        if ok(w): hits[w]+=1
print('repeats required:',len(eq),' windows:',tot,' fitting:',sum(hits.values()),'different:',len(hits)); print(hits.most_common(15))
used=set('عشدهمق'); out=[(w,c) for w,c in words.most_common() if w[3]=='ا' and w[6]=='ر' and len({w[2],w[4],w[5]})==3 and not ({w[2],w[4],w[5]}&(used|set('ارل')))]
print('f. 21r words:',len(out),out[:40])
