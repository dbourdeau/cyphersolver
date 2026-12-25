import sys,json,csv; sys.path.insert(0,__import__('os').path.dirname(__file__))
from w37 import *
R='C:/Users/dbour/cypher-hunt500b/targets/'
def tsv(p,kc,vc):
    d={}
    for r in csv.DictReader(open(p,encoding='utf8'),delimiter='\t'):
        if r[vc] and r[vc]!='?': d[r[kc]]=r[vc]
    return d
K20=tsv(R+'kaspij1920/key.tsv','token','value'); K21=tsv(R+'kaspij1921/key.tsv','pair','value')
xv=json.load(open(R+'xviarmy1921/key.json',encoding='utf8'))['curated']
xv={k:v for k,v in xv.items()} if isinstance(xv,dict) else xv
MORE=dict(zip(['%02d'%i for i in range(1,30)],'мадксхщяюшфпигеобжлтцьычунзвр'))
out=[]
def pairs(s,ph): return [s[i:i+2] for i in range(ph,len(s)-1,2)]
def show(name,toks,key):
    v=[key.get(t,'·') for t in toks]; hit=sum(c!='·' for c in v)
    out.append((hit/len(toks),name,''.join(v)))
for wn,W in (('W1',W1),('W2',W2)):
    s=''.join(W)
    for ph in (0,1):
        show(f'{wn} kaspij20 ph{ph}',pairs(s,ph),K20); show(f'{wn} kaspij21 ph{ph}',pairs(s,ph),K21)
    # xviarmy: drop digit d of each six, join, pairs
    for d in range(6):
        s5=''.join(g[:d]+g[d+1:] for g in W)
        for ph in (0,1): show(f'{wn} xvi drop{d} ph{ph}',pairs(s5,ph),xv)
    # Sevastopol additive alternating, both starting parities
    for st in (0,1):
        sub=[(int(g)-(128732 if (k+st)%2==0 else 237821))%10**6 for k,g in enumerate(W)]
        s='' .join('%06d'%x for x in sub)
        show(f'{wn} sev st{st} MORE',pairs(s,0),MORE)
        out.append((0,f'{wn} sev st{st} raw',' '.join('%06d'%x for x in sub)))
for r in sorted(out,reverse=True): print(round(r[0],2),r[1],r[2][:120])
