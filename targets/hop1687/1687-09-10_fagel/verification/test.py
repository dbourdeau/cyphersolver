import csv,math,random,re,collections
rows=[l.rstrip('\n').split('\t') for l in open('key.tsv') if not l.startswith('#')]
KEY={int(r[0]):r[3:] for r in rows[1:] if r[3]!='-'}
H={int(l.split('\t')[0]):int(l.split('\t')[1]) for l in open('homophones.tsv') if l[0].isdigit()}
M={r['gram']:int(r['test']) for r in csv.DictReader(open('model.tsv'),delimiter='\t')}
ctx=collections.Counter()
for g,c in M.items(): ctx[g[:3]]+=c
segs=[]; cur=None
for l in open('transcription.txt'):
    if l[0]=='#': continue
    for t in re.findall(r'\{[^}]*\}|\d+',l):
        if t[0]=='{': cur=None; segs.append(('T',t)); continue
        n=int(t)
        if n<25: cur=n
        else: segs.append((cur,(n if n<49 else H.get(n))))
def runs(K,perm=None):
    r=[];c=''
    for a,p in segs:
        if a=='T' or a not in K or p is None: r.append(c); c=''; continue
        x=K[a][p-25]; c+=perm[x] if perm else x
    return [z for z in r+[c] if z]
def score(rs):
    s=n=0
    for r in rs:
        r=r.replace('v','u').replace('j','i')
        for i in range(len(r)-3): s+=math.log((M.get(r[i:i+4],0)+.1)/(ctx[r[i:i+3]]+2.4)); n+=1
    return s/n
if __name__=='__main__':
    t=score(runs(KEY)); R=random.Random(272); A=sorted(set(KEY[3])); w=[];ind=[]
    for _ in range(1000):
        b=A[:];R.shuffle(b);w.append(score(runs(KEY,dict(zip(A,b)))))
        k=list(KEY);v=list(KEY.values());R.shuffle(v);ind.append(score(runs(dict(zip(k,v)))))
    w.sort();ind.sort()
    print('letters',sum(map(len,runs(KEY))),'numbers without value or setting',sum(a!='T' and (a not in KEY or p is None) for a,p in segs))
    print('key',round(t,3),'| shuffled alphabet: median',round(w[500],3),'best',round(w[-1],3),'| shuffled indicators: median',round(ind[500],3),'best',round(ind[-1],3))
    print('PASS' if t>w[-1] and t>ind[-1] else 'FAIL'); print(runs(KEY))
