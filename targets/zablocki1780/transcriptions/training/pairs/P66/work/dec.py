import sys,itertools,re
k={}
for l in open('<workdir>/zablocki1780/key/key_v6_1.tsv'):
    if l.startswith('#') or l.startswith('code'): continue
    p=l.rstrip('\n').split('\t'); k[p[0]]=(p[1],p[2])
def variants(c):
    m=re.match(r'(\d+)(.*)',c); d,s=m.group(1),m.group(2)
    idx=[i for i,ch in enumerate(d) if ch in '35']
    out=[]
    for combo in itertools.product('35',repeat=len(idx)):
        dd=list(d)
        for i,ch in zip(idx,combo): dd[i]=ch
        v=''.join(dd)
        if v!=d: out.append(v)
    return out
for l in open(sys.argv[1]):
    t=l.split(); o=[]
    for g in t[1:]:
        if g.startswith('['): o.append(g); continue
        c=g.lstrip('-~').rstrip('?+')
        b=re.match(r'\d+',c).group(0)
        if c in k: o.append('%s=%s/%s'%(g,k[c][0],k[c][1]))
        elif b in k: o.append('%s=(%s/%s)'%(g,k[b][0],k[b][1]))
        else:
            alt=[v for v in variants(b) if v in k]
            o.append('%s=??%s'%(g,('{'+','.join('%s:%s'%(v,k[v][0]) for v in alt)+'}') if alt else ''))
    print(t[0],' '.join(o))
