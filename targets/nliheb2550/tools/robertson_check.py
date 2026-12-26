import re,random,json,sys,collections,math
order="125L 126R 126L 127R 127L 128R 128L 129R 129L 130R 130L 131R 131L 132R 132L 133R 133L 134R 134L 136R 136L 137R 137L 138R 138L 139R 139L 141R 141L 142R 142L 144R 144L 145R 145L 146R 146L 1471R 1471L 1472R 1472L 148R 148L 149R 149L 150R 150L 151R 151L 152R 152L 153R 153L 154R 154L 155R 155L 156R 156L 157R 157L 158R 158L 159R 159L 160R 160L 161R".split()
fo=lambda w:w.replace('f','s').replace('v','u').replace('w','u').replace('j','i').replace('y','i')
STOP=set(map(fo,"the and that with from this his him her was were hath which have for not but they them himself make made also".split()))
def toks(s):
    return [fo(w) for w in re.findall('[a-z]+',s.lower())]
rows=[]
for p in order:
    for l in open(f'out/{p}.tsv',encoding='utf8').read().split('\n')[1:]:
        c=l.split('\t')
        if len(c)>5: rows.append((p,c))
def load(path,rx,a=None,b=None):
    L=open(path,encoding='utf8',errors='replace').read().replace('ſ','f').split('\n')[a:b]
    E=[[]]
    for l in L:
        if re.match(rx,l): E.append([])
        E[-1].append(l.strip())
    out=[]
    for e in E:
        s=''
        for l in e:
            if not l: continue
            s = s[:-1]+l if s.endswith('-') else s+' '+l
        out.append(re.sub(' +',' ',s).strip())
    return [x for x in out if x]
def stem(w): return w[:5]
def score_mat(rows,ents):
    Es=[set(map(stem,toks(e))) for e in ents]; df=collections.Counter(w for e in Es for w in e); N=len(Es)
    inv=collections.defaultdict(list)
    for j,e in enumerate(Es):
        for w in e: inv[w].append(j)
    M=[]
    for p,c in rows:
        d=collections.defaultdict(float)
        for w in set(toks(re.sub(r'\[\.\.\.\]','',c[3]))):
            if len(w)<3 or w in STOP: continue
            for j in inv.get(stem(w),[]): d[j]+=math.log(N/df[stem(w)])
        M.append(d)
    return M
def dp(M,m):
    # rows monotone to entries, several rows may share an entry
    best=[0.0]*(m+1); back=[]
    for d in M:
        # best[j]=best score using entries<=j (prefix max kept)
        pm=best[:]; new=best[:]; ch=[None]*(m+1); run=0; 
        cand=[0.0]*(m+1)
        for j in range(1,m+1):
            cand[j]=pm[j]+d.get(j-1,0) if (j-1) in d else -1
        cur=pm[0]; new[0]=pm[0]
        for j in range(1,m+1):
            v=pm[j]
            src=('skip',j)
            if cand[j]>v: v=cand[j]; src=('take',j)
            if new[j-1]>v: v=new[j-1]; src=('left',j-1)
            new[j]=v; ch[j]=src
        ch[0]=('skip',0); best=new; back.append(ch)
    j=m; A=[None]*len(M)
    for i in range(len(M)-1,-1,-1):
        while back[i][j][0]=='left': j=back[i][j][1]
        if back[i][j][0]=='take': A[i]=j-1
    return best[m],A
if __name__=='__main__':
    ents=load('rob/rob.txt',r'^\W{0,3}[\dIil]{1,3}[\dcIil]?\s?[.,•]',1300,17000)
    print(len(ents))
    M=score_mat(rows,ents); s,A=dp(M,len(ents)); print('score',s,'rows aligned',sum(a is not None for a in A),'of',len(rows))
    random.seed(3)
    for _ in range(3):
        R=rows[:]; random.shuffle(R); t,B=dp(score_mat(R,ents),len(ents)); print(' shuffled rows',t,sum(b is not None for b in B))
    P=load('pike/pike.txt',r'^\s*\S{0,6}[A-Z]?')  if 0 else None
    json.dump([(p,c,a) for (p,c),a in zip(rows,A)],open('rob/align.json','w',encoding='utf8'),ensure_ascii=False)
    json.dump(ents,open('rob/ents.json','w',encoding='utf8'),ensure_ascii=False)
    # word support within aligned entry +-0
    Es=[set(map(stem,toks(e))) for e in ents]; n=h=0; hs=0
    for (p,c),a in zip(rows,A):
        if a is None: continue
        for w in toks(re.sub(r'\[[^\]]*\]','',c[3])):
            if len(w)<4: continue
            n+=1; h+= stem(w) in Es[a]; hs+= stem(w) in Es[(a+7)%len(Es)]
    print('content words in own entry',h,'/',n,round(h/n,3),'in entry +7',round(hs/n,3))
