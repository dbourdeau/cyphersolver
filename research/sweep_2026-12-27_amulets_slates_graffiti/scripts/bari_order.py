"""Does the order of the Bari letters look like genuine word initials? usage: bari_order.py file...
z-score of repeated neighbours (pairs, triples) against shuffles, for the plate and for 300 stretches of 624 word initials from each text."""
import sys,re,random,unicodedata,os
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8'); random.seed(8)
rows=[''.join(l.split()[1:]) for l in open(sys.path[0]+'/bari.txt',encoding='utf-8')]; T=''.join(rows)
rep=lambda s,L:(len(s)-L+1)-len({s[i:i+L] for i in range(len(s)-L+1)})
def z(s,m=60):
    r=[]
    for L in (2,3,4):
        x=[rep(''.join(random.sample(s,len(s))),L) for _ in range(m)]; a=sum(x)/m; sd=(sum((y-a)**2 for y in x)/m)**.5 or 1; r.append((rep(s,L)-a)/sd)
    return r
ic=lambda s: sum(v*(v-1) for v in Counter(s).values())/len(s)/(len(s)-1)
print('plate z pairs/triples/fours','%.1f %.1f %.1f'%tuple(z(T,1000)),'IC %.4f'%ic(T))
for f in sys.argv[1:]:
    t=open(f,encoding='utf-8',errors='replace').read(); t=re.sub(r'[-¬]\s*\n\s*','',t); t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c))
    w=re.findall(r'[a-z]+',t.replace('j','i').replace('u','v')); s=''.join(x[0] for x in w).upper(); run=''.join(w).upper(); full=''.join(w[:1]).upper()
    q=[]; ics=[]
    for _ in range(150):
        i=random.randrange(len(s)-624); q.append(z(s[i:i+624],30)); ics.append(ic(s[i:i+624]))
    pc=lambda k,p: sorted(x[k] for x in q)[int(p*149)]
    print(os.path.basename(f)[:34],'initials: median z',' '.join('%.1f'%pc(k,.5) for k in range(3)),'| 5-95%% of pairs %.1f..%.1f, triples %.1f..%.1f'%(pc(0,.05),pc(0,.95),pc(1,.05),pc(1,.95)),'| IC %.4f'%sorted(ics)[75])
    q=[z(run[i:i+624],30) for i in [random.randrange(len(run)-700) for _ in range(40)]]; print('      running text: median z',' '.join('%.1f'%sorted(x[k] for x in q)[20] for k in range(3)))
