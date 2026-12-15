import collections,re,json
from build import *
VAR={'143':'er, r','346':'és, es','264':'i','396':'i','1088':'i','281':'ai (finale)','294':'ser','851':'roit','473':'ils','485':'ils','911':'au','965':'aux','507':'mis, mit','987':'te','848':'près','161':'roi','392':"m'a",'15':"qu'",'235':'r','953':'r','348':'l','730':'jug','388':'change','36':'pouvoit','437':'satisfai','477':'connoissan','962':'presenté','518':'ren, rendre','360':'arrangement','23':'augmenter, augmentation','47':'communiquer, communication','148':'contentement','13':'le (2 fois)','409':'a ?','541':'né','430':'de','927':'er ?'}
occ=collections.defaultdict(list)   # eff code -> occurrences (text only)
raw=collections.Counter()
for n in DISP:
    R=ALL[n][0]
    for r in R:
        raw[r['t']]+=1
        if r['kind'] in('ok','fix','nul','unk'): occ[r['eff']].append((n,r))
def good(r):
    if r['val']=='.' : return True
    return r['match'] is not None and r['match']>=0.6
ngood={k:sum(1 for n,r in v if good(r)) for k,v in occ.items()}
status={}
for k,v in occ.items():
    if k in NUL: status[k]='nul'
    elif k not in m: status[k]='inconnu'
    elif k in FLAG: status[k]='probable'
    elif ngood[k]>=2: status[k]='sûr'
    else: status[k]=None
for k,v in occ.items():
    if status[k] is None:
        s='probable'
        if len(v)==1 and ngood[k]==1 and (v[0][1]['match'] or 0)>=0.99:
            n,r=v[0]; R=ALL[n][0]; i=r['i']
            nb=[R[j]['eff'] for j in (i-1,i+1) if 0<=j<len(R)]
            if len(nb)==2 and all(ngood.get(x,0)>=2 and x not in FLAG and x in m and x not in NUL for x in nb): s='sûr'
        status[k]=s
# codes only seen in zones
allcodes=set(t for t in raw if '?' not in t)
rows=[]
for k in sorted(allcodes,key=int):
    if k in occ:
        st=status[k]; val=m.get(k,'')
        pv=[];seen=set()
        for n,r in sorted(occ[k],key=lambda x:-(x[1]['match'] or 0)):
            w=re.sub(r'[.,;:]','',r['words']).lower() if r['val'] and r['val']!='.' else ''
            if st=='nul': w='groupe hors texte ou d\'annulation'
            elif r['val']=='.': w='fin de phrase'
            elif not w: w='?'
            if w in seen:
                for p in pv:
                    if p[0]==w and n not in p[1]: p[1].append(n)
                continue
            if len(pv)<3: seen.add(w); pv.append([w,[n]])
        if st=='inconnu':
            n,r=occ[k][0]; R=ALL[n][0]; i=r['i']
            pv=[[' '.join((R[j]['val'] or '['+R[j]['t']+']') for j in range(max(0,i-2),min(len(R),i+3)) ),[n]]]
        preuve=' ; '.join(f"{w} {', '.join(ns)}" for w,ns in pv)+(f' (valeur aussi : {VAR[k]})' if k in VAR else '')
    else:
        st='nul' if k in NUL else ('probable' if k in m else 'inconnu'); val=m.get(k,'') if k not in NUL else ''
        preuve='tête ou fin de dépêche seulement (hors texte)'
    rows.append((k,val,st,raw[k],preuve))
with open(f'{D}/TABLE-BONNAC.tsv','w',encoding='utf8') as f:
    f.write('code\tvaleur\tstatut\toccurrences\tpreuve\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
cnt=collections.Counter(r[2] for r in rows); print(cnt,len(rows))
# decode files + coverage
cov=collections.Counter()
for n in DISP:
    R=ALL[n][0]
    with open(f'{D}/DECODE-{n}.txt','w',encoding='utf8') as f:
        f.write(f"# Décodage groupe par groupe de CHIFFRE-{n}.txt avec TABLE-BONNAC.tsv ; une ligne par ligne du chiffre.\n# [n] = code sans valeur ; ø = nul ; ‹n› = groupe hors texte (tête/fin de dépêche, bourrage) laissé en chiffres ;\n# valeur{{a←b}} = lu b dans CHIFFRE, décodé comme a (correction supposée, CHIFFRE non modifié) ; valeur{{?←b}} = groupe tronqué, valeur tirée du clair seul ; {{réclame b}} = réclame.\n")
        cur=None;buf=[]
        for r in R:
            if r['li']!=cur:
                if buf: f.write(' · '.join(buf)+'\n')
                buf=[];cur=r['li']
            k=r['kind']
            if k=='zone': s=f"‹{r['t']}›"; cov['hors texte']+=1
            elif k=='reclame': s=f"{{réclame {r['t']}}}"; cov['réclame']+=1
            elif k=='fixq': s=f"{r['val']}{{?←{r['t']}}}"; cov['tronqué, code non identifié']+=1
            elif k=='nul': s='ø'; cov['nul']+=1
            elif k=='unk': s=f"[{r['t']}]"; cov['sans valeur']+=1
            else:
                s=r['val']+(f"{{{r['eff']}←{r['t']}}}" if k=='fix' else '')
                cov[status[r['eff']]+(' (après correction)' if k=='fix' else '')]+=1
            buf.append(s)
        f.write(' · '.join(buf)+'\n')
tot=sum(cov.values()); print(tot)
for k,v in cov.most_common(): print(k,v,'%.1f%%'%(100*v/tot))
json.dump({'cnt':cnt,'cov':cov},open('stats.json','w'),ensure_ascii=False)
# type stats
vals=[(r[0],r[1],r[2]) for r in rows if r[1] and r[1]!='.']
L=[v for v in vals if len(v[1])==1]; print('lettres',len(L),sorted(set(v[1] for v in L)))
hom=collections.defaultdict(list)
for k,v,s in vals: hom[v].append(k)
print('homophones',{v:ks for v,ks in hom.items() if len(ks)>1})
print('probables',[(r[0],r[1]) for r in rows if r[2]=='probable'])
print('inconnu',[(r[0]) for r in rows if r[2]=='inconnu'])

kinds=collections.Counter()
for k,v in occ.items():
    if k in NUL or k not in m: continue
    val=m[k]
    if val=='.': t='ponctuation'
    elif len(val)==1: t='lettre'
    elif any(norm(re.sub(r"^(l'|d'|qu'|m'|s'|j')","",r['words'].lower())) in (norm(val),norm(val)+'s',norm(val)+'e') or norm(r['words'])==norm(val) for n,r in v) or ' ' in val: t='mot'
    else: t='syllabe ou radical'
    kinds[t]+=1
print(kinds)
gk=collections.Counter()
