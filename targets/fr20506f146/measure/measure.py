"""Single measurement of the frozen key on lines 27-36. usage: measure.py FOLDER_WITH_lm_en.bin (built by mklm.py)"""
import sys,random,numpy as np,os
AL='abcdefghiklmnopqrstuxyzw';N=24
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lp=np.fromfile(sys.argv[1]+'/lm_en.bin','f4').reshape((N,)*4)
K={r.split('\t')[0]:r.split('\t')[1] for r in open(H+'/key.tsv').read().split('\n')[1:] if r}
T=[('d' if x=='d2' else x) for l in open(H+'/transcription.txt') if int(l.split()[0])>=27 for x in l.split()[1:]]
def sc(k):
    b=np.array([AL.index(k[x]) for x in T if k[x]]);return lp[b[:-3],b[1:-2],b[2:-1],b[3:]].mean()
s=sc(K);ks=[x for x in K if K[x]];rng=random.Random(20506);c=[]
for _ in range(200):
    v=[K[x] for x in ks];rng.shuffle(v);q=dict(K);q.update(zip(ks,v));c.append(sc(q))
c=np.array(c);print(f'signs {len(T)}  key {s:.3f}  controls mean {c.mean():.3f} max {c.max():.3f} sd {c.std():.3f} z {(s-c.mean())/c.std():.1f} beaten {(s>c).sum()}/200')
