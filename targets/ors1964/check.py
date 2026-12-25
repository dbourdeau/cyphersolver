"""python check.py <Persian word list>   (a few seconds)
Word list used: hermitdave/FrequencyWords, content/2018/fa/fa_50k.txt (GitHub), not copied here:
https://raw.githubusercontent.com/hermitdave/FrequencyWords/bd9e23103f0a7f89b4c604ecf8638e6f62ee0211/content/2018/fa/fa_50k.txt
sha256 96ea178f77022cdb2d358feb75a4fc474754daa224a4beba296ad777a514bdf7
1. blind_copy.txt against first_copy.txt (before any correction) and against transcription.txt.
2. chance test: signs covered by words of 4+ letters of the list, spaces ignored, true key against 1000 shuffled keys."""
import sys,re,random
from difflib import SequenceMatcher
from decode import KEY,lines
strip=lambda v:[t.rstrip('?') for t in v if t not in '#∴.' and t!='#']
B={k:strip(v) for k,v in lines('blind_copy.txt').items()}
for f in ('first_copy.txt','transcription.txt'):
    A={k:strip(v) for k,v in lines(f).items() if k in B}
    ok=sum(x.size for k in A for x in SequenceMatcher(None,A[k],B[k],autojunk=False).get_matching_blocks()); n=sum(map(len,A.values()))
    print(f'{f}: {ok} of {n} signs the same in the blind copy ({ok/n:.1%})')
    if f=='transcription.txt':
        for k in A:
            for o in SequenceMatcher(None,A[k],B[k],autojunk=False).get_opcodes():
                if o[0]!='equal': print(f'   line {k}: here {" ".join(KEY[x] for x in A[k][o[1]:o[2]]) or "-"} | blind {" ".join(KEY[x] for x in B[k][o[3]:o[4]]) or "-"}')
tr=str.maketrans({'ی':'ي','ک':'ك','گ':'ك','چ':'ج','پ':'ب','ژ':'ز','آ':'ا','أ':'ا','إ':'ا','ة':'ه','ؤ':'و','ئ':'ي','ذ':'غ'})
W={w for w in (re.sub('[^\u0621-\u064a]','',l.split()[0].translate(tr)) for l in open(sys.argv[1],encoding='utf8')) if len(w)>=4}
M=max(map(len,W)); text=''.join(KEY[t] for v in lines().values() for t in strip(v))
def cov(s):
    b=[0]*(len(s)+1)
    for i in range(1,len(s)+1):
        b[i]=b[i-1]
        for n in range(4,min(M,i)+1):
            if s[i-n:i] in W and b[i-n]+n>b[i]: b[i]=b[i-n]+n
    return b[-1]
al=sorted(set(text)); random.seed(1964); r=[]
for _ in range(1000):
    p=al[:]; random.shuffle(p); r.append(cov(text.translate(str.maketrans(dict(zip(al,p))))))
print(f'chance test: {cov(text)} of {len(text)} signs in words of 4+ letters with the printed key; 1000 shuffled keys: mean {sum(r)/1000:.0f}, best {max(r)}')
