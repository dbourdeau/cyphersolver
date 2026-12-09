"""Frozen tests. Run once: python3 -I run_tests.py  (from this folder)."""
import re,random,sys
sys.path.insert(0,'.')
from decode import A,DEC
random.seed(17591759)
WORDS=set(open('wordlist.txt').read().split())
def read(path):
    lines=[]
    for line in open(path):
        groups=[[s for s in g.split() if s in A or s=='?'] for g in line.strip().split('/')]
        lines.append([g for g in groups if g])
    return lines
def dec_seq(signs,phase):
    return ''.join(DEC.get(((k+phase)%5,s),'?') for k,s in enumerate(signs))
def lev(a,b):
    prev=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        cur=[i]
        for j,cb in enumerate(b,1):
            cur.append(min(prev[j]+1,cur[j-1]+1,prev[j-1]+(ca!=cb)))
        prev=cur
    return prev[-1]
def norm(t): return re.sub('[^a-z&]','',t.lower().replace('j','i').replace('v','u'))
def coverage(text):
    n=len(text); best=[0]*(n+1)
    for i in range(1,n+1):
        best[i]=best[i-1]
        for L in range(3,min(16,i)+1):
            if text[i-L:i] in WORDS: best[i]=max(best[i],best[i-L]+L)
    return best[n]/max(1,n)
def variants(lines):
    flat=[s for l in lines for g in l for s in g]
    out={}
    for ph in range(5): out[f'V1 continuous phase {ph}']=dec_seq(flat,ph)
    for ph in range(5): out[f'V2 restart per group phase {ph}']=''.join(dec_seq(g,ph) for l in lines for g in l)
    v3=''
    for l in lines:
        s=[x for g in l for x in g]
        v3+=max((dec_seq(s,ph) for ph in range(5)),key=coverage)
    out['V3 best phase per line']=v3
    return out
def shuffled(lines):
    flat=[s for l in lines for g in l for s in g]; random.shuffle(flat); it=iter(flat)
    return [[[next(it) for _ in g] for g in l] for l in lines]
# Test 1: page 410 against the margin gloss
gl=norm(open('gloss_p0410.txt').read()).replace('&','and')
l410=read('consensus_p0410.txt'); flat=[s for l in l410 for g in l for s in g]
res={ph:1-lev(dec_seq(flat,ph).replace('&','and'),gl)/len(gl) for ph in range(5)}
nulls=[]
for _ in range(1000):
    sh=shuffled(l410); f=[s for l in sh for g in l for s in g]
    nulls.append(max(1-lev(dec_seq(f,ph).replace('&','and'),gl)/len(gl) for ph in range(5)))
print('TEST 1 page 410: score by phase',{k:round(v,3) for k,v in res.items()},'primary (phase 0):',round(res[0],3),'null max',round(max(nulls),3))
print('  decoded phase 0:',dec_seq(flat,0)); print('  gloss          :',gl)
print('  PASS' if res[0]>=0.85 and res[0]>max(nulls) else '  MISS')
# Test 2: pages 457-458 (no gloss): strict word coverage
l45=read('consensus_p0457.txt')+read('consensus_p0458.txt')
vs=variants(l45); best=max(vs,key=lambda k:coverage(vs[k]))
sc=coverage(vs[best])
nulls=[]
for _ in range(200):
    v=variants(shuffled(l45)); nulls.append(max(coverage(x) for x in v.values()))
print('TEST 2 pages 457-458: best variant',best,'coverage',round(sc,3),'null max',round(max(nulls),3))
for k,v in vs.items(): print('   ',k,round(coverage(v),3))
print('  decoded:',vs[best])
print('  PASS' if sc>=0.75 and sc>max(nulls) else '  MISS')
