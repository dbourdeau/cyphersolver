import scan,bisect
from scan import *
def leaves(i):
    t=get(i,'_hocr_searchtext.txt.gz').decode('utf8','replace');ix=json.loads(get(i,'_hocr_pageindex.json.gz'))
    out=[]
    for a,b,*_ in ix:
        tx=t[a:b].replace('ſ','s')
        tx=re.sub(r"(?<=[A-Za-z])['’/´`](?=[A-Za-z])",'',tx)
        toks=[(m.group(1),m.start()) for m in re.finditer(r"([A-Za-z]{2,})(?=[-,.;:\s])",tx)]
        ls={m.end() for m in re.finditer(r'(?:^|\n)\W{0,2}(?:To |to )?',tx)}
        c=[w.lower() for w,s in toks if w[0].isupper() or s in ls]
        if len(c)<20: out.append([]);continue
        m=Counter(x[0] for x in c).most_common(1)[0][0]
        c=[x for x in c if x[0]==m]
        # longest nondecreasing subsequence (first 4 letters)
        key=[x[:4] for x in c];tails=[];ti=[];pr=[-1]*len(c)
        for j,x in enumerate(key):
            q=bisect.bisect_right(tails,x)
            if q==len(tails):tails.append(x);ti.append(j)
            else:tails[q]=x;ti[q]=j
            pr[j]=ti[q-1] if q else -1
        j=ti[-1] if ti else -1;h=[]
        while j>=0:h.append(c[j]);j=pr[j]
        out.append(h[::-1])
    return out
scan.leaves=leaves
if __name__=='__main__':
    D=json.load(open('dl2.json'))
    ids=[x['identifier'] for x in D if 520<=int(x.get('imagecount')or 0)<=1000 and not re.search('greek|biogr|geogr|music|chem|medic|law|bible|garden|histor|physic|poet',str(x.get('title')),re.I)]
    print(len(ids),flush=True)
    R=[]
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(run,ids): R.append(r);open('scan2.out','a').write(repr(r)+'\n')
    for r in sorted(R,key=lambda r:-r[0])[:40]: print(r)
    print(Counter(r[3] for r in R if r[0]<=0).most_common(8))
