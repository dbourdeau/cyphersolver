import re,sys,collections
pats=sys.argv[1].split('|'); files=sys.argv[2:]
for f in files:
    t=open(f,encoding='utf-8',errors='ignore').read().lower()
    t=re.sub('[^a-z]','',t.replace('j','i').replace('v','u'))
    for p in pats:
        seen=set();parts=[]
        for c in p:
            if c.islower(): parts.append(c)
            elif c in seen: parts.append('(?P=g%s)'%c)
            else:
                others=''.join('(?!(?P=g%s))'%o for o in seen)
                seen.add(c); parts.append(others+'(?P<g%s>[a-z])'%c)
        rx=re.compile('(?=('+''.join(parts)+'))')
        C=collections.Counter(m.group(1) for m in rx.finditer(t))
        print(f.split('/')[-1],p,sum(C.values()),C.most_common(12))
