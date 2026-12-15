"""Usage: test.py <transcription.tsv> [n_null=1000] [seed=1716]. Score with key v1 and with shuffled keys."""
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from key_v1 import KEY
from decode import load,dec
from score import score
runs=load(sys.argv[1]); n=int(sys.argv[2]) if len(sys.argv)>2 else 1000; seed=int(sys.argv[3]) if len(sys.argv)>3 else 1716
def sc(key): return score([s for *_,segs in dec(runs,key) for s in segs])
real=sc(KEY); rng=random.Random(seed); nums=sorted(KEY); vals=[KEY[k] for k in nums]; nulls=[]
for i in range(n):
    v=vals[:]; rng.shuffle(v); nulls.append(sc(dict(zip(nums,v)))[0])
nulls.sort()
print('real %.4f (%d/%d)'%real, 'null max %.4f p99.9 %.4f median %.4f'%(nulls[-1],nulls[int(0.999*n)-1],nulls[n//2]))
