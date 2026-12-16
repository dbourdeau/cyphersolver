"""Cross-check each fitted substitution on seven leave-one-out refits.
Never send either challenge row to the optimiser. The full-detail output contains
tentative values only. Reversibility does not establish a linguistic reading.
"""
from assess import *
def loo(lang):
    model=lang+'0';jobs=[];origfit=json.loads(Path('blind.raw.json').read_text())
    source={}
    for mode in trials:
        for kind,t in [('photo',P),('ctrl',examples(lang,mode)[0][1])]:
            group=mode+'.'+kind
            source[group]=(mode,t,origfit[model+'.'+mode]['photo' if kind=='photo' else 'prose']['key'])
            for drop in train:
                y=flat([a+[0] for i in train if i!=drop for a in cut(t[i],mode)])
                jobs.append(f'{group}.{drop} 7927 {setting(mode)} '+fmt(y))
    r=subprocess.run(['./search','../structure/'+model,'18','18000'],input='\n'.join(jobs)+'\n',text=True,check=True,capture_output=True)
    records={b:{} for b in source}
    for l in r.stdout.splitlines():
        ident,score,r,key=l.split()
        group,d=ident.rsplit('.',1)
        records[group][int(d)+1]=key
    summary={}
    for group,(mode,t,key) in source.items():
        keys=records[group];assert len(keys)==7
        known=[i for i in range(len(key)) if key[i].isalpha()]
        fixed=[i for i in known if all(k[i]==key[i]for k in keys.values())]
        count=Counter(key)
        inv={c:i for i,c in enumerate(key)if c.isalpha() and count[c]==1}
        roundtrip=[]
        for i,z in enumerate(t+M if group.endswith('photo') else t):
            kept=[v for v in flat(cut(z,mode))] if i<9 else z
            pred=''.join(key[v]for v in kept)
            back=[inv.get(c) for c in pred]
            assert all(a==b for a,b in zip(kept,back) if b is not None)
            roundtrip.append(dict(positions=len(kept),invertible=sum(v is not None for v in back),
                 stable=sum(v in fixed for v in kept)))
        summary[group]=dict(known=known,fixed=fixed,refit=keys,roundtrip=roundtrip)
    return summary
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=3)as pool:
        q={l:pool.submit(loo,l)for l in languages};z={l:t.result()for l,t in q.items()}
    for lang in languages:
        for mode in trials:
            r=z[lang][mode+'.photo'];s=z[lang][mode+'.ctrl']
            print(lang,mode,len(r['known']),len(r['fixed']),r['fixed'],'vs',len(s['fixed']))
    dump('stability.json',z)
