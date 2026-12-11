import re,collections,os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def toks(n):
    out=[]
    for li,l in enumerate(open(f'{D}/CHIFFRE-{n}.txt',encoding='utf8')):
        l=l.strip()
        if not l or l.startswith('#'): continue
        for t in l.split():
            out.append((t.strip('^'),li+1))
    return out
def loadmap():
    m={}
    p=f'{D}/work/map.txt'
    if os.path.exists(p):
        for l in open(p,encoding='utf8'):
            l=l.rstrip('\n')
            if not l or l.startswith('#'): continue
            a=l.split('\t') if '\t' in l else l.split(' ',1)
            m[a[0]]=a[1].strip() if len(a)>1 else ''
    return m
