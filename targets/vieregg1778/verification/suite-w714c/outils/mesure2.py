# mesure2.py ALIGNEUR CLE CHIFFRES CLAIR [tirages]        : mesure (a), cle seule
# mesure2.py lecture CHIFFRES CLAIR LECTURE.tsv           : mesure (b), lecture proposee, a part
# mesure2.py unites CHIFFRES                              : liste des mots chiffres, a remplir par le solveur
# Regles : PROTOCOLE.md. ALIGNEUR = aligner.c compile (clang -O2).
import sys,re,unicodedata,random,subprocess,collections
def no(s): return re.sub('[^a-z?]','',unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae').replace('&','et')).encode('ascii','ignore').decode())
def mots(t): return [x for x in (no(w) for w in re.split(r"[\s'’.,;:!()\-]+",t)) if x]
def lignes(f):
    o=[]
    for l in open(f):
        m=re.match(r'(\d+[gd])[._](\d+): ?(.*)',l.strip())
        if m: o.append((m[1]+'.'+m[2],re.sub(r'<[^>]*>','',m[3].split('#')[0]).strip()))   # <...> = barre
    return o
GR=r"[A-Z]?\d[\d?]*|\?+\d[\d?]*"
UN=rf"(?:{GR})(?:-(?:{GR}|\?|[a-zéè]{{1,3}}(?![^\W\d_])))*"
def chiffre(f):
    """liste (ligne, type, pieces) ; groupe coupe en fin de ligne : '-' final, recolle"""
    t=''.join(f' \x01{k}\x02 '+l+' ' for k,l in lignes(f))
    t=re.sub(r'(?<![A-Za-z])([A-Z])[. ]{1,2}(?=\d)',r'\1',t)
    t=re.sub(r'-\s*\x01([^\x02]*)\x02\s*(?=[\dA-Z?a-z])',r'-',t)
    t=re.sub(r'(?<=[^\W\d_])=\s*\x01[^\x02]*\x02\s*',r'',t)
    o=[];k=''
    for m in re.finditer(rf"\x01([^\x02]*)\x02|({UN})|([^\W\d_]+)",t):
        if m[1]: k=m[1]
        elif m[2]: o.append((k,'N',m[2].split('-')))
        elif no(m[3]): o.append((k,'W',[m[3]]))
    return o
def clair(f):
    t='\n'.join(l for _,l in lignes(f) if not l.startswith('R:'))
    return mots(re.sub(r'=\s*\n\s*','',t))
def cle(f): return {r[0]:r for r in (l.rstrip('\n').split('\t') for l in open(f)) if len(r)>5 and r[1] in('A','B','C')}
# egalites admises d'avance : abreviations du nom de la Cour ; d' = de est dans aligner.c
EQ={'D121':['lacouri','lacourimple','lacourimperiale','lacourimp'],'493':['imperial','impl'],
 'G164':['limperatrice','limpe','limpce','limp'],'S87':['lempereur','lempr','lemp','lempeur'],'S97':['lelecteur','lelectr','lelect','lelecr'],
 'V470':['larmeeimperiale','larmeeimple','larmeeimp'],'P313':['princedekaunitz','pcedekaunitz','prdekaunitz'],'M294':['barondegroschlag','bondegroschlag']}
def lancer(exe,I,P,V,cpt,perms,libre):
    nums=sorted(V);ix={n:i for i,n in enumerate(nums)};s=[len(P)];s+=P;s.append(len(nums));s+=['|'.join(V[n]) or '-' for n in nums];s.append(len(I))
    for q,(k,t,e) in enumerate(I):
        s+=[t,len(e)]
        for z,p in enumerate(e):
            if p in ix: s+=[f'v{ix[p]}',int((q,z) in cpt)]
            elif re.search(r'[\d?]',p): s+=['=#',0]
            else: s+=['='+(no(p) or '#'),0]
    s.append(len(perms)+1);s+=range(len(nums))
    for p in perms: s+=[ix[p[n]] for n in nums]
    r=subprocess.run([exe,str(int(libre))],input=' '.join(map(str,s)),capture_output=True,text=True,check=True).stdout.split('\n')
    et=r[1].split();d=[];j=2
    while j<len(r) and ' ' in r[j]:
        x=r[j].split(' ');d.append((int(x[0]),int(x[1]),int(x[2]),[(y.rsplit(':',1)[0],y.endswith(':1')) for y in x[3:]]));j+=1
    return int(r[0]),[int(x) for x in r[j:] if x.strip()],et,d
def mesure(exe,fc,fch,fcl,N):
    K=cle(fc);I=chiffre(fch);P=clair(fcl)
    ng=sum(t=='N' for _,t,_ in I);rap=len(P)/len(I);partiel=rap<.7
    print('mots chiffres',ng,'; mots en clair de la lettre',len(I)-ng,'; nombres',sum(bool(re.search(r'\d',p)) for _,t,e in I if t=='N' for p in e),'; mots du clair',len(P),'; rapport',round(rap,3),'CLAIR PARTIEL : bouts du chiffre gratuits' if partiel else '')
    V={n:EQ.get(n,[no(r[2])]) for n,r in K.items()}
    cpt={(q,z) for q,(_,t,e) in enumerate(I) if t=='N' for z,p in enumerate(e) if p in K and K[p][1] in 'AB'}
    if partiel:
        _,_,et,_=lancer(exe,I,P,V,cpt,[],True);a,b=int(et[1]),int(et[2]);print('etendue du chiffre couverte : mots',a,'a',b,'sur',len(I))
        I=I[a:b];cpt={(q-a,z) for q,z in cpt if a<=q<b}
    _,_,et,d=lancer(exe,I,P,V,cpt,[],False)
    hors={(q,z) for q,j,k,x in d for z in range(len(I[q][2])) if k and '?' in ''.join(P[j:j+k])}&cpt
    cpt-=hors
    for q,j,k,x in d:
        kk,t,e=I[q]
        print(f"{kk}\t{'-'.join(e)}\t{' '.join(P[j:j+k]) if k else '(aucun mot)'}\t"+(' '.join(f"{p}[{K[p][2]+'|'+K[p][1] if p in K else '-'}]{'=' if o else '/'}{s}" for p,(s,o) in zip(e,x if len(x)==len(e) else [('-',False)]*len(e))) if t=='N' else ('en clair' if x[0][1] else 'en clair, differe')))
    J={};n=len(cpt)
    for q,j,k,x in d:
        for z in range(len(I[q][2])):
            if (q,z) in cpt: J[q,z]=bool(k) and x[z][1]
    def part(nom,f):
        s=[(I[q][2][z],o) for (q,z),o in J.items() if f(I[q][2][z])];u={a for a,_ in s};ko={a for a,o in s if not o}
        print(nom,': places',sum(o for _,o in s),'/',len(s),round(sum(o for _,o in s)/len(s),3) if s else '-','; nombres distincts toujours justes',len(u)-len(ko),'/',len(u))
    part('grade A',lambda p:K[p][1]=='A');part('grade B',lambda p:K[p][1]=='B');part('A+B sans les noms',lambda p:p[0].isdigit())
    part('A+B, contexte ou clair separe (hors mots ecrits au-dessus des nombres)',lambda p:not K[p][3].startswith('gloss') and 'above' not in K[p][3])
    a=sum(J.values())
    W=[x[0][1] and k>0 for q,j,k,x in d if I[q][1]=='W'];print('mots en clair de la lettre retrouves a leur place',sum(W),'/',len(W))
    for nom,U in (('sans les egalites admises',{x:[no(K[x][2])] for x in K}),('avec la colonne other_reading',{x:V[x]+([no(K[x][5])] if K[x][5]!='-' else []) for x in K})):
        r=lancer(exe,I,P,U,cpt,[],False);print('a cote,',nom,':',r[0],'/',n)
    print('places hors compte (clair illisible)',len(hors))
    print('MESURE A+B',a,'/',n,round(a/n,3) if n else '-')
    random.seed(20261224);pool=sorted({p for _,t,e in I if t=='N' for p in e if p in K});perms=[]
    for _ in range(N):
        q=pool[:];random.shuffle(q);p={x:x for x in V};p.update(zip(pool,q));perms.append(p)
    t=[x/n for x in lancer(exe,I,P,V,cpt,perms,False)[1]] if n else []
    print('temoins',len(t),'cles melangees : moyenne',round(sum(t)/len(t),3),'maximum',round(max(t),3))
    s=a/n;print('VERDICT','TROP COURT' if n<10 else 'TROP PEU POUR VALIDER' if n<25 else 'REUSSI' if s>=.85 and s>=max(t)+.3 else 'ECHEC')
def lecture(fch,fcl,fl):
    I=chiffre(fch);P=clair(fcl);L=[l.rstrip('\n').split('\t') for l in open(fl) if l.strip() and l[0]!='#'];assert len(L)==len(I),(len(L),len(I))
    A=[]                                    # (indice du mot chiffre, mot lu)
    for i,(k,t,e) in enumerate(I):
        assert L[i][1]=='-'.join(e),(i,L[i],e)
        A+=[(i,w) for w in mots(L[i][2])] if L[i][2].strip() not in('','?') else [(i,'#')]
    n,m=len(A),len(P);T=[[0]*(m+1) for _ in range(n+1)];eg=lambda a,b:a==b or {a,b}=={'d','de'}
    for i in range(1,n+1): T[i][0]=-.5*i
    for i in range(1,n+1):
        for j in range(1,m+1): T[i][j]=max(T[i-1][j-1]+(1 if eg(A[i-1][1],P[j-1]) else -.3),T[i-1][j]-.5,T[i][j-1]-(.5 if i<n else 0))
    ok=collections.defaultdict(list);vis=collections.defaultdict(list);i,j=n,m
    while i>0:
        s=eg(A[i-1][1],P[j-1]) if j else False
        if j and T[i][j]==T[i-1][j-1]+(1 if s else -.3): ok[A[i-1][0]].append(s);vis[A[i-1][0]].insert(0,P[j-1]);i-=1;j-=1
        elif T[i][j]==T[i-1][j]-.5: ok[A[i-1][0]].append(False);i-=1
        else: j-=1
    C=collections.defaultdict(lambda:[0,0])
    for i,(k,t,e) in enumerate(I):
        if t!='N': continue
        o=bool(ok[i]) and all(ok[i]);st=L[i][3]
        for g in(st,'TOUS')+(('TOUS sans les noms',) if e[0][0].isdigit() else ()): C[g][1]+=1;C[g][0]+=o
        if not o: print(L[i][0],'-'.join(e),'lu',repr(L[i][2]),st,'; clair',' '.join(vis[i]) or '-',sep='\t')
    for g in ('S','P','U','TOUS','TOUS sans les noms'): print('LECTURE',{'S':'sure','P':'probable','U':'ouverte'}.get(g,g),C[g][0],'/',C[g][1],round(C[g][0]/C[g][1],3) if C[g][1] else '-')
    a=C['S'][0]+C['P'][0];b=C['S'][1]+C['P'][1];print('LECTURE sures+probables, mots chiffres entierement justes',a,'/',b,round(a/b,3) if b else '-')
if __name__=='__main__':
    if sys.argv[1]=='unites':
        for k,t,e in chiffre(sys.argv[2]): print(k,'-'.join(e),'' if t=='N' else e[0],'' if t=='N' else 'clair',sep='\t')
    elif sys.argv[1]=='lecture': lecture(*sys.argv[2:5])
    else: mesure(*sys.argv[1:5],int(sys.argv[5]) if len(sys.argv)>5 else 5000)
