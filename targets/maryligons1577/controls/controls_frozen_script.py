import sys,json,math,random,re,collections;sys.path.insert(0,'out/MQS_04/partB')
from align import cipher
import numpy as np
D='out/MQS_04/partB/key/'
J=json.load(open(D+'KEY_FROM_DECIPHERMENT_v1.0_INTERNAL.json'));H=json.load(open(D+'KEY_FIRST_HALF_v1.0_INTERNAL.json'))
ci=cipher();s=[x[1] for x in ci];a,b=J['omitted']
print('OMITTED STRETCH, frozen key, one pass ("." = null, "?" = sign never aligned)')
print(' '.join(f'{t}={J["key"].get(t,"?") or "."}' for t in s[a:b]))
print(''.join((J["key"].get(t,"?") or ".") for t in s[a:b]))
# language model: independent English text (Thorpe calendar OCR, modern editorial English), a-z, i/j u/v merged
t=re.sub('[^a-z]','',open('dl_pahv/thorpe/cu31924091754360.txt',errors='ignore').read().lower().replace('j','i').replace('v','u'))[:1500000]
x=np.frombuffer(t.encode(),dtype=np.uint8).astype(int)-97
def cnt(n):
    v=np.zeros(len(x)-n+1,int)
    for k in range(n): v=v*26+x[k:len(x)-n+1+k]
    return np.bincount(v,minlength=26**n).astype(float)
u,bg,tr=cnt(1),cnt(2),cnt(3);U=(u+1)/(u.sum()+26)
B=(bg.reshape(26,26)+5*U)/(bg.reshape(26,26).sum(1,keepdims=True)+5)
T=np.log((tr.reshape(26,26,26)+5*B)/(tr.reshape(26,26,26).sum(2,keepdims=True)+5))
def score(d):
    v=np.array([ord(c)-97 for c in d]);return T[v[:-2],v[1:-1],v[2:]].mean()
def test(name,seq,key):
    unk=sum(z not in key for z in seq);dec=lambda k:''.join(k.get(z,'') for z in seq)
    real=score(dec(key));let=[k for k in key if len(key[k])==1]
    print(f'\n{name}: signs {len(seq)}, no value in key {unk}, real score {real:.4f}')
    for sd in(20261112,7):
        r=random.Random(sd);best=-9;ge=0
        for _ in range(5000):
            v=[key[k] for k in let];r.shuffle(v);k2=dict(key);k2.update(zip(let,v));z=score(dec(k2));best=max(best,z);ge+=z>=real
        print(f'  seed {sd}: best of 5000 {best:.4f}; at or above real {ge}')
    return dec(key)
d=test('Omitted stretch, full key',s[a:b],J['key'])
sp=H['split'];print('\n',test('Lines 15-28 with lines 1-14 key',s[sp:],H['key']))
