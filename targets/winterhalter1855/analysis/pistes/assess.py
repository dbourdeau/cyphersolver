"""Separate reading of frozen keys. Unseen values are shown as '?' and not scored as hits."""
from solver import *
from functools import lru_cache
import math
@lru_cache(None)
def tables(lang):
    path=here.parent/'structure'/lang
    return np.fromfile(str(path)+'.ng',np.float32).reshape([29]*4),np.r_[0,np.fromfile(str(path)+'.one',np.float32)]
def decode(line,mode,key):
    return [''.join(key[i] for i in v) for v in cut(line,mode)]
def language(rows,model,penalty=False):
    a,f=tables(model)
    raw=''.join(rows);v=0;cnt=0
    for row in rows:
        ctx=[0]*3
        for c in row:
            if c=='?':
                ctx=[0]*3
                continue
            t=27 if c=='#' else 28 if c=='_' else ord(c)-96
            v+=float(a[tuple(ctx+[t])]);cnt+=1
            ctx=ctx[1:]+[t]
    if penalty:
        for c,num in Counter(raw).items():
            if c=='#':v-=.027*max(0,num-cnt*.32)**2
            elif c=='_':v-=.032*max(0,num-cnt*.15)**2
            elif c!='?':v-=.54*num*math.log(num/(cnt*.78*f[ord(c)-96]))
    return v/max(1,cnt)
def accuracy(vals,ans,idx):
    a=''.join(rows(vals,idx));b=''.join(rows(ans,idx));assert len(a)==len(b)
    return dict(correct=sum(x==y for x,y in zip(a,b)),total=len(b),known=len(a)-a.count('?'),
        letters=sum(x==y and y.isalpha()for x,y in zip(a,b)),target=sum(y.isalpha()for y in b))
def main(label):
    summary=json.loads(Path(label+'.experiment.json').read_text())
    lines=Path(label+'.fits').read_text()
    assert summary['sha256']==hashlib.sha256(lines.encode()).hexdigest()
    d={};cs={};scores=[]
    for ln in lines.splitlines():
        ident,s,r,key=ln.split();model,mode,kind=ident.split('.')
        branch=model+'.'+mode
        t=P if kind=='photo' else W if kind=='wff' else negative(int(kind[3:])) if kind.startswith('mix') else None
        if t is None:_,t,ans=next(x for x in examples(model[:2],mode)if x[0]==kind)
        text=[decode(row,mode,key) for row in t]
        vals=[''.join(v)for v in text]
        assert len(key)==55
        observed=language(flat(rows(text,train)),model,True)
        assert abs(observed-float(s))<1e-5,(ident,observed,s)
        held=[language(text[i],model) for i in test]
        n=sum(len(v)-v.count('?') for v in rows(vals,test))
        z=dict(key=key,train=float(s),test=held,predicted=n,average=np.mean(held),rows=['|'.join(t) for t in text])
        d.setdefault(branch,{})[kind]=z
        if kind in ['prose','fields']:
            cs[ident]=[accuracy(vals,ans,g) for g in [train,test]]
    neg=summary['negative']
    result={}
    for branch,x in d.items():
        obs=x['photo'];ctrl=[x['mix'+str(i)] for i in range(neg)]
        rank=lambda fn:1+sum(fn(y)>=fn(obs) for y in ctrl)
        result[branch]=dict(train_rank=rank(lambda o:o['train']),held_rank=rank(lambda o:o['average']),
            l5_rank=rank(lambda o:o['test'][0]),l8_rank=rank(lambda o:o['test'][1]),known=obs['predicted'],
            vs_wff=sum(a==b and a!='?' for a,b in zip(obs['key'],x['wff']['key'])),
            assigned=sum(a!='?' for a in obs['key']))
        scores.append([branch,*[round(x[i]['train'],5)for i in ('photo','prose','fields','wff')],round(obs['average'],5),*result[branch].values()])
    scores.sort(key=lambda t:(t[6]+t[7],t[6]))
    dump(label+'.raw.json',d);dump(label+'.controls.json',cs)
    with open(label+'.ranks.csv','w')as file:
        w=csv.writer(file);w.writerow(['experiment','train','prose','fields','wff','held',*next(iter(result.values())).keys()]);w.writerows(scores)
    for k in ['prose','fields']:
        for scope in range(2):
            prop=[a[scope]['letters']/a[scope]['target']for n,a in cs.items() if n.endswith(k)]
            print(k,scope, np.round(np.percentile(prop,[0,25,50,75,100]),3),sum(x>=.95 for x in prop),len(prop))
    for k in ['train_rank','held_rank','l5_rank','l8_rank']:
        print(k,Counter(z[k] for z in result.values()))
    print('first on both', [b for b,z in result.items() if z['train_rank']==z['held_rank']==1])
    for b,*rest in scores[:5]:
        print(b,result[b],d[b]['photo']['rows'])
if __name__=='__main__':main(sys.argv[1])
