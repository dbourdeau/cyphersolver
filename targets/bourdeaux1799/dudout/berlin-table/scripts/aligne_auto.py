import sys,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mesure_berlin import GR,norm,charge
# aligne_auto.py TABLE CHIFFRE CLAIR LETTRE > alignements/LETTRE-align.tsv   (développement, PREREG-BERLIN)
# Décode avec TABLE (affixes 'x-'/'-x' assemblés, '<nul>' sauté), LCS mots décodés / mots du clair (normalisés comme la mesure).
# Mot décodé apparié = ancre : chacun de ses groupes atteste sa valeur (HIGH).
# Entre deux ancres : si autant de mots décodés que de mots du clair et que chaque mot décodé est UN seul groupe, appariement 1:1
#  (valeur = mot du clair) : HIGH si trou de 1, MED si 2-3, LOW au-delà (LOW ignoré par la table). Sinon rien.
def groupes(p):
    G=[]
    for l in open(p,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        q=l.split('#')[0].split(); pg=q[0] if q and not q[0].startswith('L') and not GR.match(q[0]) else ''
        ln=next((t for t in q if re.match(r'^L\d+$',t)),'')
        for t in q:
            m=GR.match(t)
            if m and t!=pg: G.append((pg,ln,m.group(1)+m.group(2),'?' in t))
    return G
def clair(p):
    t=open(p,encoding='utf-8').read().split('\n#FIN-ENTETE\n')[-1]
    t=re.sub(r'[=\-]\s*\n\s*','',t); t=re.sub(r'\[barré:[^\]]*\]','',t); t=re.sub(r'[{}?]','',t)
    return [(x,norm(x)) for x in re.findall(r"[\wÀ-ÿ]+",t) if norm(x)]
def mots(T,G):
    W=[]; cur=None
    for i,(pg,ln,c,dq) in enumerate(G):
        v=T.get(c)
        if v=='<nul>': continue
        if v is None: v='#'
        l=v.startswith('-'); r=v.endswith('-'); core=v.strip('-')
        if cur is not None and (l or cur['r']): cur['g'].append(i); cur['s']+=core; cur['r']=r
        else:
            if cur: W.append(cur)
            cur={'g':[i],'s':core,'r':r}
    if cur: W.append(cur)
    for w in W: w['n']=None if '#' in w['s'] else norm(w['s'])
    return W
def lcs_pairs(a,b):
    n,m=len(a),len(b); D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n-1,-1,-1):
        for j in range(m-1,-1,-1):
            D[i][j]=D[i+1][j+1]+1 if a[i] is not None and a[i]==b[j] else max(D[i+1][j],D[i][j+1])
    i=j=0; P=[]
    while i<n and j<m:
        if a[i] is not None and a[i]==b[j]: P.append((i,j)); i+=1; j+=1
        elif D[i+1][j]>=D[i][j+1]: i+=1
        else: j+=1
    return P
if __name__=='__main__':
    T=charge(sys.argv[1]); G=groupes(sys.argv[2]); C=clair(sys.argv[3]); W=mots(T,G)
    P=lcs_pairs([w['n'] for w in W],[c[1] for c in C]); rows=[]
    for i,j in P:
        for g in W[i]['g']: rows.append((g,T[G[g][2]],'HIGH','ancre « %s »'%C[j][0]))
    bounds=[(-1,-1)]+P+[(len(W),len(C))]
    for (i0,j0),(i1,j1) in zip(bounds,bounds[1:]):
        gw=W[i0+1:i1]; gc=C[j0+1:j1]
        if not gw or len(gw)!=len(gc) or (i0==-1 or i1==len(W)): continue
        if any(len(w['g'])!=1 for w in gw): continue
        conf='HIGH' if len(gw)==1 else 'MED' if len(gw)<=3 else 'LOW'
        for w,c in zip(gw,gc): rows.append((w['g'][0],c[0],conf,'trou 1:1 de %d'%len(gw)))
    print('pos\tpage\tligne\tcode\tvaleur\tconfiance\tnote')
    for g,v,cf,nt in sorted(rows):
        pg,ln,c,dq=G[g]
        print('%d\t%s\t%s\t%s\t%s\t%s\t%s'%(g+1,pg,ln,c+('?' if dq else ''),v,cf,nt))
