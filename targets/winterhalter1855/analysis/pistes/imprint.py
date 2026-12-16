"""Print-related keyed alphabets. Fit seven lines only. Mark all unused cells as '#'."""
from assess import *
import os
from itertools import permutations
def grids():
    # Keep the same grid generator as the prior geometric tests.
    old=Path.cwd()
    try:
        os.chdir(here.parent/'structure');sys.path.insert(0,str(Path.cwd()))
        from grids import keylist
        return sorted(set(map(tuple,keylist())))
    finally:os.chdir(old)
words=['eichens','heichens','graveparheichens','goupil','goupiletcie','goupilcie','goupilparis','goupillondres',
    'florindeeichens','eichensflorinde','florindaeichens','florindegoupil','goupilflorinde','florindagoupil',
    'winterhaltereichens','winterhalterheichens','winterhaltergoupil','winterhalterflorindeeichens','eichensgoupil',
    'peintparfswinterhalter','paris','londres','london','newyork','parislondres','parislondon','adolphegoupil']
def alphabets():
    d={}
    for word in words:
        for rev in [False,True]:
            a=list(dict.fromkeys(word+(ABC[::-1] if rev else ABC)))
            v=[ABC.index(ch)+1 for ch in a]
            d.setdefault(tuple(v),[word,rev,False])
            d.setdefault(tuple(v.index(x)+1 for x in range(1,27)),[word,rev,True])
    return d
def go(lang,G,A,pre):
    n=languages.index(lang)
    active=dict(zip(G[1508+n*2099],list(A)[18*n+2]))
    coding={ABC[j-1]:i for i,j in active.items()}
    specials=sorted(set(slots)-set(active))
    control=synthetic(lang,'mixed')
    enc=[[coding[ch] if ch in coding else specials[ord(ch)%13] for ch in r]for r in control]
    z={'ctrl':enc,'photo':P,'wff':W}
    z.update({'mix'+str(i):negative(i)for i in range(9)})
    tests={n+str(v):[r[::-1]if v else r for r in t] for n,t in z.items() for v in [0,1]}
    lines=[name+' '+fmt(flat([r+[0]for r in rows(t,train)])) for name,t in tests.items()]
    r=subprocess.run(['./imprint','../structure/'+lang+'0.ng'],text=True,capture_output=True,check=True,input=pre+'\n'.join(lines)+'\n')
    results={}
    for line in r.stdout.splitlines():
        name,score,g,k=line.split();grid=G[int(g)];a=list(A)[int(k)]
        key=dict(zip(grid,[ABC[x-1]for x in a]))
        v=[''.join(key.get(x,'#')for x in q)for q in tests[name]]
        sc=language(rows(v,train),lang+'0')
        assert abs(sc-float(score)/205)<1e-5
        rec=dict(score=sc,grid=grid,alphabet=A[a],held=language(rows(v,test),lang+'0'),rows=v)
        if name=='ctrl0':rec['known']=[accuracy(v,control,g)for g in [train,test]]
        results[name]=rec
    # Select the direction by training, including for every control.
    choose={n:max((n+str(k)for k in (0,1)),key=lambda a:results[a]['score']) for n in z}
    ranks={k:1+sum(results[choose['mix'+str(i)]][k]>=results[choose['photo']][k]for i in range(9))for k in ('score','held')}
    print(lang,ranks,choose['photo'],results['ctrl0']['known'],results[choose['photo']]['rows'],flush=True)
    return dict(results=results,best=choose,ranks=ranks)
if __name__=='__main__':
    gg,aa=grids(),alphabets()
    print(len(gg),len(aa),len(gg)*len(aa))
    pre=f'{len(gg)} {len(aa)}\n'+''.join(fmt(x)+'\n'for x in gg+list(aa))
    with ThreadPoolExecutor(max_workers=3)as pool:
        tasks={l:pool.submit(go,l,gg,aa,pre) for l in languages}
        out={l:t.result()for l,t in tasks.items()}
    dump('imprint.json',dict(grids=len(gg),alphabets=len(aa),words=words,outputs=out))
