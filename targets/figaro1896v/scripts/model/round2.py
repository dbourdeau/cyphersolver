from alts import *
ANCH=dict(erzo='reçu',ezi='pas',driko='suis',drilo='es',drimo='est',flero='lettre',fleros='lettres',larco='jour',drivo='veux',larso='bon',frapa='amour',flebo='voyage',miro='mon',esbo='sans',erbo='envoie',driso='espère',erxo='dire')
ALT['erdo']=[a for a in ALT['erdo'] if a not in('et',)]
ALT['fraza']+=['boucle','mèche de cheveux','ta photo'];ALT['larmo']=[a for a in ALT['larmo'] if a!='pas']+['souffrant','navré','jaloux']
ALT['larvo']+=['heureuse','douce','superbe','exquise','jolie'];ALT['drijo']+=['serais','reste'];ALT['nufa']+=['longue lettre','ta lettre','soirée','chambre']
ALT['drito']=[a for a in ALT['drito'] if a not in('aurai','ai')];ALT['apo']=[a for a in ALT['apo'] if a!='avoir']+['ta','bonne','longue']
seed=int(sys.argv[1]);rng=random.Random(seed);t=time.time();P=prior(sorted({p for v in ALT.values() for p in v}),'pri2.json')
ws=[w for w in ALT if w not in ANCH];DIC={w:(rng.choice(ALT[w]) if rng.random()<.5 else None) for w in ws};DIC.update(ANCH);R={}
for w in OCC:
    if len(OCC[w])>9:rng.shuffle(OCC[w])
_OC={w:list(v) for w,v in OCC.items()}
for r in range(4):
    ch=0;rng.shuffle(ws)
    for bl in range(3):
        new=[]
        for w in ws[bl::3]:
            v=judge(w,ALT[w],DIC,P);used={DIC[y] for y in DIC if y!=w and DIC[y]}
            v=sorted(((s-(6 if p in used and p not in('à toi','avec toi','près de toi','en toi') else 0),p) for s,p in v),reverse=True);R[w]=v;new.append((v[0][0]-v[1][0],w,v[0][1]))
        for m,w,p in new:
            if r==0 and m<2:DIC[w]=None;continue
            ch+=DIC.get(w)!=p;DIC[w]=p
    print('round',r,ch,'%.0fs'%(time.time()-t),flush=True);json.dump({w:[(p,s-v[0][0]) for s,p in v] for w,v in R.items()},open('re%d.json'%seed,'w',encoding='utf-8'),ensure_ascii=False)
    if not ch:break
