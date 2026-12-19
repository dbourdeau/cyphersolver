# Phase LANGUE du PROTOCOLE-ESCUDERO-1-2 : UNE mesure. python3 -I mesure.py
import json,math,random,sys,os,array
B='/Users/bdudout/Documents/cypher/dechiffrements-europe/'
E=B+'reyes-diaz-1890/1460-libres/escudero-1-2/'
LMC='/private/tmp/claude-501/s/129075132856/scratchpad/escudero-lm4.bin'
NW=2000; MARGE=0.30; SEUIL=-1.9692-0.80
def lm_from(x):  # Witten-Bell 4-grammes, identique à 11290/mesure/mesure.py
    V=26;N=len(x);c=[[0]*(V**o) for o in range(5)]
    for i in range(N):
        c[1][x[i]]+=1
        if i>=1:c[2][x[i-1]*V+x[i]]+=1
        if i>=2:c[3][(x[i-2]*V+x[i-1])*V+x[i]]+=1
        if i>=3:c[4][((x[i-3]*V+x[i-2])*V+x[i-1])*V+x[i]]+=1
    prev=[(c[1][w]+1)/(N+V) for w in range(V)]
    for o in range(2,5):
        cur=[0.0]*(V**o);nctx=V**(o-1)
        for ctx in range(nctx):
            row=c[o][ctx*V:(ctx+1)*V];tot=sum(row);ty=sum(1 for v in row if v>0);lam=tot/(tot+ty) if tot>0 else 0.0
            low=(ctx%(V**(o-2)))*V if o>2 else 0
            for w in range(V):
                ml=row[w]/tot if tot>0 else 0.0;cur[ctx*V+w]=lam*ml+(1-lam)*prev[low+w]
        prev=cur
    return [math.log(p) for p in prev]
def get_lm():
    if os.path.exists(LMC):
        a=array.array('d'); a.frombytes(open(LMC,'rb').read()); return a
    L=lm_from([ord(c)-97 for c in open(B+'lm-es1900/corpus-es1900-letters.txt').read().strip() if 'a'<=c<='z'])
    a=array.array('d',L); open(LMC,'wb').write(a.tobytes()); return a
L=get_lm()
st=json.load(open(E+'data/structure.json'))
if not st['structure_fixee']:
    print('structure non fixée : pas de mesure (arrêt prévu au protocole)'); sys.exit()
CLS={int(k):v for k,v in st['classes'].items()}; COL={k:v['colonne'] for k,v in CLS.items()}
KNOWN={int(k):ord(v)-97 for k,v in st['lettres_connues_par_classe'].items()}
STRICT=st['H_col_stricte']; STREAM=st['stream']; n=len(STREAM)
def tot(x):
    return sum(L[((x[j-3]*26+x[j-2])*26+x[j-1])*26+x[j]] for j in range(3,len(x)))
def solve(stream,seed):
    rng=random.Random(seed); cl=sorted(set(stream)); free=[c for c in cl if c not in KNOWN]
    occ={c:[i for i,s in enumerate(stream) if s==c] for c in cl}
    aff={c:sorted({j for i in occ[c] for j in range(max(3,i),min(n,i+4))}) for c in cl}
    best=(-1e18,None)
    for r in range(3):
        key=dict(KNOWN); use={}  # lettre -> {colonne: compte}
        for c,l in KNOWN.items(): use.setdefault(l,{}).setdefault(COL[c],0); use[l][COL[c]]+=1
        def ok(l,c):
            return (not STRICT) or all(k==COL[c] or v==0 for k,v in use.get(l,{}).items())
        for c in free:
            l=rng.choice([l for l in range(26) if ok(l,c)]); key[c]=l; use.setdefault(l,{}).setdefault(COL[c],0); use[l][COL[c]]+=1
        x=[key[s] for s in stream]; E_=tot(x); bE,bk=E_,dict(key)
        T=1.0; fac=(0.02/1.0)**(1/3000)
        for it in range(3000):
            c=rng.choice(free); old=key[c]; l=rng.randrange(26)
            if l==old: T*=fac; continue
            use[old][COL[c]]-=1
            if not ok(l,c): use[old][COL[c]]+=1; T*=fac; continue
            js=aff[c]; before=sum(L[((x[j-3]*26+x[j-2])*26+x[j-1])*26+x[j]] for j in js)
            for i in occ[c]: x[i]=l
            after=sum(L[((x[j-3]*26+x[j-2])*26+x[j-1])*26+x[j]] for j in js); d=after-before
            if d>=0 or rng.random()<math.exp(d/T):
                key[c]=l; use.setdefault(l,{}).setdefault(COL[c],0); use[l][COL[c]]+=1; E_+=d
                if E_>bE: bE,bk=E_,dict(key)
            else:
                for i in occ[c]: x[i]=old
                use[old][COL[c]]+=1
            T*=fac
        if bE>best[0]: best=(bE,bk)
    return best[0]/(n-3),best[1]
def stats(ws,s):
    m=sum(ws)/len(ws); sd=(sum((w-m)**2 for w in ws)/len(ws))**.5
    return {'moy':round(m,4),'sd':round(sd,4),'max':round(max(ws),4),'marge':round(s-max(ws),4),'rang':1+sum(w>=s for w in ws),'z':round((s-m)/sd,2) if sd else None}
S,key=solve(STREAM,6043)
dec=''.join((chr(97+key[s]).upper() if s in KNOWN else chr(97+key[s])) for s in STREAM)
w2=[]
for i in range(NW):
    p=STREAM[:]; random.Random(100000+i).shuffle(p); w2.append(solve(p,200000+i)[0])
w1=[]; rng=random.Random(11290); free=sorted(set(STREAM)-set(KNOWN))
for _ in range(NW):
    ls=[key[c] for c in free]; rng.shuffle(ls); k=dict(key); k.update(dict(zip(free,ls)))
    w1.append(tot([k[s] for s in STREAM])/(n-3))
r={'S':round(S,4),'flux_decode':dec,'cle':{str(c):chr(97+l) for c,l in sorted(key.items())},'W2_solveur_flux_permutes':stats(w2,S),'W1_tables_melangees':stats(w1,S),
   'seuil_absolu':round(SEUIL,4),'C2':S>=SEUIL}
r['C1']=r['W2_solveur_flux_permutes']['marge']>=MARGE and r['W1_tables_melangees']['marge']>=MARGE
r['succes']=r['C1'] and r['C2']
json.dump(r,open(E+'data/resultats.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(r,ensure_ascii=False,indent=1))
