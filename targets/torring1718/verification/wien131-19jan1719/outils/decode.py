# usage : decode.py cle.tsv w1.txt w2.txt ; X lu 8 partout ; nombres barres ecartes ; valeur entre { } si grade C, # nom ; * = lu dans une seule copie ou en desaccord
import sys,re
from difflib import SequenceMatcher
K={}
for l in open(sys.argv[1],encoding='utf-8'):
    r=l.rstrip('\n').split('\t')
    if r[0].isdigit(): K[r[0]]=(r[1],r[2])
def lire(f):
    o=[]
    for l in open(f,encoding='utf-8'):
        l=re.sub(r'\s#(?!\s*et\b| pour| que| je).*','',l.rstrip('\n'))
        m=re.match(r'(\d{3}[LR])\.(\w+): ?(.*)',l)
        if not m: continue
        t=m[3]
        t=re.sub(r'\[barre: *(\{[^}]*\}|[^\]\[]|\[[^\]]*\])*\]','',t)
        for x in re.findall(r'\{[^}]*\}|[0-9X?]+',t): o.append((m[1]+'.'+m[2],x))
    return o
A,B=lire(sys.argv[2]),lire(sys.argv[3])
na=[(r,x.replace('X','8')) for r,x in A if x[0]!='{']; nb=[(r,x.replace('X','8')) for r,x in B if x[0]!='{']
s=SequenceMatcher(None,[x for _,x in na],[x for _,x in nb],autojunk=False); ok=set()
for t,i,j,k,l in s.get_opcodes():
    if t=='equal': ok|=set(range(k,l))
    else: print('# DIFF',na[i:j],nb[k:l])
if __name__=='__main__':
    print(f'# nombres : {len(na)} / {len(nb)} ; identiques {len(ok)}')
    p='';i=0;o=''
    for r,x in B:
        if r.split('.')[0]!=p: p=r.split('.')[0]; o+=f'\n## {p}\n'
        if x[0]=='{': o+=x[1:-1]+' '; continue
        x=x.replace('X','8'); v=K.get(x); q='' if i in ok else '*'; i+=1
        w='?' if not v else v[0] if v[1] in 'AB' else '{'+v[0]+'}' if v[1]=='C' else '#'
        o+=f'[{q}{x}={w}] '
    print(o)
