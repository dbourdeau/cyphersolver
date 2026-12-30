"""eBL dump: fragments with lines made mostly of bare numbers next to lines of ordinary Akkadian (number cipher candidates)."""
import json,re,sys
d=json.load(open(sys.argv[1],encoding='utf8'))
num=re.compile(r'^\d+([.:]\d+)*$'); rows=[]
for f in d:
    n=[];t=0
    for l in (f.get('atf') or '').split('\n'):
        m=re.match(r"^[a-zA-Z+]*\d+['’]?[a-z]?(?:-\d+'?)?\. (.*)",l)
        if not m: continue
        w=[re.sub(r'[\[\]#?!*°\\<>()]','',re.sub(r'\([^)]*\)','',x)) for x in m.group(1).split()]
        w=[x for x in w if x and x not in('...','x','X','|',':','$')]
        t+=1; best=cur=0
        for x in w:
            cur=cur+1 if num.match(x) else 0; best=max(best,cur)
        if best>=3: n.append((best,m.group(1)[:120]))
    if n: rows.append((len(n),t,f['_id'],[g.get('category') for g in f.get('genres',[])][:2],(f.get('description') or '')[:90].replace('\n',' '),sorted(n,reverse=True)[:2]))
rows.sort(reverse=True); print(len(rows))
for r in rows: print(r)
