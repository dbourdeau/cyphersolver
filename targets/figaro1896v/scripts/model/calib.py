# honesty test: in ads of writers the model never saw, hide 45% of the words + every copy of one word; how often is that word found?
from mlm import *
held=json.load(open('held.json'));random.seed(5)
R=[];P=[]
G=collections.defaultdict(list)
for _,a,b in D:
    if a in held:G[a].append([w for w in b.replace("'","' ").replace('.',' ').replace(',',' ').split()])
J=[]
for a,S in G.items():
    c=collections.Counter(w for s in S for w in s)
    ws=[w for w,n in c.items() if 4<=n<=20 and w in IX and len(w)>2];random.shuffle(ws)
    for w in ws[:14]:
        q=[]
        for s in S:
            if w not in s:continue
            i=s.index(w);h=[None if (x==w or random.random()<.45) else x for x in s];q.append(enc(h[max(0,i-30):i+30],min(i,30)))
        J.append((w,q[:12]))
print(len(J),'test words');AL=[slots(q) for _,q in J];P0=torch.logsumexp(torch.cat(AL),0)-math.log(sum(len(x) for x in AL))
torch.save(P0,'P0.pt')
for lam in(0,.3,.5,.7,.9,1):
    rk=[];mg=[]
    for (w,_),L in zip(J,AL):
        s=combine(L,P0,lam);o=s.argsort(descending=True);r=(o==IX[w]).nonzero()[0].item()+1;rk.append(r);mg.append((float(s[o[0]]-s[o[1]]),r==1))
    n=len(rk);print('lam',lam,'top1 %.0f%% top3 %.0f%% top10 %.0f%% top50 %.0f%%'%tuple(100*sum(r<=k for r in rk)/n for k in(1,3,10,50)),end=' | ')
    for th in(1,2,4,8):
        z=[g for m,g in mg if m>=th];print('margin>=%d: %d words, %.0f%% right'%(th,len(z),100*sum(z)/max(1,len(z))),end='; ')
    print()
