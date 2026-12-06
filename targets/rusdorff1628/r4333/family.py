import re,sys,itertools
import pathlib
REPO=str(pathlib.Path(__file__).resolve().parents[3])   # the repository root
sys.path.insert(0,REPO)
from lang import lm
M=lm.load('de-1640s',order=4,spaces=False)
order=[]
for l in open(REPO+'/targets/pawel1624/key.tsv',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if p[0].isdigit() and (not order or order[-1]!=p[1]): order.append(p[1])
print('pawel order:',' '.join(order))
nums=[]
for l in open('transcription.txt',encoding='utf8'):
    if l.startswith('#'): continue
    l=re.sub(r'^\d+\s','',l); l=re.sub(r'\[[^\]]*\]',' ',l); nums+=[int(x) for x in re.findall(r'\d+',l)]
nums=[n for n in nums if n<=110]
A24='abcdefghiklmnopqrstuwxyz'
inter=''.join(A24[c+6*r] for c in range(6) for r in range(4))   # a g n t b h o u ...
orders={'plain':A24,'inter4x6':inter,'pawel':''.join(x[0] for x in order),'rev':A24[::-1],'inter_rev':inter[::-1],
        'inter6x4':''.join(A24[c+4*r] for c in range(4) for r in range(6))}
res=[]
for name,o in orders.items():
    L=len(o)
    for b in (1,2,3,4,5):
        for org in range(-6,45):
            # (a) one run of blocks, rest null; (b) periodic rows
            for mode in ('run','periodic'):
                dec=[]
                for n in nums:
                    k=(n-org)//b
                    if mode=='run':
                        if 0<=k<L and n>=org: dec.append(o[k])
                    else:
                        if n>=org: dec.append(o[k%L])
                d=''.join(dec)
                if len(d)<0.55*len(nums): continue
                res.append((M.per_char(d),name,b,org,mode,len(d),d[:60]))
res.sort(reverse=True)
for r in res[:15]: print(f'{r[0]:.2f} {r[1]:9s} block {r[2]} origin {r[3]:3d} {r[4]:8s} n={r[5]} {r[6]}')
