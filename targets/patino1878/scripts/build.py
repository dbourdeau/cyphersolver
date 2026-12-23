import re,sys,unicodedata,random
sys.stdout.reconfigure(encoding='utf-8')
def nz(w): return ''.join(c for c in unicodedata.normalize('NFD',w.lower()) if 'a'<=c<='z')
K={};kind={};n_all=0
for l in open('align.txt',encoding='utf-8'):
    if l[0]=='#': continue
    nums,clear,val,k,note=l.rstrip('\n').split('|')
    g=[x for x in nums.split() if x.isdigit()]; n_all+=len(g)
    if k in 'cx':
        if nums.startswith('116'):
            for a,b in zip(g[:3],('ge','fa','tu')): K.setdefault(a,{}).setdefault(b,0); K[a][b]+=1; kind[a]='s'
        continue
    v=val.split() if k=='s' or nums=='4793 252' else [val]
    assert len(v)==len(g),(nums,val)
    for a,b in zip(g,v):
        K.setdefault(a,{}).setdefault(b,0); K[a][b]+=1; kind[a]=k if a!='252' else 's'
print('numbers in the telegram',n_all,'key entries',len(K),'conflicts',{a:b for a,b in K.items() if len(b)>1})
with open('key.tsv','w',encoding='utf-8') as f:
    f.write('code\tvalue\tkind\ttimes\n')
    for a in sorted(K,key=int):
        for b,c in K[a].items(): f.write(f"{a}\t{b}\t{dict(w='word',s='syllable or letters',n='name',d='number or day')[kind[a]]}\t{c}\n")
# alphabetical order test: words 400-6400 and syllables 40-319
def tau(L):
    p=[(i,j) for i in range(len(L)) for j in range(i+1,len(L)) if L[i]!=L[j]]
    return sum(L[i]<L[j] for i,j in p)/len(p)
for name,lo,hi in (('words',400,6400),('syllables',30,319)):
    L=[nz(next(iter(K[a]))) for a in sorted(K,key=int) if lo<=int(a)<=hi and kind[a] in 'ws']
    r=random.Random(1878);C=[]
    for _ in range(5000): q=L[:];r.shuffle(q);C.append(tau(q))
    print(name,len(L),'pairs in alphabetical order %.3f'%tau(L),'best of 5000 shuffles %.3f'%max(C), 'out of order:',[ (a,b) for a,b in zip(L,L[1:]) if a>b])
END={'1':'I, present','3':'he, present','9':'he, imperfect','15':'he, preterite','27':'he, future','49':'subj./cond.','52':'cond.','81':'-ndo','85':'-do'}
for f in ('t10.txt','t09.txt'):
    tot=ok=0;out=[]
    for l in open(f):
        if l[0]=='#': continue
        o=[]
        for t in l.split():
            if t.startswith('['): o.append(t.strip('[]').replace('_',' '));continue
            if t.endswith('cs'): o.append('('+END.get(t[:-2],t)+')');continue
            if t=='qq': o.append('(pl.)');continue
            if t=='e' or t=='/': continue
            tot+=1
            if t in K: ok+=1;o.append(next(iter(K[t])).upper())
            else:o.append(f'‹{t}›')
        out.append(' '.join(o))
    open(f.replace('t','decryption_',1),'w',encoding='utf-8').write('\n'.join(out)+'\n')
    print(f,'attested',ok,'of',tot);print('\n'.join(out))
