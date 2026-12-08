import csv,collections,re
D='./'
rows=list(csv.DictReader(open(D+'TABLE-BONNAC.tsv'),delimiter='\t'))
hdr=['code','valeur','statut','occurrences','preuve','origine']
files={'N63':'CHIFFRE-N63.txt','N61':'CHIFFRE-N61.txt','ANNEXE':'CHIFFRE-N61-ANNEXE.txt'}
out={'N63':'DECODE-N63.txt','N61':'DECODE-N61.txt','ANNEXE':'DECODE-N61-ANNEXE.txt'}
hors={'N63':(5,218),'N61':(6,787),'ANNEXE':(0,167)}
def tok(l): return [x.strip('^') for x in l.split()]
cnt=collections.Counter(); where=collections.defaultdict(set)
lines={}
for k,f in files.items():
    L=[]
    for l in open(D+f):
        l=l.rstrip('\n')
        if l.startswith('#') or l.startswith('==') or not l.strip(): L.append(('c',l)); continue
        g=tok(l); L.append(('g',g))
        for x in g: cnt[x]+=1; where[x].add(k)
    lines[k]=L
new={r[0]:r for r in csv.reader(open('work2/new.tsv'),delimiter='\t')}
promo={r[0]:r for r in csv.reader(open('work2/promo.tsv'),delimiter='\t')}
fix={(r[0],int(r[1])):r[2] for r in csv.reader(open('work2/fix.tsv'),delimiter='\t')}
unk={(r[0],int(r[1])):r[2] for r in csv.reader(open('work2/unk.tsv'),delimiter='\t')}
T={}
v2=[]
seen=set()
for r in rows:
    c=r['code']; seen.add(c)
    n=cnt.get(c,0)
    occ=str(int(r['occurrences'])+n)
    pr=r['preuve']; val=r['valeur']; st=r['statut']; orig='v1'
    if c in promo:
        assert st in('probable','inconnu')
        _,val2,st2,p=promo[c]
        if st=='inconnu': orig='v2-nouveau'
        elif st2=='sûr': orig='v2-promu de probable'
        val,st=val2,st2; pr=pr+' ; '+p
    elif n:
        pr=pr+' ; + '+', '.join(sorted(where[c]))+' ('+str(n)+')'
    v2.append(dict(code=c,valeur=val,statut=st,occurrences=occ,preuve=pr,origine=orig))
for c,(c_,val,st,p) in new.items():
    assert c not in seen,c
    assert cnt[c]>0,c
    v2.append(dict(code=c,valeur=val,statut=st,occurrences=str(cnt[c]),preuve=p,origine='v2-nouveau'))
v2.sort(key=lambda r:int(r['code']))
with open(D+'TABLE-BONNAC-v2.tsv','w') as f:
    f.write('\t'.join(hdr)+'\n')
    for r in v2: f.write('\t'.join(r[h] for h in hdr)+'\n')
T={r['code']:(r['valeur'],r['statut']) for r in v2}
# check all codes covered
miss=[x for x in cnt if x not in T and re.fullmatch(r'\d+',x)]
print('codes sans ligne:',miss)
# check v1 identity
for r in rows:
    if r['statut'] in('sûr','nul'):
        assert T[r['code']]==(r['valeur'],r['statut'])
stats=collections.Counter()
for k in files:
    i=0; o=[]; a,b=hors[k]; run=[]
    o.append('# Décodage de '+files[k]+' avec TABLE-BONNAC-v2.tsv')
    o.append('# « · » sépare les groupes ; [n] = code sans valeur ; ø = nul ; ‹n› = groupe hors texte (tête / fin) laissé en chiffres ;')
    o.append('# valeur{a←b} = lu b, décodé comme a ; valeur{?←b} = groupe tronqué ou illisible, valeur tirée du clair (code inconnu) ; valeur? = valeur « probable ».')
    for t,l in lines[k]:
        if t=='c':
            if l.strip(): o.append(l)
            continue
        d=[]
        for x in l:
            if i<a or i>=b:
                s='‹'+x+'›'; stats[k,'hors']+=1
            elif (k,i) in fix:
                y=fix[k,i]; s=T[y][0]+'{'+y+'←'+x+'}'; stats[k,'corrigé']+=1
            elif (k,i) in unk:
                s=unk[k,i]+'{?←'+x+'}'; stats[k,'tronqué']+=1
            else:
                v,st=T[x]
                if st=='nul': s='ø'+x; stats[k,'nul en texte']+=1
                elif not v: s='['+x+']'; stats[k,'sans valeur']+=1
                elif st=='probable': s=v+'?'; stats[k,'probable']+=1
                else: s=v; stats[k,'sûr']+=1
            d.append(s); i+=1
        o.append(' '.join(l)); o.append('  → '+' · '.join(d)); run+=d
    o.append(''); o.append('# Lecture suivie'); 
    for j in range(0,len(run),14): o.append(' · '.join(run[j:j+14]))
    open(D+out[k],'w').write('\n'.join(o)+'\n')
    print(k,i)
for k,v in sorted(stats.items()): print(k,v)
c=collections.Counter((r['statut'],r['origine']) for r in v2); print(c); print(collections.Counter(r['statut'] for r in v2),len(v2))
