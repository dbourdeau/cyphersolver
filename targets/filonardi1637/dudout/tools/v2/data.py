# Chargement des paires chiffré ↔ déchiffrement d'époque (construction de la clé v2)
import re,os,unicodedata
MS=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCR='/private/tmp/claude-502/-Users-bdudout-Documents-CyberRisk-CyberRisk/48b5b555-43ba-4dab-b206-39e14df98bcc/scratchpad/carp'
def norm(x):
    x=re.sub(r'\{barré ?:[^}]*\}','',x); x=re.sub(r'\{interligne ?:[^}]*\}','',x)
    x=x.replace('(?)','').replace('[','').replace(']','').replace('…','').lower()
    x=''.join(c for c in unicodedata.normalize('NFD',x) if not unicodedata.combining(c))
    x=x.replace('j','i').replace('v','u')
    return re.sub(r'[^a-z]','',x)
def cipher_lines(path,prefix):
    seen=set(); out=[]
    for line in open(path,encoding='utf-8'):
        m=re.match(r'^('+prefix+r'\.\d\d)\t(.*)$',line.rstrip('\n'))
        if not m: continue
        lid,t=m.groups()
        if lid in seen or re.match(r'^\d{1,3}( chiffres|$|\s*\()',t): continue
        seen.add(lid); out.append(t)
    return out
def cipher_segments(paths_prefixes):
    """liste alternée ('N',chiffres) / ('C',clair)"""
    segs=[['N','']]
    for p,pre in paths_prefixes:
        for t in cipher_lines(p,pre):
            t=re.sub(r'\[sus:(\d+)\]',r'\1',t); t=re.sub(r'\[barré:[^\]]*\]','',t); t=re.sub(r'\[[^\]]*\]','',t)
            t=re.sub(r'\{([^|}]*)\|[^}]*\}',r'\1',t)
            for part in re.split(r'(«[^»]*»)',t):
                if part.startswith('«'):
                    if segs[-1][0]=='C': segs[-1][1]+=' '+part[1:-1]
                    else: segs.append(['C',part[1:-1]])
                else:
                    d=re.sub(r'[^0-9]','',part)
                    if not d: continue
                    if segs[-1][0]=='N': segs[-1][1]+=d
                    else: segs.append(['N',d])
    return [tuple(s) for s in segs if s[1]]
def plain(path,prefix):
    return norm(' '.join(l.split('\t',1)[1] for l in open(path,encoding='utf-8') if re.match(r'^'+prefix+r'\.\d\d\t',l)))
def split_plain(P,anchors):
    """coupe le clair aux ancres (clair du chiffré) ; renvoie les morceaux entre ancres"""
    out=[];pos=0
    for a in anchors:
        a=norm(a); i=P.find(a,pos)
        if i<0:
            # ancre approx : cherche les 12 premières lettres
            i=P.find(a[2:14],pos)
            if i>=0: i-=2
            
            if i<0: raise ValueError('ancre introuvable '+a)
        out.append(P[pos:i]); pos=i+len(a)
    out.append(P[pos:]); return out
def pairs_construction():
    """[(nom, chiffres_avec_6, clair_normalisé, mode)] ; mode 'g' global, 's' semi-global (début/fin libres côté chiffré)"""
    R=[]
    # f.92 -> 93r (flux gelé v1, 4 segments, holdout v1 inclus désormais)
    s=open(os.path.join(SCR,'stream.txt')).read().split('|')
    T=' '.join(l.split('\t',1)[1].strip() for l in open(os.path.join(MS,'transcription','CLAIR-f93r-v1.txt'),encoding='utf-8') if l.startswith('93r'))
    a=T.index('del 1592'); b=T.index('come avvisai'); cc=T.index('con la recusatione'); d=T.index('del 1572')
    p=[T[:a],T[a+8:b],T[cc+6:d],T[d+8:]]
    for i in range(4): R.append(('f92.%d'%i,s[i],norm(p[i]),'g'))
    # f.87 -> 88r (référence abrégée, commence en cours de phrase)
    sg=cipher_segments([(os.path.join(MS,'test-f87','C_f87r.txt'),'87r'),(os.path.join(MS,'test-f87','D_f87v.txt'),'87v')])
    N=[x for k,x in sg if k=='N']
    R.append(('f87',N[0],plain(os.path.join(MS,'test-f87','CLAIR-f88r-v1.txt'),'88r'),'s'))
    # f.174r -> 174v
    sg=cipher_segments([(os.path.join(MS,'construction-f174','T_f174r.txt'),'174r')])
    N=[x for k,x in sg if k=='N']; C=[x for k,x in sg if k=='C']
    P=plain(os.path.join(MS,'construction-f174','CLAIR-f174v-v1.txt'),'174v')
    parts=split_plain(P,C)
    for i,(n,pp) in enumerate(zip(N,parts)): R.append(('f174.%d'%i,n,pp,'g'))
    return R
if __name__=='__main__':
    for n,c,p,m in pairs_construction(): print(n,len(c),len(c.replace('6','')),len(p),round(len(c.replace('6',''))/max(1,len(p)),2),p[:50])
