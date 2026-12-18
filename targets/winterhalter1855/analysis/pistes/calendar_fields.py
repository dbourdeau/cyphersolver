"""Bounds on common decimal fields. Assumes fixed positions and one symbol per digit."""
from data import *
from math import factorial
days=[0,31,29,31,30,31,30,31,31,30,31,30,31]
def project(t,point,n):
    if point=='start':p=[0]*len(t)
    if point=='end':p=list(map(len,t))
    if point=='anchor':p=anchors(t)
    for k in range(-min(p),min(len(r)-i for r,i in zip(t,p))-n+1):
        yield k,[r[i+k:i+k+n]for r,i in zip(t,p)]
def valid(z,kind):
    d,m=(z[:2],z[2:]) if kind=='dm' else (z[2:],z[:2])
    if not (1<=m[0]*10+m[1]<=12):return False
    return 1<=d[0]*10+d[1]<=days[m[0]*10+m[1]]
def mappings(rs,kind):
    # For each of the 366 allowed day/month strings, extend a partial bijection, no leap-year restriction.
    codes=[v for v in itertools.product(range(10),repeat=4) if valid(v,kind)]
    rows=sorted(rs,key=lambda r:len(set(r)))
    def search(i,key,rev):
        if i==len(rows):yield key;return
        r=rows[i]
        if all(x in key for x in r):
            if valid([key[x] for x in r],kind):yield from search(i+1,key,rev)
            return
        for v in codes:
            u=dict(key);d=dict(rev)
            for x,y in zip(r,v):
                if u.setdefault(x,y)!=y or d.setdefault(y,x)!=x:break
            else:yield from search(i+1,u,d)
    yield from search(0,{}, {})
def calendar(t):
    d={}
    for point in ['start','end','anchor']:
        d[point]={}
        for size in (3,4,6,8):
            c=list(project(t,point,size))
            item=dict(windows=len(c),min_symbols=min(len(set(flat(rs)))for k,rs in c))
            if size==4:
                item['fits']=[]
                for k,rs in c:
                    if len(set(flat(rs)))>10: continue
                    for direct in (True,False):
                        for kind in ('dm','md'):
                            v=list(mappings(rs if direct else [r[::-1]for r in rs],kind))
                            if v:item['fits'].append(dict(offset=k,forward=direct,kind=kind,count=len(v)))
            if size==8:
                # A position-independent separator symbol, repeated between day, month and two-digit year.
                item['with_breaks']=[k for k,rs in c if len(set(r[2]for r in rs)|set(r[5]for r in rs))==1 and
                    len(set(x for r in rs for x in r))<=11]
            d[point][size]=item
    return d
def headers():
    a=rows(P,train)
    cap=[(i+1,fmt(t[:4])) for i,t in enumerate(P)]
    return dict(prefixes=cap,first_unique=len(set(t[0]for t in P)),margin_distinct=len(set(flat(M))),
       count_before=[len(set(flat([v[j-n:j] for v,j in zip(a,anchors(a))]))) for n in (1,2,3,4,5,6)])
def validate():
    t=[[20+int(x)for x in r]for r in ['1203','3112','2802','0101','2911','2310','1605']]
    assert any(all(key[x]==x-20 for x in key)for key in mappings(t,'dm'))
    assert not list(mappings([[21]*4,[22]*4,[23]*4],'dm'))
    assert not valid((3,1,0,2),'dm') and valid((2,9,0,2),'dm')
if __name__=='__main__':
    validate();out=dict(header=headers(),fit=calendar(rows(P,train)),fit_alt=calendar(rows(W,train)))
    print(out['header'],out['fit'])
    dump('calendar.json',out)
