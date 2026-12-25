"""Copies de Wien 1625 -> lignes (page, clair, groupes). Chiffres barres (entre parentheses) = nuls, otes ; groupes coupes recolles et mis a la ligne ou ils commencent."""
import re
def groupes(lignes):
    """lignes de nombres brutes -> liste de listes de (groupe, douteux). '=' et '!' ecartes (None garde la place)."""
    out=[];att=None
    for l in lignes:
        l=re.sub(r'\[barre[^\]]*\]',' ',l);l=re.sub(r'\[au-dessus:([^\]]*)\]',r' \1 ',l)
        l=re.sub(r'\(([^)]*)\)','',l).replace('„',' ').replace('-',' ')
        cur=[]
        for x in l.split():
            if x.startswith('~'):
                if att is not None:
                    lst,k=att;lst[k]=(lst[k][0]+x.strip('~').rstrip('!'),False);att=None
                    if x.endswith('~') and len(x)>1: pass
                continue
            if x.startswith('=') or x.endswith('!'): cur.append((None,True));continue
            if x.endswith('~'): cur.append((x[:-1],False));att=(cur,len(cur)-1);continue
            cur.append((x,False))
        out.append(cur)
    return [[(g if g and re.fullmatch(r'\d{4}',g) else None,g) for g,_ in r] for r in out]
def paires(f):
    P=[];pg=None
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if not l.strip() or l[0]=='#': continue
        if l[0]=='@': pg=l[1:].strip();continue
        a,b=l.rsplit('|',1);a=re.sub(r'\[barre[^\]]*\]',' ',a);a=re.sub(r'\[au-dessus:([^\]]*)\]',r' \1 ',a)
        P.append([pg,'' if a.strip()=='-' else a.strip(),b])
    for p,g in zip(P,groupes([p[2] for p in P])): p[2]=g
    return P
def nombres(f):
    L=[];pg=None
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if not l or l[0]=='#': continue
        if l[0]=='@': pg=l[1:].strip();continue
        L.append([pg,l])
    for p,g in zip(L,groupes([p[1] for p in L])): p[1]=g
    return L
