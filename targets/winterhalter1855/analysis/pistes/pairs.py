"""Two-phase pairs, tested with held lines, positive controls and same-size negatives."""
from assess import *
import itertools
ops=['Ashape_Bdot','Bshape_Adot','sum','difference','r_difference']
def joint(a,b,k):
    x,y=shape(a),shape(b);u,v=dot(a),dot(b)
    if k==0:return token(x,v)
    if k==1:return token(y,u)
    if k==2:return token((x+y)%13,(u+v)%3)
    if k==3:return token((x-y)%13,(u-v)%3)
    if k==4:return token((y-x)%13,(v-u)%3)
def invert(c,b,k):
    x=shape(c);u=dot(c);y=shape(b);v=dot(b)
    if k==0:return token(x,v),token(y,u)
    if k==1:return token(y,u),token(x,v)
    return (joint(c,b,[0,0,3,2,4][k]),b)
def pairs(t,phase,k):
    return [[joint(a,b,k) for a,b in zip(r[phase::2],r[phase+1::2])]for r in t]
def task(lang,nn,nr,it):
    rng=random.Random(310);plain=''.join((here.parent/'structure'/(lang+'.answer')).read_text().split())
    ctrl=[];j=0
    for r in P:ctrl.append(plain[j:j+len(r)//2]);j+=len(r)//2
    mapped,key=encipher(ctrl,'mixed',77)
    jobs=[];data={}
    for phase,k in itertools.product(range(2),range(len(ops))):
        witness=[]
        for r in mapped:
            line=flat([invert(c,rng.choice(slots),k) for c in r])
            line.insert(0 if phase else len(line),rng.choice(slots));witness.append(line)
        assert pairs(witness,phase,k)==mapped
        for kind,t in [('ctrl',witness),('photo',P),('wff',W)]+[('mix'+str(i),negative(i))for i in range(nn)]:
            v=pairs(t,phase,k)
            name=str(phase)+'.'+str(k)+'.'+kind
            data[name]=v
            jobs.append(name+' 3329 mixed '+fmt(flat([line+[0] for line in rows(v,train)])))
    r=subprocess.run(['./search','../structure/'+lang+'0',str(nr),str(it)],input='\n'.join(jobs)+'\n',text=True,check=True,capture_output=True)
    stats={}
    for ln in r.stdout.splitlines():
        name,s,run,key=ln.split()
        t=data[name];decoded=[''.join(key[i] for i in v)for v in t];a,b,kind=name.split('.')
        assert abs(language(rows(decoded,train),lang+'0',True)-float(s))<1e-5
        rec=dict(train=float(s),held=language(rows(decoded,test),lang+'0'),known=25-''.join(rows(decoded,test)).count('?'))
        if not kind.startswith('mix'):rec.update(rows=decoded,key=key)
        if kind=='ctrl':rec.update(control=[accuracy(decoded,ctrl,g) for g in [train,test]])
        stats.setdefault(a+'.'+ops[int(b)],{})[kind]=rec
    for branch,x in stats.items():
        rank=lambda k:1+sum(x['mix'+str(i)][k]>=x['photo'][k] for i in range(nn))
        x['rank']=[rank('train'),rank('held')]
    return stats
if __name__=='__main__':
    args=dict(nn=19,nr=80,it=24000)
    with ThreadPoolExecutor(max_workers=3)as pool:
        jobs={lang:pool.submit(task,lang,**args)for lang in languages}
        out={l:t.result()for l,t in jobs.items()}
    for lang in languages:
        for b,x in out[lang].items():
            print(lang,b,x['rank'],x['photo']['known'],[v['correct']for v in x['ctrl']['control']],''.join(x['photo']['rows'][4:5]))
    dump('pairs.json',dict(parameters=args,results=out))
