"""Independent check on the bodies. No margin, name, or first four signs used to score.
Run in targets/winterhalter1855/analysis/pistes or work/pistes in the project clone.
"""
from alphabet import *
from data import here
import sys
sys.path.insert(0,str(here.parents[3]))
from lang import lm

def rank(data, tables, key):
    # All candidates for one choice of filler have identical length.
    idx=KEYS.index(key)
    vals=np.empty((len(tables),len(KEYS),9))
    lens=np.empty((len(KEYS),9),dtype=int)
    for d in range(3):
        at=np.array([i for i,k in enumerate(KEYS) if d not in (dot(k[0]),dot(k[1]))])
        lookup=np.full((len(at),55),-1,dtype=np.int32)
        lookup[np.arange(len(at))[:,None],np.array(KEYS)[at]]=np.arange(26)
        for j,r in enumerate(data):
            x=[u for u in r[4:] if dot(u)!=d]
            y=lookup[:,x]
            assert (y>=0).all() and len(x)>3
            lens[at,j]=len(x)-3
            z=((y[:,:-3]*26+y[:,1:-2])*26+y[:,2:-1])*26+y[:,3:]
            for l,table in enumerate(tables):
                vals[l,at,j]=table.lp[z].sum(1,dtype=np.float64)
                assert abs(vals[l,at[0],j]-table.score(decrypt(KEYS[at[0]],r[4:]).lower()))<1e-4
    def desc(sc):
        return dict(rank=1+int(sum(sc>sc[idx])),ties=int(sum(sc==sc[idx])),
                    selected=float(sc[idx]),maximum=float(sc.max()),best_key=KEYS[int(sc.argmax())])
    ans=[]
    for scores in vals:
        res=desc(scores.sum(1)/lens.sum(1))
        res['omit_one']=[desc((scores.sum(1)-scores[:,i])/(lens.sum(1)-lens[:,i]))['rank'] for i in range(9)]
        res['fourgrams']=int(lens[idx].sum())
        ans.append(res)
    return ans

def check():
    languages=['fr','en','de']
    models=[lm.load(l+'-modern',order=4,spaces=False) for l in languages]
    key,=infer(P)
    out={}
    rng=random.Random(1040)
    for i,language in enumerate(languages):
        rkey=rng.choice([k for k in KEYS if k[6]<30 and k[4]>=30 and k[-1]>=30])
        gap=3-dot(rkey[0])-dot(rkey[1])
        ref=(here.parent/'structure'/(language+'.answer')).read_text().split()
        rows=[]
        for j,r in enumerate(P):
            s=iter(ABC[j]+ref[j].upper())
            rows.append([token(rng.randrange(13),gap) if dot(x)==2 else rkey[ABC.index(next(s))]for x in r])
        assert infer(rows)==[rkey]
        out[language]=dict(control=rank(rows,[models[i]],rkey)[0],key=rkey,rows=rows)
    for l,res in zip(languages,rank(P,models,key)):out[l]['photo']=res
    dump('readback.json',out)
    for lang,res in out.items():print(lang,res['control']['rank'],res['photo'])
if __name__=='__main__':check()
