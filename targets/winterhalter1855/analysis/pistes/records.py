"""Constraints on the entire class of single numeric fields in a list.
A digit symbol cannot reappear in a letter position, anywhere in the sample.
No date value and no lexicon required for this necessary condition.
"""
from assess import *
import re
def bits(v):return sum(1<<int(c) for c in set(v))
def windows(r,lengths,limit=10):
    for k in lengths:
        for j in range(len(r)-k+1):
            dig=bits(r[j:j+k]);alpha=bits(r[:j]+r[j+k:])
            if not dig&alpha and dig.bit_count()<=limit:yield j,k,dig,alpha
def fits(t,lengths,limit=10):
    cand=[list(windows(r,lengths,limit)) for r in t]
    order=sorted(range(len(t)),key=lambda i:len(cand[i]))
    matches=[None]*len(t)
    def search(j,d,a):
        if j==len(t):
            yield d,a,matches.copy()
            return
        i=order[j]
        for pos,k,x,y in cand[i]:
            if (x&a) or (y&d) or (d|x).bit_count()>limit:continue
            matches[i]=(pos,k)
            yield from search(j+1,d|x,a|y)
    yield from search(0,0,0)
def check(t,allowed,limit=10):
    left,right=rows(t,train),rows(t,test);choices=[list(windows(r,allowed,limit)) for r in right]
    total=both=either=0;single=[0,0];ex=[]
    for d,a,matches in fits(left,allowed,limit):
        total+=1
        score=[[q for q in c if not(q[2]&a or d&q[3]) and (d|q[2]).bit_count()<=limit]for c in choices]
        for j in range(2):single[j]+=int(bool(score[j]))
        if any(score):either+=1
        for p,q in itertools.product(*score):
            if (p[2]&q[3]) or (q[2]&p[3]) or (p[2]|q[2]|d).bit_count()>limit:continue
            both+=1
            if len(ex)<5:ex.append(dict(train=matches,challenge=[p[:2],q[:2]],symbols=[j for j in range(1,55) if (1<<j)&(d|p[2]|q[2])]))
    return dict(train=total,feasible_by_line=single,extend_one=either,complete=both,examples=ex)
def lists(lang,seed):
    # Invented records. No inference about the people in the image.
    first,last,city={
       'fr':('anne claire alice louise marie jean paul joseph charles rose anne elise henri lucie etienne gerard marguerite alexandra','martin dupont legrand petit robert lefebvre dupuis valette bonnard perrin leroy bernard laurent leclerc beaufort chevalier deschamps','paris tours reims dijon lille nantes toulouse lyon pau grenoble bordeaux besancon avignon nice poitiers strasbourg valenciennes'),
       'en':('mary jane sarah anna james tom charles helen joseph richard alice ann arthur henry william elizabeth frederick','brown smith johnson clark martin wilson jones williams young parker lewis king hill taylor baker fisher richardson','london york bath leeds oxford bristol norwich manchester brighton sheffield lincoln boston hull dublin'),
       'de':('anna emma johann fritz ida karl friedrich august paul ernst clara wilhelm heinrich felix josef ludwig margarethe','meier bauer schmidt schulz weber schneider hoffmann koch richter klein wolf wagner becker schmitt krause neumann zimmermann','bonn berlin frankfurt koeln muenchen bremen stuttgart hamburg leipzig essen kiel dresden wien ulm potsdam')
    }[lang]
    rng=random.Random(seed)
    options=list(itertools.product(first.split(),last.split(),city.split()))
    v=[]
    for j,r in enumerate(P):
        x,y,z=rng.choice([(a,b,c)for a,b,c in options if len(a+b+c)==len(r)-6])
        date=f'{rng.randint(1,28):02d}{rng.randint(1,12):02d}{rng.randint(0,99):02d}'
        v.append(x+y+date+z)
    return v
def witness(lang):
    data={};jobs=[]
    for i in range(10):
        s=lists(lang,391+i)
        t,key=encipher(s,'mixed',783+i)
        assert [len(r) for r in t]==[len(r)for r in P]
        inv={v:k for k,v in key.items()}
        assert [[key[inv[v]] for v in r]for r in t]==t
        expected=[re.search('[0-9]',z).start()for z in s]
        assert any([j for j,k in sol]==expected for d,a,sol in fits(t,[6]))
        data[str(i)]=dict(t=t,s=s,key=key,expected=expected)
        jobs.append(f'{i} 7927 mixed '+fmt(flat([r+[0] for r in rows(t,train)])))
    fit=subprocess.run(['./search','../structure/'+lang+'0','18','18000'],input='\n'.join(jobs)+'\n',text=True,check=True,capture_output=True)
    for ln in fit.stdout.splitlines():
        ident,score,r,key=ln.split();ex=data[ident];x=[''.join(key[i] for i in row)for row in ex['t']]
        a=[re.sub('[0-9]','#',row) for row in ex['s']]
        assert abs(language(rows(x,train),lang+'0',True)-float(score))<1e-5
        ex.update(predictions=x,score=float(score),accuracy=[accuracy(x,a,g) for g in [train,test]],roundtrip=True)
    return data
if __name__=='__main__':
    all_sol={}
    for name,t,_ in variants():
        if name[1]=='1':continue # only changes a marginal group
        d={str(k):check(t,[k]) for k in range(1,9)}
        for a,b in [(4,8),(2,8),(1,8)]:d[f'{a}-{b}']=check(t,range(a,b+1))
        d['4-8 symbols13']=check(t,range(4,9),13)
        all_sol[name]=d
        if name=='0000':
            for k,v in d.items():print(k, v['train'],v['feasible_by_line'],v['complete'],v['examples'][:1],flush=True)
    dump('records.json',all_sol)
    c={l:witness(l) for l in languages}
    for l,a in c.items():print(l, [v['accuracy'][1]['letters'] for v in a.values()])
    dump('witness.json',c)
