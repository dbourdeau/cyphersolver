import json,numpy as np,collections
z=np.load('scores.npz');ms=json.load(open('full/ms.json',encoding='utf8'));g=z['gen'];cp=z['cp'];cv=z['cv'];best=z['best'];frac=z['frac']
R=-3.08   # readability floor: ~20th percentile of well-copied text
u=(best<=2)&(frac<.12);ok=u&(g>R)
print('blocks',len(g),'unique',u.sum(),'unique+readable',ok.sum(),'readable overall',(g>R).sum())
runs=[]
for i,x in enumerate(ms):
    a,b=x['w0'],x['w0']+x['nw'];r=ok[a:b];j=0;n=b-a
    while j<n:
        if not r[j]:j+=1;continue
        k=j;miss=0;e=j
        while k<n and miss<=1:
            if r[k]:miss=0;e=k
            elif u[a+k]:miss+=0.5
            else:miss+=1
            k+=1
        s=slice(a+j,a+e+1)
        if e-j+1>=3:runs.append(dict(i=i,ms=x['ms'],nb=x['nb'],na=x['na'],pages=x['pages'],start=j,len=e-j+1,of=n,gen=float(np.median(g[s])),style=float(np.median(cp[s]-g[s])),verse=float(np.median(cv[s]-g[s])),known=float((best[a:b]>=5).mean()),frac=float(frac[s].mean()),lang=x['lang']))
        j=e+1
json.dump(runs,open('runs.json','w',encoding='utf8'),ensure_ascii=False)
print('runs',len(runs),'in mss',len({r['i'] for r in runs}))
isl=[r for r in runs if r['known']>.5];print('islands in mostly-known books',len(isl))
def show(v,t,n=30):
    print('\n##',t)
    for r in v[:n]:print(f"{r['style']:.3f} v{r['verse']:.3f} g{r['gen']:.2f} len{r['len']:3d}/{r['of']:4d}@{r['start']:4d} known{r['known']:.2f} f{r['frac']:.3f} {r['nb']} {r['ms'].replace('Bibliothèque nationale de France, Département des manuscrits','BnF')[-60:]}")
early=lambda r:str(r['nb'] or 9999)[:4].isdigit() and int(str(r['nb'] or 9999)[:4])<1200
show(sorted([r for r in runs if early(r)],key=lambda r:-r['style']),'classical style, before 1200',30)
show(sorted([r for r in isl if not early(r)],key=lambda r:-r['style']),'classical style islands, 1200+',25)
show(sorted([r for r in runs if early(r) and r['verse']>r['style']],key=lambda r:-r['verse']),'verse-like, before 1200',15)
