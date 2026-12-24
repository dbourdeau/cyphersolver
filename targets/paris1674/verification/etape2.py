# Applique REGLE-3.md §2-§6 : écrit nombres-fixes.tsv
from aligner import *
import re
A,B,C=load('A'),load('B'),load('C')
Dl=collections.OrderedDict()
barre=set()
for f in sorted(glob.glob('suite-D-L?.txt')):
    for l in open(f,encoding='utf8'):
        m=re.match(r'\s*(00\d\d[a-z]?)\s+(L\d+)[a-z]?\s+(.*)',l)
        if not m: continue
        s=re.sub(r'\{peut-être barré\s*:\s*(\d{3})[^}]*\}',r' \1~ ',m[3]); s=re.sub(r'\{(barr|repass|soulign|trait|rejet|écrit|sous|en fin|position)[^}]*\}','',s)
        s=re.sub(r'\?\[[^\]]*\]','?',s); s=re.sub(r'\[(?!\.\.\.)[^\]]*\]|\([^)]*\)','',s); s=re.sub(r'\{[^}]*?:\s*([^}]*)\}',r' \1 ',s)
        # rejets de fin de ligne : D les note sous la ligne suivante, sa propre remarque de position dit laquelle ils finissent
        lig={('0076','L04b'):'L03',('0076','L05b'):'L04',('0076','L22b'):'L21'}.get((m[1],re.match(r'\s*\S+\s+(L\d+[a-z]?)',l)[1]),m[2])
        for x in re.findall(r'(?<!\d)\d{3}[?~]?(?!\d)',s):
            if x[:3]!='100': Dl.setdefault((m[1],lig),[]).append(x.replace('~','?'))
o=open('nombres-fixes.tsv','w'); o.write('piece\tligne\trang\tA\tB\tC\tD\tfixe\tvaleur\tcas\n'); T=collections.Counter()
dem=[l.split('\t')[:2] for l in open('lignes-D.tsv')][1:]
for pc in A:
    b,_=ordre(A[pc],B[pc]); c,_=ordre(A[pc],C[pc]); d=[None]*len(A[pc])
    # D aligné sur la page entière (lignes relevées seulement), pour remettre les nombres rejetés à leur place
    ls=[n for p,n in dem if p==pc]; idx=[i for i,(l,_) in enumerate(A[pc]) if re.sub(r'(L\d+)[a-z]',r'\1',l) in ls]
    t=[(n,x) for (p,n),v in Dl.items() if p==pc for x in v]
    r,ex=ordre([A[pc][i] for i in idx],t)
    for i,k in zip(idx,r): d[i]=k[1] if k else '-'
    if ex or None in r: print('ecart D',pc,[A[pc][i] for i,k in zip(idx,r) if k is None],ex)
    for i,(n,x) in enumerate(A[pc]):
        y=b[i][1] if b[i] else '-'; z=c[i][1] if c[i] else '-'; w=d[i] or ''
        emb=x[:3]==y[:3]==z[:3] and '?' not in z and not('?' in x and '?' in y)
        if emb and (not w or w==x[:3]): fx,v,k='oui',x[:3],'unanime'+(' + D' if w else '')
        elif emb: fx,v,k='non',x[:3],'unanime, D autre ou douteux'
        else:
            ac=[u for u in (x,y,z) if u[:3]==w[:3]]
            if w and '?' not in w and len(ac)>=2 and any('?' not in u for u in ac): fx,v,k='oui',w[:3],'arbitre'
            else: fx,v,k='non',x[:3],'non tranche'
        T[k]+=1; o.write('\t'.join([pc,n,str(i),x,y,z,w or '.',fx,v,k])+'\n')
print(dict(T))
