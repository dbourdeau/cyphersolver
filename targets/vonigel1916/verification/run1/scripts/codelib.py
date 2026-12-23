import re
def toB(g):
    """group (either system) -> (kind, serial). word 1..10999, geo N=92000..97999, num 98000.."""
    g=g.strip('?')
    if not g.isdigit(): return None
    return g
def A(g):
    g=g.strip('?')
    if not g.isdigit(): return None
    if len(g)<3: return None
    pg=int(g[-2:]); s=int(g[:-2])
    if len(g)<=4:      # leading zero dropped, only pages 7-9
        pg=int(g[-1]); s=int(g[:-1])
        if pg<7: return None
    if pg<=61:
        lo=(pg-7)*200+1; hi=lo+199
        for t in range(0,12):
            n=t*1000+s
            if lo<=n<=hi: return ('w',n)
        return ('bad',g)
    best=min((abs(55.5+((t*1000+s)/200)-pg),t) for t in range(2,9))
    N=90000+best[1]*1000+s
    if best[0]>1.6: return ('bad',g)
    return ('n',N-98000) if N>=98000 else ('g',N)
def B(g):
    g=g.strip('?')
    if not g.isdigit(): return None
    if len(g)==4: return ('w',int(g))
    if len(g)==5 and g[0]=='9':
        n=int(g)
        if n<92000: return ('w',n-90000+9000)
        if n<98000: return ('g',n)
        return ('n',n-98000)
    return ('bad',g)
SYS={'192a':A,'192b':A,'215a':A,'215b':A,'245':A,'335':B,'2565':B,'2493':B,'292':B,'194':B}

LEMMA={'gebeten':'bittf','geschickt':'geschickt','entstanden':'entstehen','gestellt':'stellt','gewesen':'gewesen','worden':'worden','im Auftrage (I.A.)':'imauf','im Besonderen':'imbes','Kaliber':'kalib','Bezug (mit Bezug auf)':'bezug','als':'als','U (U-Boot, glossed Tauch-)':'u','Luftschiff (Zeppelin)':'luftschiff','Kolon (:)':'kolon','Frieden(sbetrieb)':'frieden','Haupt(mann)':'haupt','klein(er)':'klein','Abschrift/Copie':'abschrift','Wunsch/Aufforderung':'wunsch','geladen':'laden','eingegangen':'eingehen','eingetroffen':'eintreffen','K.N.St. (Kriegsnachrichtenstelle)':'kriegsn','Ew.':'ew'}
def norm(v,mode):
    v=LEMMA.get(v,v).lower().replace('ß','ss')
    t={'a':(('ä','a'),('ö','o'),('ü','u')),'e':(('ä','ae'),('ö','oe'),('ü','ue'))}[mode]
    for a,b in t: v=v.replace(a,b)
    return ''.join(ch for ch in v if ch.isalpha())
def le(a,b): return any(norm(a,m)<=norm(b,n) for m in 'ae' for n in 'ae')
def lis(vals):
    """longest non-decreasing subsequence (alphabetical) of a list of values; returns index list"""
    n=len(vals); L=[1]*n; P=[-1]*n
    for i in range(n):
        for j in range(i):
            if L[j]+1>L[i] and le(vals[j],vals[i]): L[i]=L[j]+1; P[i]=j
    i=max(range(n),key=lambda k:L[k]); out=[]
    while i>=0: out.append(i); i=P[i]
    return out[::-1]
