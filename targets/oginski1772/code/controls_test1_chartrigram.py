import sys,random,math,re,glob,csv
sys.path.insert(0,'/home/claude/bb_oginski')
import dec
from collections import Counter
AL='aąbcćdeęfghijklłmnńoóprsśtuwxyzźżqv'
def clean(s): return ''.join(ch for ch in s.lower() if ch in AL)
txt=''
for f in sorted(glob.glob('/home/claude/bb_oginski/corpus/*.txt')):
    t=open(f,encoding='utf-8').read(); t=t.split('-----')[0]; txt+=clean(t)
N=3; c3=Counter(txt[i:i+3] for i in range(len(txt)-2)); c2=Counter(txt[i:i+2] for i in range(len(txt)-1))
V=len(AL)
def lp(s):
    if len(s)<3: return -99
    tot=0
    for i in range(len(s)-2):
        tot+=math.log((c3[s[i:i+3]]+0.1)/(c2[s[i:i+2]]+0.1*V))
    return tot/(len(s)-2)
groups=[]
for l in open(sys.argv[1]):
    if l.startswith('s'):
        for g in l.split()[1:]: groups.append(g.replace('^','').replace('?',''))
groups=groups[:int(sys.argv[2])]
def decode(gs,K):
    out=[]
    for g in gs:
        try: c=float(g)
        except: continue
        if c in K: out.append(K[c][0])
    return clean(''.join(out))
K=dict(dec.K)
if __name__=='__main__':
    real=lp(decode(groups,K))
    print('corpus chars',len(txt),'real score %.4f'%real, 'decoded:',decode(groups,K)[:120])
    codes=list(K.keys()); vals=[K[c] for c in codes]
    for seed in (20261112,7):
        R=random.Random(seed); ks=[]; cs=[]
        for _ in range(5000):
            v=vals[:]; R.shuffle(v); ks.append(lp(decode(groups,dict(zip(codes,v)))))
        for _ in range(5000):
            g=groups[:]; R.shuffle(g); cs.append(lp(decode(g,K)))
        rk=1+sum(x>=real for x in ks); rc=1+sum(x>=real for x in cs)
        print(f'seed {seed}: key-shuffle rank {rk}/5001 (best shuffle {max(ks):.4f}); ct-shuffle rank {rc}/5001 (best {max(cs):.4f})')
    