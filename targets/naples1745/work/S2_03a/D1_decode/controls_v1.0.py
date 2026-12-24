# S2-03a controls v1.0 (copy of S2-02 controls_v1.0.py; one change: a record's page sections are joined into one record before scoring; output file name from argv[3]). Metric: mean log-prob per character of the decoded cipher words under the shared Italian model it-cinquecento (order 5, u/v folded).
# (a) 5,000 key shuffles at seeds 20261112 and 7: key values permuted among the key's groups (2-digit among 2-digit, 4-digit among 4-digit).
# (b) 2,000 ciphertext shuffles (seed 20261112): the letter's groups permuted across positions, word lengths kept, decoded with the true key.
from pathlib import Path
_HERE = Path(__file__).resolve().parent
import sys,random,importlib.util,json
sys.path.insert(0,str(_HERE.parents[4]))
from lang import lm
spec=importlib.util.spec_from_file_location('d','decode_v1.0.py'); d=importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
key=d.key; m=lm.load('it-cinquecento')
def text(ws,k):
    out=[]
    for w in ws:
        out.append(''.join((k.get(c) or '') for c in w))
    return ' '.join(x.lower() for x in out if x)
def score(ws,k): 
    t=lm.norm(text(ws,k),'early'); return m.per_char(t) if len(t)>3 else -9
def shuffled_key(rng):
    k2=[c for c in key if len(c)==2]; k4=[c for c in key if len(c)==4]
    v2=[key[c] for c in k2]; v4=[key[c] for c in k4]; rng.shuffle(v2); rng.shuffle(v4)
    k=dict(zip(k2,v2)); k.update(zip(k4,v4)); return k
res={};J={}
for h,u in d.parse(sys.argv[2]):
    J.setdefault(h[1:].split()[0],[]).extend([[c[1] for c in x[1]] for x in d.words(u) if x[0]=='w'])
for rec,ws in J.items():
    true=score(ws,key); out={'true':round(true,4),'units':sum(len(w) for w in ws)}
    for seed in (20261112,7):
        rng=random.Random(seed); sc=[score(ws,shuffled_key(rng)) for _ in range(5000)]
        out['key_shuffle_seed_%d'%seed]={'n':5000,'max':round(max(sc),4),'mean':round(sum(sc)/len(sc),4),'n_ge_true':sum(1 for s in sc if s>=true),'rank_of_true':1+sum(1 for s in sc if s>true)}
    rng=random.Random(20261112); flat=[c for w in ws for c in w]; sc=[]
    for _ in range(2000):
        f=flat[:]; rng.shuffle(f); it=iter(f); w2=[[next(it) for _ in w] for w in ws]; sc.append(score(w2,key))
    out['ct_shuffle']={'n':2000,'max':round(max(sc),4),'mean':round(sum(sc)/len(sc),4),'n_ge_true':sum(1 for s in sc if s>=true),'rank_of_true':1+sum(1 for s in sc if s>true)}
    res[rec]=out; print(rec,json.dumps(out))
json.dump(res,open(sys.argv[3] if len(sys.argv)>3 else 'controls_v1.0.json','w'),indent=1)
