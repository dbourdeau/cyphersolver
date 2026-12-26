"""Mechanical decoding of the frozen copies: decoded/<page>-K0.txt (published key alone) and -K1.txt. [x] = no value."""
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from lib import *
import re as _r
for p,f in [('A01','exploration/A01'),('B01','exploration/B01')]+[(x,'final/'+x) for x in ('A02','A03','A04','A05','B02','C02','C03')]:
    for nm,K in (('K0',K0),('K1',K1)):
        o=[]
        for l in open(H/f'copies/{f}.txt',encoding='utf-8'):
            a,b=l.rstrip('\n').split('\t',1); s=[]
            for part in _r.split(r'(<[^>]*>)',b):
                if part.startswith('<'): s.append(part)
                else: s+=[(dec(t,K) or f'[{t}]') for t in tokens(part) if t is not None]
            o.append(a+'\t'+' '.join(s))
        q=H/f'decoded/{p}-{nm}.txt'; assert not q.exists(); q.write_text('\n'.join(o)+'\n',encoding='utf-8')
