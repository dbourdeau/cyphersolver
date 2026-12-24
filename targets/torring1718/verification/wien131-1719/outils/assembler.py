# usage : assembler.py M1-net.txt groupes.txt > minute.txt ; la suite des nombres doit etre celle de la copie, corrections nommees ci-dessous
import sys,re
corr=[('004R.6','6?','67'),('005L.13','6928 546','692 206 546'),('005L.18','5?3','503'),('005R.1','55?','550'),('006R.14','59?','596'),('009R.15','23?','230'),('008R.1','2?2','282')]
g=[]
for l in open(sys.argv[2]):
    g+=l.split()
def nus(w): return w.lstrip('!?').split('.')
i=0; out=[]
L=[l.rstrip('\n').split(':',1) for l in open(sys.argv[1],encoding='utf-8')]
seq=[]
for k,(r,t) in enumerate(L):
    for a,x,y in corr:
        if r==a: assert x in t,(a,x); t=t.replace(x,y)
    L[k][1]=t
flat=[]
for k,(r,t) in enumerate(L):
    for x in re.findall(r'\{[^}]*\}|[0-9?]+',t): flat.append((r,x))
o=[];p=0;cur=''
while p<len(flat):
    r,x=flat[p]
    if r!=cur and r.split('.')[0]!=cur.split('.')[0]: o.append('\n# '+r.split('.')[0]+'\n')
    cur=r
    if x[0]=='{': o.append(x[1:-1]+' '); p+=1; continue
    w=nus(g[i]); q=p; got=[]
    while len(got)<len(w):
        if q>=len(flat): sys.exit(f'fin {g[i]}')
        if flat[q][1][0]=='{':
            if flat[q][1].strip('{}- ')=='' : q+=1; continue
            sys.exit(f'clair au milieu de {g[i]} a {flat[q]}')
        got.append(flat[q][1]); q+=1
    if got!=w: sys.exit(f'{r} attendu {w} trouve {got}')
    s=g[i]; o.append(f'[{s}] '); p=q; i+=1
assert i==len(g),(i,len(g))
print(re.sub(r'- -?\s*',' ',''.join(o)))
