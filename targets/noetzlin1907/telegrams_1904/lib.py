import re,unicodedata,csv
def sa(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
def mots(s):
    s=sa(s); s=re.sub(r'(\d)[.,](?=\d{3})',r'\1',s)
    s=re.sub(r'\.\)|\.',' point ',s)
    return re.findall(r'[a-z0-9]+',s)
def acc(a,b):
    if a==b: return True
    if a.isdigit() or b.isdigit(): return False
    k=min(len(a),len(b))
    return k>=4 and a[:max(4,k-2)]==b[:max(4,k-2)]
def cle(p):
    K={}
    for l in open(p,encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        c,v,pg,kind=l.rstrip('\n').split('\t')
        vals=[re.sub(r'×\d+$','',x.strip()) for x in v.split(' | ')]
        vv=[]
        for x in vals:
            m=mots(x)
            # valeur : la ponctuation finale d'une ligne de liste n'est pas une valeur, sauf si elle est seule
            while len(m)>1 and m[-1]=='point': m.pop()
            if m: vv.append(tuple(m))
        K[c]=(vv,kind)
    return K
def chiffre(p):
    C={};G={};cur=None
    for l in open(p,encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        if l.startswith('='):
            a=[x.strip() for x in l[1:].split('|')]; cur=a[0]; G[cur]=a; C[cur]=[]; continue
        for w in re.sub(r'[|"]',' ',l).split(): C[cur].append(sa(w).replace('[c]','c'))
    return C,G
def clair(p):
    T={};cur=None
    for l in open(p,encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        if l.startswith('='): cur=l[1:].strip(); T[cur]=''; continue
        T[cur]+=' '+re.sub(r'-\s*\|\s*','',l.strip()).replace('|',' ')
    return T
def listes(p):
    L={}
    for l in open(p,encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        pc,pg,c,v=l.rstrip('\n').split('\t'); L.setdefault(pc,[]).append((pg,c,v))
    return L
def positions(val,t):
    n=len(val); return [j for j in range(len(t)-n+1) if all(acc(val[k],t[j+k]) for k in range(n))]
def aligne(seq,m):
    # seq : pour chaque mot de code, liste de (debut,fin) ; maximise le nombre d'accords dans l'ordre
    best=[0]*(m+1)
    for sp in seq:
        if not sp: continue
        up=[(e,best[s]+1) for s,e in sp]
        for e,v in up:
            j=e
            while j<=m and best[j]<v: best[j]=v; j+=1
    return best[m]
