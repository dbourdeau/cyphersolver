import re,unicodedata,math,random,collections,sys
def parse(path):
    R={}
    for l in open(path,encoding='utf8'):
        if l[0]=='P':
            k,*t=l.split(); R[k]=t
    return R
def is_code(t):
    if not t.isdigit(): return False
    n=int(t); return n>=30 and n not in (100,200,300,400,500)
LEARN=['P3.%02d'%i for i in range(1,26)]
HELD=['P3.%02d'%i for i in range(26,37)]+['P1.%02d'%i for i in range(1,8)]
def runs(R,lines,nulls):
    """suites de jetons (chiffres '13' ou lettres 'a'), coupees aux mots codes, signes douteux et ratures"""
    out=[[]]
    for k in lines:
        for t in R[k]:
            if t=='/': continue
            if is_code(t) or t=='[..]' or t.endswith('?'): out.append([]); continue
            if nulls and t in('100','200','300','400','500'): continue
            out[-1].append(t)
    return [r for r in out if r]
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); return re.sub('[^a-z]','',s)
def corpus(paths):
    s=''
    for p in paths:
        x=open(p,encoding='utf8').read()
        a=x.find('*** START'); b=x.find('*** END'); s+=norm(x[x.find('\n',a):b])
    return s
A='abcdefghijklmnopqrstuvwxyz'
class LM:
    def __init__(s,txt,n=4):
        s.n=n; s.c=[collections.Counter(txt[i:i+k] for i in range(len(txt)-k+1)) for k in range(1,n+1)]; s.N=len(txt); s.m={}
    def p(s,g):
        if g in s.m: return s.m[g]
        q=(s.c[0][g[-1]]+.5)/(s.N+13)
        for k in range(2,len(g)+1):
            h=g[-k:]; q=(s.c[k-1][h]+5*q)/(s.c[k-2][h[:-1]]+5)
        s.m[g]=math.log(q); return s.m[g]
    def score(s,strs):
        t=0;c=0
        for w in strs:
            for i in range(len(w)): t+=s.p(w[max(0,i-s.n+1):i+1]); c+=1
        return t/max(c,1)
def dec(rs,key):
    """valeur absente = rupture"""
    o=[]
    for r in rs:
        w=''
        for t in r:
            v=t if t.isalpha() else key.get(t)
            if v is None:
                if w:o.append(w)
                w=''
            else: w+=v
        if w:o.append(w)
    return o
