import sys,json
sys.path.insert(0,'.')
from lib import *
I='inputs/'
G={}
for p in ('109','111'):
    G[p]=agreed_groups(parse(I+f'lecteurA_P{p}.txt'),parse(I+f'lecteurB_P{p}.txt'))
    print(p,'groupes d accord (suite+glose sure):',len(G[p]),'nombres:',sum(len(g['nums']) for g in G[p]))
    for g in G[p]: print('  ',g['page'],g['g'],g['gloss'],'.'.join(g['nums']))
def rap(k,c): return c/k if k else float('nan')
out={}
for tr,te in (('109','111'),('111','109')):
    w,l,d=learn(G[tr]); k,c,t=score(w,l,G[te])
    ws=witnesses(w,l,G[te]); rw=[rap(a,b) for a,b,_ in ws]
    print(f'apprend {tr} -> predit {te}: mots={len(w)} lettres={len(l)} (a={d["a"]},b={d["b"]},c={d["c"]}) connus={k}/{t} correct={c} rappel={rap(k,c):.3f} couverture={k/t:.3f} temoins max={max(rw):.3f} moy={sum(rw)/len(rw):.3f}')
    out[f'{tr}->{te}']=dict(k=k,c=c,t=t,wit=ws)
K=sum(v['k'] for v in out.values());C=sum(v['c'] for v in out.values());T=sum(v['t'] for v in out.values())
pw=[ (sum(out[x]['wit'][i][1] for x in out), sum(out[x]['wit'][i][0] for x in out)) for i in range(200)]
pr=[c/k if k else 0 for c,k in pw]
print(f'POOLE: connus={K}/{T} correct={C} rappel={C/K if K else float("nan"):.3f} couverture={K/T:.3f} | temoins pooles: max={max(pr):.3f} moy={sum(pr)/200:.3f} rang(>= reel)={sum(1 for x in pr if x>=(C/K if K else 0))}/200')
# table complete (109+111)
w,l,d=learn(G['109']+G['111'])
print('TABLE COMPLETE: mots',len(w),'lettres',len(l),'groupes a/b/c',d['a'],d['b'],d['c'])
print('mots',w);print('lettres',dict(sorted(l.items(),key=lambda x:int(x[0]))))
json.dump(dict(words=w,letters=l,counts=dict(a=d['a'],b=d['b'],c=d['c'])),open('sortie/table_apprise.json','w'),indent=1,ensure_ascii=False,sort_keys=True)
