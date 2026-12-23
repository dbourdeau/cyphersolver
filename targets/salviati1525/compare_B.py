import sys,re
def rd(f):
    d={}
    for l in open(f,encoding="utf-8").read().split("DOUBTS")[0].splitlines():
        m=re.match(r'(\d\d)\t(.*)',l)
        if m: d[m.group(1)]=[t for t in re.sub(r'\([^)]*\)','',m.group(2)).split()]
    return d
a,b=rd(sys.argv[1]),rd(sys.argv[2])
def lev(x,y):
    p=list(range(len(y)+1))
    for i,u in enumerate(x,1):
        q=[i]
        for j,v in enumerate(y,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(u!=v)))
        p=q
    return p[-1]
ta=tb=e=0
for k in sorted(set(a)|set(b)):
    x,y=a.get(k,[]),b.get(k,[]); d=lev(x,y); e+=d; ta+=len(x); tb+=len(y)
    if d: print(k,d,[ (u,v) for u,v in zip(x,y) if u!=v][:6])
print('tokens A',ta,'B',tb,'edits',e,'accord %.4f'%(1-e/max(ta,tb)))
