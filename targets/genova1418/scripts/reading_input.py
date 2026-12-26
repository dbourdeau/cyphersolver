"""Input for the readers of the sense: K1 decoding with the slip on `5;` repaired (published value 5_m = im) and 5 = j before e and a (published: 5. = jo, 56 = ju). Not measured."""
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from lib import *
def d(t):
    m=re.match(r"^5;([:',^]*)$",t)
    if m: return 'im'+''.join(K1['s'][c] for c in m[1])
    m=re.match(r"^5([e|])([:',^]*)$",t)
    if m: return 'j'+K1['m'][m[1]]+''.join(K1['s'][c] for c in m[2])
    return dec(t,K1) or f'[{t}]'
N=0
for p,f in [('9-1','exploration/A01'),('9-2','final/A02'),('9-3','final/A03'),('9-4','final/A04'),('9-5','final/A05'),('10-1','exploration/B01'),('10-2','final/B02'),('14-2','final/C02'),('14-3','final/C03')]:
    o=[]
    for l in open(H/f'copies/{f}.txt',encoding='utf-8'):
        a,b=l.rstrip('\n').split('\t',1); s=[]
        for part in re.split(r'(<[^>]*>)',b):
            if part.startswith('<'): s.append(part)
            else: s+=[d(t) for t in tokens(part) if t is not None]
        o.append(a+'\t'+' '.join(s)+'\n'+a+'s\t'+b)
    q=H/f'reading/input/{p}.txt'; assert not q.exists(); q.write_text('\n'.join(o)+'\n',encoding='utf-8')
