import sys,random,re; sys.path.insert(0,'.')
from rule import decode, ALPHA
codes=dict(l.rstrip('\n').split('\t') for l in open('codes.tsv'))
def norm(s): return re.sub('[^a-z]','',s.lower().replace('j','i').replace('v','u'))
def lcs(a,b):
    p=[0]*(len(b)+1)
    for x in a:
        q=[0]
        for j,y in enumerate(b): q.append(p[j]+1 if x==y else max(p[j+1],q[j]))
        p=q
    return p[-1]
def load():  # paires.tsv : nombres du mot <TAB> glose lisible (alignement par ordre des unités)
    return [l.rstrip('\n').split('\t') for l in open('h92_pairs.tsv') if l.strip() and l[0]!='#']
def score(pairs,alpha,only=False):
    ok=n=0; s=None
    for nums,g in pairs:
        w=''; 
        toks=[re.sub(r'\D','',t) or 'x' for t in nums.split()]
        big=[t for t in toks if t.isdigit() and int(t)>=100]; small=[t for t in toks if t not in big]
        d,s=decode(small,alpha,s)
        let=[x for x in d if x!='']
        if g in('[...]','[none]',''): continue
        if small:
            n+=len(let); ok+=min(lcs([x or '#' for x in let],norm(g)),len(let))
        if not only:
            for c in big: n+=1; ok+= codes.get(c) is not None and codes[c]==norm(g)
    return ok,n
if __name__=='__main__':
    P=load()
    for only in(False,True):
        a=score(P,ALPHA,only); R=random.Random(20261223); c=[]
        for _ in range(200):
            x=list(ALPHA); R.shuffle(x); k=score(P,x,only); c.append(k[0]/k[1])
        print('hors codes' if only else 'tous groupes (mesure)',a,round(a[0]/a[1],3),'temoins moy',round(sum(c)/200,3),'max',round(max(c),3))
