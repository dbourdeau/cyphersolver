import sys,re,difflib,json
# fusion.py A.txt B.txt arbitrage.json page out.txt
# arbitrage.json : {"PAGE": {"Lnn|A|B": "lecture"}, "_dq": {"PAGE": ["290", ...]}}  (_dq = groupes portant la marque " deux traits)
A_,B_,arb,page,out=sys.argv[1:6]; ARB=json.load(open(arb,encoding='utf-8'))
dq=set(ARB.get('_dq',{}).get(page,[]))
def fix(t):
    m=re.match(r'^(\d+)(.*)$',t)
    if m and m.group(1) in dq and m.group(2).startswith(':'): return m.group(1)+'"'
    return t
def lines(p):
    d={}
    for l in open(p,encoding='utf-8'):
        m=re.match(r'^L(\d+)\s+(.*)',l.strip())
        if m: d[int(m.group(1))]=[fix(t) for t in m.group(2).split() if t not in ('--','(',')') and not t.startswith('^[')]
    return d
A,B=lines(A_),lines(B_); res=[]; stats={'sur':0,'arbitre':0,'doute':0}
strip=lambda t:t.rstrip('?')
for k in sorted(set(A)|set(B)):
    a,b=A.get(k,[]),B.get(k,[]); o=[]
    sm=difflib.SequenceMatcher(None,[strip(x) for x in a],[strip(x) for x in b],autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal':
            o+= [strip(x)+('?' if x.endswith('?') and y.endswith('?') else '') for x,y in zip(a[i1:i2],b[j1:j2])]; stats['sur']+=i2-i1  # v2 (lot 3) : '?' conservé si A ET B doutent
        else:
            key='L%02d|%s|%s'%(k,' '.join(a[i1:i2]),' '.join(b[j1:j2]))
            v=ARB.get(page,{}).get(key)
            if v is None:
                v=' '.join(strip(x)+'?' for x in a[i1:i2]); stats['doute']+=max(i2-i1,j2-j1)
            else: stats['arbitre']+=len(v.split())
            if v: o+=v.split()
            print('  ',page,key,'->',v)
    res.append('L%02d %s'%(k,' '.join(o)))
open(out,'w',encoding='utf-8').write('# %s fusion A/B (REGLE-ARBITRAGE.md) %s\n'%(page,json.dumps(stats))+'\n'.join(res)+'\n')
print(page,stats)
