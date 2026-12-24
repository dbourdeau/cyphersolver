# mesure.py ecarts  A B           : lignes ou deux copies different (a donner a l'arbitre)
# mesure.py fusion  A B ARBITRE   : copie retenue (accord, sinon ligne de l'arbitre)
# mesure.py code    CLE CHIFFRES  : meme code ? (nombres seuls)
# mesure.py mesure  CLE CHIFFRES GLOSES [tirages]
# Placement et partage des mots : memes regles que suite-074/outils/comparer.py.
import sys,re,unicodedata,random,functools,difflib,math
def no(s): return re.sub('[^a-z?]','',unicodedata.normalize('NFD',s.lower().replace('œ','oe')).encode('ascii','ignore').decode())
def mots(t): return [x for x in (no(w) for w in re.split(r"[\s'’.,;:!=()\-]+",t)) if x]
def lire(f):
    o={}
    for l in open(f):
        m=re.match(r'(\d+[gd])[._](\d+): ?(.*)',l.strip())
        if m: o[m[1]+'.'+m[2]]=re.sub(r'(?<![A-Za-z])([A-Z])[. ]{1,2}(?=\d)',r'\1',m[3].split('#')[0].strip())
    return o
def cle(f): return {r[0]:r for r in (l.rstrip('\n').split('\t') for l in open(f)) if len(r)>3 and r[1] in 'ABC' and len(r[1])==1}
GR=r"[A-Z]?\d[\d?]*|\?+\d[\d?]*"
UN=rf"(?:{GR})(?:-(?:{GR}|\?|[a-zéè]{{1,3}}(?![^\W\d_])))*-?"
def unites(l,gl):
    """[(type, elements, mots)] ; type N ou W"""
    out=[]
    l=re.sub(r"\[([^\]]*)\]\{([^}]*)\}",lambda m:re.sub(UN,lambda u:u[0]+'{@}',m[1]).replace('{@}','{'+m[2]+'}',1),l) if gl else l
    for m in re.finditer(rf"({UN})\.?\s*(?:\{{([^}}]*)\}})?|([^\W\d_]+)|([;:!])",l):
        if m[1]: out.append(('N',[e for e in m[1].split('-') if e],m[2],m[1].endswith('-')))
        elif m[3]: out.append(('W',[no(m[3])],None,False))
    return out
def forme(l): return re.sub(r'[\s.,;:]+',' ',l.replace('’',"'")).strip()
c=sys.argv[1]
if c in('ecarts','fusion'):
    a,b=lire(sys.argv[2]),lire(sys.argv[3]);r=lire(sys.argv[4]) if c=='fusion' else {}
    for k in sorted(set(a)|set(b)):
        ok=forme(a.get(k,''))==forme(b.get(k,'')) and k in a and k in b
        if c=='ecarts' and not ok: print(k)
        if c=='fusion': print(k+': '+(a[k] if ok else r[k]))
    sys.exit()
K=cle(sys.argv[2]);ch=lire(sys.argv[3])
if c=='code':
    n=[e for k in ch for u in unites(ch[k],0) if u[0]=='N' for e in u[1] if re.fullmatch(r'[A-Z]?\d+',e)]
    h=sum(e in K for e in n);p=len([x for x in K])/1335
    q=sum(math.comb(len(n),i)*p**i*(1-p)**(len(n)-i) for i in range(h,len(n)+1))
    mx=max(int(re.sub(r'\D','',e)) for e in n)
    print('nombres',len(n),'distincts',len(set(n)),'maximum',mx,'; dans la cle',h,round(h/len(n),3),'p',f'{q:.2g}')
    print('MEME CODE' if mx<=1400 and h/len(n)>=.2 and q<.001 else 'NON ETABLI');sys.exit()
gl=lire(sys.argv[4]);N=int(sys.argv[5]) if len(sys.argv)>5 else 5000
runs=[[]];suite=False;reste=''
for k in sorted(ch):
    A=unites(ch[k],0);G=[u for u in unites(gl.get(k,''),1) if u[0]=='N']
    ea=[(e,i) for i,u in enumerate(A) if u[0]=='N' for e in u[1]];eg=[(e,i) for i,u in enumerate(G) for e in u[1]]
    but={}   # groupe des gloses -> premier groupe des chiffres
    for t,a1,a2,b1,b2 in difflib.SequenceMatcher(None,[x[0] for x in ea],[x[0] for x in eg],False).get_opcodes():
        if t=='equal' or (t=='replace' and a2-a1==b2-b1):
            for x,y in zip(range(a1,a2),range(b1,b2)): but.setdefault(eg[y][1],ea[x][1])
    m={};perdu=0
    for j,u in enumerate(G):
        if u[2] is None: continue
        if j in but: m.setdefault(but[j],[]).append(u[2])
        else: perdu+=1
    if perdu: print('groupes de gloses non places',k,perdu)
    for i,u in enumerate(A):
        if u[0]=='W': runs.append([]);suite=False;continue
        t=m.get(i);w=None
        if t is not None:
            t=' '.join(t);w=mots(t)
        if suite and runs[-1]:
            v=runs[-1][-1];v[0].extend(u[1])
            if w is not None: v[1]=(v[1] or [])+w
        else: runs[-1].append([list(u[1]),w,''])
        if t is not None: runs[-1][-1][2]=t
        suite=u[3]
    # mot coupe en fin de ligne : recolle au premier mot de la ligne suivante
    # (fait plus bas, sur la suite entiere)
