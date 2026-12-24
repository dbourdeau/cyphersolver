import re,math
import os; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','work')+'/'
def lines():
    out=[]
    for l in open(R+'chiffre_gele.txt',encoding='utf8'):
        l=l.strip()
        if not l: continue
        p,n,rest=l.split(' ',2) if l.count(' ')>=2 else (l.split(' ')+[''])[:3]
        out.append((p,int(n),rest))
    return out
def toks(rest):
    rest=re.sub(r'\[x:[^\]]*\]','',rest); rest=rest.replace('(.....)','')
    t=[];
    for w in re.split(r'(\{[^}]*\})',rest):
        if w.startswith('{'): t.append(('W',w[1:-1])); continue
        for g in w.split():
            g=g.replace('^','').replace('?','')
            if g: t.append(('C',g))
    return t
def stream(p0,l0,p1,l1):
    """tokens from (page p0 line l0) to (p1,l1) inclusive, ordered as file"""
    L=lines(); out=[]; on=False
    for p,n,r in L:
        if (p,n)==(p0,l0): on=True
        if on: out+= [(p,n,k,v) for k,v in toks(r)]
        if (p,n)==(p1,l1): break
    return out
def norm(s):
    s=re.sub(r'\[x:[^\]]*\]','',s); s=s.replace('^',' ').replace('(?)','').replace('[...]',' ')
    s=s.lower().replace('ñ','n').replace('ÿ','y').replace('ij','y').replace('j','i').replace('y','i').replace('v','u')
    s=s.replace('é','e').replace('æ','ae')
    s=re.sub(r'[^a-z\s]',' ',s)
    return s.split()
def cls(g):
    if re.fullmatch(r'\d+',g): return 'S' if int(g)<100 else 'B'
    if re.fullmatch(r'[a-z]',g): return 'S'
    return 'B'
