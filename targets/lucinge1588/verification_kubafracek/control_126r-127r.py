"""Shuffled-key control for ff. 126r-127r, the same rule as control.py (part 1): the decoded letters are divided into words
of 4 letters or more found in George Lasry's own Readable text (../lasry/report/readable.md); score = share of the letters
covered. True key against 200 shuffled keys (the 41 values permuted), fixed seed. Prints; writes nothing.
usage: python control_126r-127r.py [page ...]   (default 126r 126v 127r; 25 Dec 2026, second session: pages may be given)"""
import os,re,sys,random
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../rest')
import decode as d
from check_reading import norm
K=d.key(H+'/../rest/key.tsv')
W={norm(x) for x in re.split(r"[^\w]+",open(H+'/../lasry/report/readable.md',encoding='utf-8').read().replace('*',''))}
W={w for w in W if len(w)>=4 and w.isalpha()};M=max(map(len,W))
runs=[[]]
for p in (sys.argv[1:] or ('126r','126v','127r')):
    for n,t in d.lines(H+f'/transcription_{p}_v2.txt'):
        for x in t:
            if x[0]=='<' or re.match(r'n\d',x): runs.append([])
            elif x.rstrip('?') in K: runs[-1].append(x.rstrip('?'))
def cover(k):
    tot=got=0
    for r in runs:
        s=''.join('' if k[x]=='NULL' else k[x] for x in r);b=[0]*(len(s)+1);tot+=len(s)
        for i in range(1,len(s)+1):
            b[i]=b[i-1]
            for L in range(4,min(M,i)+1):
                if s[i-L:i] in W: b[i]=max(b[i],b[i-L]+L)
        got+=b[-1]
    return got/tot
if __name__=='__main__':
    R=random.Random(126);v=list(K.values());c=[]
    for _ in range(200):
        R.shuffle(v);c.append(cover(dict(zip(K,v))))
    print(f'word list {len(W)}; letters covered: true key {cover(K):.3f}; 200 shuffled keys: mean {sum(c)/200:.3f}, best {max(c):.3f}')
