import sys;L=sys.argv[1];sys.path.insert(0,L+'/outils')
from aligne import *
def prep(L):
    C,T=chiffre(L),clair(L)
    b=open(L+'/copieB/clair.txt',encoding='utf-8').read();i=b.index('@15123 p1');x=b[i:b.index('@15124 p1')]
    x=re.sub(r'@.*|\(\?\)','',x)
    for a,c in ABR:x=re.sub(a,c,x,flags=re.I)
    T['15123']=norm(x)
    for k in('15119','15123'):C[k]=[t for t in C[k] if t[0]=='g']
    s=open(L+'/outils/amorce.txt').read().split();return C,T,{a:norm(b) for a,b in zip(s[::2],s[1::2])}
if __name__=='__main__':
    C,T,sd=prep(L);V,A=apprend(C,T,Z,sd);K=cle(V)
    for k in Z:
        s=[]
        for i,v in A[k]:
            t=C[k][i]
            if t[0]=='c':s.append(f'«{t[1]}»'+('' if v else '!'))
            else:
                g=t[1];s.append(f'{g}:{v}' + ('*' if g and (sum(V[g].values())==1 or v!=K.get(g)) else ''))
        print('\n@'+k,' '.join(s))
