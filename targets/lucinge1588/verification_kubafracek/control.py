"""Two controls for f. 134r. Prints; writes nothing. Fixed seeds.
1. Word division by one automatic rule with the true key and with 1,000 shuffled keys. Word list: George Lasry's
   Readable text of his own pages (../lasry/report/readable.md), words of 4 letters or more. Score = share of the
   decoded letters that the best division covers with such words.
2. The bold-D sign (label 0) and the bold-B sign on the other pages (../rest/transcription, B copies where they exist):
   how often the next letters open a clause word, against random places on the same pages. The list of opening words was
   written after looking at these places, so this is a description, not a blind test."""
import os,re,sys,glob,random
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../rest')
import decode as d
from check_reading import norm
K=d.key(H+'/../rest/key.tsv')
W={norm(x) for x in re.split(r"[^\w]+",open(H+'/../lasry/report/readable.md',encoding='utf-8').read().replace('*',''))}
W={w for w in W if len(w)>=4 and w.isalpha()};M=max(map(len,W))
runs=[[]]
for n,t in d.lines(H+'/transcription_134r_v2.txt'):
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
    R=random.Random(134);v=list(K.values());c=[]
    for _ in range(1000):
        R.shuffle(v);c.append(cover(dict(zip(K,v))))
    print(f'1. word list {len(W)}; letters covered: true key {cover(K):.3f}; 1,000 shuffled keys: mean {sum(c)/1000:.3f}, best {max(c):.3f}')
    O=re.compile('(et|car|mais|il|elle|ie|iay|ce|si|sinon|cependant|quand|quant|toutesfois|bref|iusque|donc)')
    tr={os.path.basename(f):f for f in glob.glob(H+'/../rest/transcription/*.txt')}
    tr.update({os.path.basename(f):f for f in glob.glob(H+'/../rest/transcription/B/*.txt')});tr.pop('134r.txt')
    hit=n=0;S=[]
    for p in sorted(tr):
        s='';marks=set()
        for l,t in d.lines(tr[p]):
            if l[0]=='M': continue
            for x in t:
                if x.rstrip('?')=='0' or x.startswith(('*B','*bold-B','*small-bold-B')): marks.add(len(s))
                else: s+=d.dec([x],K).replace(' ','')
        for i in marks: n+=1;hit+=bool(O.match(s,i))
        S.append((s,len(marks)))
    sim=[sum(bool(O.match(s,R.randrange(len(s)))) for s,k in S for _ in range(k))/n for _ in range(1000)]
    print(f'2. marks on the other 19 pages {n}; followed by a listed opening {hit/n:.3f}; random places: mean {sum(sim)/1000:.3f}, best of 1,000 {max(sim):.3f}')
