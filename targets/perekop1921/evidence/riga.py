"""CAW I.301.8.663/1 p21. Generate exact-length controls, then replay every winning grid."""
from model import *
import random,sys,json
F = W.parent / 'telegrams/6784/first'
def dec(t,k):
    a=['?']*len(t);x=0
    for i in k:
        n=len(a[i::len(k)]);a[i::len(k)]=t[x:x+n];x+=n
    return ''.join(a)
def enc(t,k):return ''.join(t[i::len(k)] for i in k)
def cases(test):
    a = scan((F / 'catalogue_copy.txt').read_text(encoding='utf-8'))
    b = scan((F / 'working_copy.txt').read_text(encoding='utf-8'))
    assert len(a) == len(b) == 558
    rng=random.Random(6784);hide=set(rng.sample(range(558),84))
    sets={'sol':(a,None),'scan':(b,None),'masked':(''.join('?' if j in hide else x for j,x in enumerate(b)),None)}
    for i in range(8):
        sets[f'shuffle{i}']=(''.join(rng.sample(b,len(b))),None)
    for i,w in enumerate([25,26,31]):
        txt=test[i*850:i*850+558]
        k=rng.sample(range(w),w)
        wire=enc(txt,k)
        sets[f'plant{w}']=(wire,k)
        flip=set(rng.sample(range(558),56))
        sets[f'noisy{w}']=(''.join(rng.choice(AL.replace(x,'')) if j in flip else x for j,x in enumerate(wire)),k)
    return sets
if __name__=='__main__':
    dest=Path(sys.argv[2])
    if sys.argv[1]=='prepare':
        dest.mkdir(exist_ok=True)
        test,h=prepare(dest)
        for name,(wire,_) in cases(test).items():(dest/(name+'.in')).write_bytes(encode(wire))
        print(h)