segs=[];hors=0
for r in runs:
    it=[];pl=[];colle=False
    for e,w,t in r:
        if w is None or any('?' in x for x in w): hors+=1;colle=False;continue
        it.append(e)
        for q,x in enumerate(w):
            if q==0 and colle and pl: pl[-1]+=x
            else: pl.append(x)
        if w: colle=bool(re.search(r'[-=]\s*$',t))
    if it: segs.append((it,pl))
def eg_(v,s): return v==s or (v in('d','de') and s in('d','de'))
def mot(parts,s):
    @functools.lru_cache(None)
    def f(k,p):
        if k==len(parts): return (0,()) if p==len(s) else (-9,())
        b=(-9,())
        for e in range(p+1,len(s)-(len(parts)-k-1)+1):
            z=s[p:e];o=bool(parts[k][1]) and eg_(parts[k][1],z);r=f(k+1,e)
            v=r[0]+(1 if o else 0)
            if r[0]>-5 and v>b[0]: b=(v,((parts[k][0],z,o),)+r[1])
        return b
    return f(0,0)
memo={}
def aligner(V):
    out=[]
    for it,pl in segs:
        L=[tuple((p,V.get(p)) if re.search(r'\d|\?',p) else ('=',no(p)) for p in x) for x in it]
        n,m=len(L),len(pl);T=[[None]*(m+1) for _ in range(n+1)];T[0][0]=(0,())
        def met(a,b,v,h):
            if T[a][b] is None or T[a][b][0]<v: T[a][b]=(v,h)
        for a in range(n+1):
            for b in range(m+1):
                if T[a][b] is None: continue
                s,h=T[a][b]
                if b<m: met(a,b+1,s-.6,h)
                if a<n:
                    met(a+1,b,s-.6,h+tuple((p,'',False) for p,_ in L[a]))
                    for k in range(1,min(4,m-b)+1):
                        key=(L[a],tuple(pl[b:b+k]))
                        if key not in memo: memo[key]=mot(L[a],''.join(pl[b:b+k]))
                        u=memo[key]
                        if u[0]>=0: met(a+1,b+k,s+u[0]-.3*(k-1),h+u[1])
        out.append([x for x in T[n][m][1] if x[0]!='='])
    return out
V={x:no(K[x][2]) for x in K}
def compte(al,f):
    r=[x for s in al for x in s if f(x[0])]
    return sum(x[2] for x in r),len(r)
al=aligner(V)
for (it,pl),s in zip(segs,al): print('  ',' '.join(pl),' <= ',' '.join(f"{a}[{K[a][2]+'|'+K[a][1] if a in K else '-'}]{'=' if o else '/'}{z}" for a,z,o in s))
print('suites',len(segs),'; groupes',sum(len(i) for i,_ in segs),'; hors compte (sans mot ou illisible)',hors)
for t,f in [('grade '+g,lambda x,g=g:x in K and K[x][1]==g) for g in 'ABC']+[('A+B sans les noms',lambda x:x in K and K[x][1] in 'AB' and not x[0].isalpha()),('A+B+C',lambda x:x in K)]:
    a,n=compte(al,f);u={x[0] for s in al for x in s if f(x[0])};ok={x for x in u if all(y[2] for s in al for y in s if y[0]==x)}
    print(t,': places',a,'/',n,round(a/n,3) if n else '-','; nombres distincts',len(ok),'/',len(u))
f=lambda x:x in K and K[x][1] in 'AB'
a,n=compte(al,f)
print('MESURE A+B',a,'/',n,round(a/n,3) if n else '-')
random.seed(20261224);t1=[];pre={x[0] for s in al for x in s};pool=sorted(set(K)&pre)
for _ in range(N if n else 0):
    q=[V[x] for x in pool];random.shuffle(q);U=dict(V);U.update(zip(pool,q))
    t1.append(compte(aligner(U),f)[0]/n)
    if len(memo)>400000: memo.clear()
if t1:
    print('temoins',N,'cles melangees : moyenne',round(sum(t1)/N,3),'maximum',round(max(t1),3))
    s=a/n;print('VERDICT','TROP COURT' if n<10 else 'TROP PEU POUR VALIDER' if n<25 else 'REUSSI' if s>=.85 and s>=max(t1)+.3 else 'ECHEC')
