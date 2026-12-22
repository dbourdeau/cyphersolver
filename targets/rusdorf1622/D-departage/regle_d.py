import json,collections,re,sys
R="/Users/bdudout/Documents/cypher/dechiffrements-europe/rusdorf-clm10421/"
K=json.load(open(R+'B-mesure-cle/cle-etendue.json'))['lettres']
P=json.load(open(R+'C-lecture/positions.json'))
S=collections.OrderedDict()
for p in P: S.setdefault(p['serie'],[]).append(p)
OPEN={9,25,30,33,47,50,88,94,103}
# id : liste de (serie, indices de colonnes toutes confondues) ; mode R : (serie, indice cible)
RK=dict(R01=(3,4),R02=(4,7),R03=(8,0),R05=(12,4),R06=(13,1),R07=(13,5),R08=(14,1),R09=(18,0),R10=(23,0),R12=(30,0),R14=(34,0),R15=(37,1),R21=(56,4),R23=(63,4),R24=(63,7),R25=(64,1),R27=(69,3),R28=(69,4),R29=(72,1),R30=(80,3),R31=(80,9),R32=(83,2))
GR=dict(G04=[9,10],G11=[25],G13=[33],G16=[43],G17=[46],G18=[47],G19=[48],G20=[50],G22=[60,61],G26=[65],G33=[85],G34=[88],G35=[94],G36=[103])
cl=lambda t:set() if t is None else {x.strip('?~M') for x in t.split('|')}
def cand(p): return cl(p['A'])|cl(p['B'])|({p['num']} if p['num'] else set())
log=[];extra=collections.Counter()
def juge(p,c,i,ouvert):
    av=(p['A'],p['B'],p['accord'])
    if c!='-' and ('?' in c or not re.fullmatch(r'\d+',c)): e='douteux'
    elif p['accord']:
        if not ouvert: e='(accord, non rejuge)'
        elif c==p['num']: e='confirme'
        else: p['accord']=False;e='ACCORD PERDU'
    elif c=='-':
        if p['A'] is None or p['B'] is None: p['suppr']=True;e='supprimee'
        else: e='sans changement'
    elif c in cl(p['A'])|cl(p['B']): p['accord']=True;p['num']=c;e='DEPARTAGE'
    else: e='sans changement'
    log.append((i,f"S{p['serie']}",*map(str,av),c,e))
if len(sys.argv)>1:
    C=dict(l.rstrip('\n').split('|',1) for l in open(sys.argv[1]) if '|' in l and l[0] in 'RG')
    for i,(s,k) in RK.items():
        a,t,z=[x.strip() for x in C[i].split('|')[:3]];v=S[s];ok=s in(18,30)
        if k>0 and a in cand(v[k-1]): ok=True
        if k+1<len(v) and z in cand(v[k+1]): ok=True
        if ok: juge(v[k],t,i,s in OPEN)
        else: log.append((i,f"S{s}",v[k]['A'],v[k]['B'],v[k]['accord'],t,'CALAGE REFUSE'))
    for i,ss in GR.items():
        v=[p for s in ss for p in S[s] if p['num']!='1911'];c=re.findall(r'\d+\??|\?+',C[i].split('|')[0])
        n,m=len(v),len(c);D=[[0]*(m+1) for _ in range(n+1)]
        co=lambda x,y:0 if c[y-1].strip('?') in cand(v[x-1]) else .9
        for x in range(n+1):
            for y in range(m+1): D[x][y]=x+y if not x or not y else min(D[x-1][y-1]+co(x,y),D[x-1][y]+1,D[x][y-1]+1)
        x,y=n,m;o=[]
        while x or y:
            if x and y and abs(D[x][y]-D[x-1][y-1]-co(x,y))<1e-9: x-=1;y-=1;o.append((x,c[y]))
            elif x and abs(D[x][y]-D[x-1][y]-1)<1e-9: x-=1;o.append((x,'-'))
            else: y-=1;extra[ss[-1]]+=1;log.append((i,f'S{ss[-1]}','','','',c[y],'VU PAR C SEUL'))
        for x,w in o[::-1]: juge(v[x],w,i,v[x]['serie'] in OPEN)
rd=lambda f:{int(l.split('|')[0]):l.rstrip('\n').split('|')[1] for l in open(R+'C-lecture/'+f)}
A,B=rd('L1.txt'),rd('L2.txt')
def mots(t,g):
    r=[];i=j=0
    for w in t.split():
        u=''.join(ch for q,ch in enumerate(w) if i+q in g);i+=len(w)
        if u: r.append((j,j+len(u),u));j+=len(u)
    return r,i
tot=collections.Counter();W=collections.Counter();nm=[0,0];out=[]
for s,q in S.items():
    v=[p for p in q if p['lettre']]
    if not v: continue
    g={i for i,p in enumerate(v) if not p.get('suppr')};ps=[v[i] for i in sorted(g)]
    a,na=mots(A[s],g);b,nb=mots(B[s],g);assert na==nb==len(v)
    nm[0]+=sum(set(w[2])!={'-'} for w in a);nm[1]+=sum(set(w[2])!={'-'} for w in b)
    st=['O']*len(ps)
    for w in a:
        if w in b:
            for i in range(w[0],w[1]):
                c=w[2][i-w[0]]
                if c in '_-': continue
                st[i]='S' if ps[i]['accord'] and K.get(ps[i]['num'])==c else 'P'
    for x in st: tot[x]+=1
    tot['O']+=extra[s];e=[]
    for w in a:
        if set(w[2])=={'-'}: continue
        z=st[w[0]:w[1]];x='O' if 'O' in z or extra[s] else 'P' if 'P' in z else 'S';W[x]+=1;e.append(w[2]+':'+x)
    out.append(f"{ps[0]['vue'] if ps else '-'}\tS{s}\t{''.join(st)}\t{' '.join(e)}")
M=max(nm);W['O']+=M-sum(W.values());N=sum(tot.values());co=sum(not p['lettre'] for p in P)
r=dict(positions=N,pos_SPO=[tot[x] for x in 'SPO'],mots=M,mots_SPO=[W[x] for x in 'SPO'],pos_lues=round((tot['S']+tot['P'])/N,4),mots_lus=round((W['S']+W['P'])/M,4),codes=co,
 strict_surs=f"{W['S']}/{M+co}={W['S']/(M+co):.4f}",strict_surs_probables=f"{W['S']+W['P']}/{M+co}={(W['S']+W['P'])/(M+co):.4f}")
print(json.dumps(r))
if len(sys.argv)>1:
    json.dump(r,open('resultat-D.json','x'),indent=1)
    open('lecture-D.tsv','x').write('vue\tserie\tpositions\tmots\n'+'\n'.join(out)+'\n')
    open('journal-D.tsv','x').write('id\tserie\tA\tB\taccord_avant\tC\teffet\n'+'\n'.join('\t'.join(map(str,l)) for l in log)+'\n')
    print(*[l for l in log if l[-1] not in('confirme','(accord, non rejuge)')],sep='\n');print('\n'.join(out))
