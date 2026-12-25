import re,math,random,collections
def lire(p):
    d={}
    for l in open(p,encoding='utf-8'):
        m=re.match(r'(L\d\d)\s+(.*)',l)
        if not m: continue
        s=re.sub(r'\((.)(\|.)+\)',r'\1',m[2])      # doute : premier choix
        s=s.replace('[9?]','9').replace('[??]','?').replace('[?]','')
        s=s.replace('~','')                        # traits de redoublement ignores
        s=s.replace('LL.','')                      # abreviation hors cle
        s=re.sub(r'[ 0+.;\-]','',s)                # 0 et + : hors cle (separateurs supposes)
        d[m[1]]=s.lower()
    return d
def norm(t):
    t=t.lower()
    for a,b in (('ä','ae'),('ö','oe'),('ü','ue'),('ß','ss')): t=t.replace(a,b)
    return re.sub('[^a-z]','',t)
class LM:
    def __init__(s,p):
        t=norm(open(p,encoding='utf-8',errors='ignore').read())
        s.c3=collections.Counter(t[i:i+3] for i in range(len(t)-2)); s.c2=collections.Counter(t[i:i+2] for i in range(len(t)-1))
        s.lp={}
    def p(s,g):
        if g not in s.lp: s.lp[g]=math.log((s.c3[g]+.1)/(s.c2[g[:2]]+2.6))
        return s.lp[g]
    def score(s,t):   # moyenne log-prob par trigramme ; '?' coupe
        v=[s.p(t[i:i+3]) if '?' not in t[i:i+3] else -8 for i in range(len(t)-2)]
        return sum(v)/len(v)
def appl(k,t): return ''.join(k.get(c,'?') for c in t)
AZ='abcdefghijklmnopqrstuvwxyz'
