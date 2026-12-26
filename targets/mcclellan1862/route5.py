"""route.py TXFILE section_index n ROUTE : decode one section of a tx file with an explicit route, e.g. U5,D3,U4,D2,U1
(one blind after every column; braces and # lines dropped). Prints the rows."""
import sys
f,si,n,route=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4].split(',')
t=' '.join(l for l in open(f).read().splitlines() if not l.startswith('#'))
toks=[w for w in t.split() if not (w.startswith('{') and w.endswith('}'))]
secs=[];cur=None
for w in toks:
    if w.startswith('*'): cur=[]; secs.append(cur)
    elif cur is not None: cur.append(w)
body=secs[si]; k=len(route); g=[[None]*k for _ in range(n)]; i=0; bl=[]
for st in route:
    d,c=st[0],int(st[1:])-1; seg=body[i:i+n]; i+=n
    for r,w in zip(range(n) if d=='D' else range(n-1,-1,-1),seg): g[r][c]=w
    if i<len(body): bl.append(body[i]); i+=1
for row in g: print(' '.join(row))
print('blinds',bl,'left',body[i:])
