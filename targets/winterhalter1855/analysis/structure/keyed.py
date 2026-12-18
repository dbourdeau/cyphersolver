"""Keyword variants. Same mask and fixed language models as grids.py."""
from grids import *
import random
keyspec=['','winterhalter','florinda','florinde','franzxaverwinterhalter','harry','roderick','rodrigue','victoria','roderic','winterhalterflorinda','florindawinterhalter','eugenie','bywinterhalter','winterhalterflorinde','florindewinterhalter']
items=np.array(sorted(set(map(tuple,keylist()))))
num=len(items)
keys=np.full((num,64),26,dtype=np.int32)
keys[np.arange(num)[:,None],items]=np.arange(26)
wordkeys={}
for word in keyspec:
    for inv in [False,True]:
        order=list(dict.fromkeys(word+(abc[::-1] if inv else abc)))
        a=[abc.index(c)for c in order]
        wordkeys.setdefault(tuple(a+[26]),[word,inv,False])
        wordkeys.setdefault(tuple(np.argsort(a))+ (26,),[word,inv,True])
mappings=np.array(list(wordkeys.keys()),dtype=np.int32)
labels=list(wordkeys.values())
def run(langno,languageid):
    data=language(languageid)
    ctl=Path(languageid+'.answer').read_text().split()
    rng=random.Random(286+langno);ki=785+690*langno;f=3+6*langno
    active=mappings[f][keys[ki]]
    inverse={x:i for i,x in enumerate(active)if x!=26}
    unused=[n for n in [a+i*10 for a in list(range(1,10))+list(range(31,35)) for i in range(3)]if active[n]==26]
    def tc(t):
        return [rng.choice(unused)if i in [3,*range(9,15),len(t)-4]else inverse[abc.index(c)]for i,c in enumerate(t)]
    witness=[tc(t)for t in ctl]
    challenge={'control':witness,'photo':p,'wff':w,'reverse':[t[::-1]for t in p]}
    result={}
    for name,t in challenge.items():
        X=np.array(sum([t0+[0] for t0 in t],[]))
        best=-1e30
        for i,k in enumerate(mappings):
            K=k[keys]
            sc=np.concatenate([score(data,K[a:a+1024,X])for a in range(0,num,1024)])
            top=int(np.argmax(sc))
            if sc[top]>best:
                best=float(sc[top]); pick=top;word=i
        ky=mappings[word][keys[pick]]
        text=' '.join(''.join((abc+'.')[ky[c]]for c in a)for a in t)
        result[name]=dict(score=best,grid=pick,word=labels[word],text=text)
        if name=='control':
            result[name]['right']=sum(ky[c]==active[c] for a in witness for c in a if active[c]!=26).item()
        print(languageid,name,round(best,1),labels[word],result[name].get('right',''),text[:70],flush=True)
    Path('keyed-'+languageid+'.json').write_text(json.dumps(dict(arrangements=num,alphabets=len(labels),results=result),indent=1))
if __name__=='__main__':
    lang=sys.argv[1]
    run(['fr','en','de'].index(lang),lang)
