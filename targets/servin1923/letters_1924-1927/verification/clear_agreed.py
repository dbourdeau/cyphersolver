import sys,re
sys.path.insert(0,__file__.rsplit('/',1)[0])
from common import norm
def rd(p):
    d={};c=None
    for l in open(p,encoding='utf8'):
        l=l.strip(); m=re.match(r'\[([\d.]+)\]$',l)
        if m: c=m.group(1); d[c]=''; continue
        if c and not l.startswith('#'): d[c]+=' '+l
    return d
def words(t):
    t=re.sub(r'\S*\[[^\]]*\]\S*',' ',t); t=re.sub(r'(\w)-\s+(?=[a-zñáéíóú])',r'\1',t)
    return [n for x in re.split(r'[\s\-.,;:=]+',t) for n in [norm(x)] if n]
P,Q=rd(sys.argv[1]),rd(sys.argv[2])
print('# words read alike in both copies (P, Q) of the period notes; made by clear_agreed.py')
for c in P:
    q=words(Q.get(c,'')); print(f'[{c}]'); o=[]
    for w in words(P[c]):
        if w in q: o.append(w); q.remove(w)
    print(' '.join(o))
