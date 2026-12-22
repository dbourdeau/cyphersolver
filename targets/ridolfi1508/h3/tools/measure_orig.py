# measure.py KEY H_chiffre H_glose  -> une mesure (PREREG ridolfi-blois-1508)
import sys, random, difflib, re
def load(p):
    k={}
    for l in open(p,encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        f=l.rstrip('\n').split('\t'); k[f[0]]=f[1].split('|')[0]
    return k
def lines(p):
    out=[]
    for l in open(p,encoding='utf8'):
        l=l.split('#')[0].strip()
        if l: out.append(l.partition(':')[2])
    return out
def dec(toks,k):
    return ''.join(('' if k[t]=='-' else k[t]) if t in k else '?' for t in toks)
def norm(s):
    s=s.lower().replace('‹','').replace('›','')
    s=s.replace('j','i').replace('v','u').replace('y','i').replace('k','c').replace('h','')
    s=re.sub('[^a-z?]','',s)
    return re.sub(r'([b-df-gl-np-tz])\1',r'\1',s)
def acc(a,b):
    m=difflib.SequenceMatcher(None,a,b,autojunk=False)
    return sum(x.size for x in m.get_matching_blocks())/len(b)
k=load(sys.argv[1]); toks=[t for l in lines(sys.argv[2]) for t in l.split()]
ref=norm(' '.join(lines(sys.argv[3])))
d=norm(dec(toks,k))
a=acc(d,ref)
print('decode:',d); print('ref   :',ref); print('accord caracteres = %.3f (%d car. ref)'%(a,len(ref)))
rng=random.Random(11291); keys=list(k); vals=[k[x] for x in keys]; ctl=[]
for i in range(200):
    v=vals[:]; rng.shuffle(v); kk=dict(zip(keys,v)); ctl.append(acc(norm(dec(toks,kk)),ref))
ctl.sort(); print('temoins: max %.3f  moyenne %.3f  p95 %.3f'%(ctl[-1],sum(ctl)/200,ctl[189]))
print('marge = %.3f'%(a-ctl[-1])); print('CRITERE (>=0.85 et >= max+0.30):', a>=0.85 and a>=ctl[-1]+0.30)
