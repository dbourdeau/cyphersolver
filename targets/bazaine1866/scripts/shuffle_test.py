"""Do the 4 repeated numbers fall on repeated words of the French print (1874 or 1930)?
Anchors: each repeated number must sit on two occurrences of one word stem, in text order.
Cost = sum over segments of |words - groups|. Compared with shuffled number orders (names kept in place).
The spelling of the texts is simplified (no accents; arrivent/arrivee = arriv, Mexique/mexicains = mexi, see 1874aux below).
usage: python shuffle_test.py groups.tsv 3000 1874|1874aux|1930"""
import sys,random,collections,time
T1930="""empereur maximilien parait vouloir rester au mexi mais on ne peut y compter l evacuation devant etre terminee en mars
il est urgent que les transports arriv nous pensons que le regiment etranger doit etre aussi embarque quant aux officiers et soldats
francais detaches aux corps mexi peut on leur laisser la faculte de revenir le pays est inquiet la mission CAMPBELL et SHERMAN arriv devant
veracruz le 29 novembre et partie le 3 decembre semble dispose a une solution pacifique elle n en donne pas moins un appui moral
aux juaristes par la declaration du gouvernement federal""".split()
T1874="""empereur maximilien parait vouloir rester au mexi mais on ne peut y compter l evacuation devant etre terminee en mars
il est urgent que les transports arriv nous pensons que le regiment etranger doit etre aussi embarque quant aux officiers et soldats
francais detaches aux corps mexi peut on leur laisser la faculte de revenir le pays est inquiet la mission CAMPBELL et SHERMAN arriv devant
veracruz le 29 novembre partie le 3 decembre semble dispose a solution pacifique elle ne donne pas moins appui moral
aux president juarez par la declaration du gouvernement federal""".split()
i=T1874.index('president'); T1874S=T1874[:i-1]+['au']+T1874[i:]   # as printed: "au president Juarez"
T={'1874':T1874S,'1874aux':T1874,'1930':T1930}[sys.argv[3]]   # 1874aux: Niox's text, but "aux" there as in 1930
G=[g for l in open(sys.argv[1],encoding='utf8') for g in l.rstrip('\n').split('\t')[1].split()]
N=[i for i,g in enumerate(G) if not g.isdigit()]
nums=[g for g in G if g.isdigit()]
print('groups',len(nums),'clear',[G[i] for i in N],'words',len(T))
cnt=collections.Counter(nums); print('repeated numbers',{g:[i+1 for i,x in enumerate(G) if x==g] for g,c in cnt.items() if c>1})
stems={w:[i for i,x in enumerate(T) if x==w] for w,c in collections.Counter(T).items() if c>1}
print('repeated words',{w:len(p) for w,p in stems.items()})
CB=T.index('CAMPBELL')
def best(S,cap):
    pos=collections.defaultdict(list)
    for i,g in enumerate(S): pos[g].append(i)
    reps=[g for g in pos if len(pos[g])>1 and g.isdigit()]
    seq=sorted([(i,g) for g in reps for i in pos[g]]+[(N[0],'C')])
    b=[cap+1,None]
    def rec(k,pg,pw,asg,cost,path):
        if cost>=b[0]: return
        if k==len(seq):
            c=cost+abs((len(T)-pw)-(len(S)-pg))
            if c<b[0]: b[0]=c; b[1]=dict(path)
            return
        i,g=seq[k]
        if g=='C': c=[(CB,None)]
        elif g in asg: c=[(p,asg[g]) for p in stems[asg[g]]]
        else: c=[(p,w) for w in stems for p in stems[w][:-1] if w not in asg.values()]
        for p,w in sorted(c,key=lambda q:abs((q[0]-pw)-(i-pg))):
            if p<=pw: continue
            rec(k+1,i,p,{**asg,g:w} if w else asg,cost+abs((p-pw)-(i-pg)),path+[(i+1,(g,T[p]))])
    rec(0,-1,-1,{},0,[])
    return b
c,p=best(G,200); print('real cost',c,p)
random.seed(7); t=time.time(); res=[]
idx=[i for i in range(len(G)) if G[i].isdigit()]
while len(res)<int(sys.argv[2]) and time.time()-t<50:
    s=nums[:]; random.shuffle(s); S=G[:]
    for i,x in zip(idx,s): S[i]=x
    res.append(best(S,120)[0])
res.sort(); print('shuffles',len(res),'min',res[:5],'median',res[len(res)//2],'as good:',sum(r<=c for r in res))
