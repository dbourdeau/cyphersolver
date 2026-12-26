import re,sys
def load(p):
    d={};v=None
    for l in open(p,encoding='utf-8'):
        l=l.strip()
        if l.startswith('##'): v=l[2:].strip().split()[0]; d[v]=[]
        elif re.match(r'L\d+\w*:',l):
            s=re.sub(r'\{[^}]*\}',' ',l.split(':',1)[1])
            for t in s.split():
                if '[ill' in t: d[v].append(('?',True)); continue
                m=re.findall(r'\d+',t)
                if m: d[v].append((m[0],'?' in t or '/' in t))
    return d
def align(a,b):
    n,m=len(a),len(b);D=[[i+j if i*j==0 else 0 for j in range(m+1)] for i in range(n+1)]
    def c(x,y): return 0 if x==y and x!='?' else (0.6 if len(x)==len(y) and sum(p!=q for p,q in zip(x,y))==1 else 1)
    for i in range(1,n+1):
        for j in range(1,m+1): D[i][j]=min(D[i-1][j-1]+c(a[i-1][0],b[j-1][0]),D[i-1][j]+1,D[i][j-1]+1)
    i,j=n,m;o=[]
    while i or j:
        if i and j and abs(D[i][j]-D[i-1][j-1]-c(a[i-1][0],b[j-1][0]))<1e-9: i-=1;j-=1;o.append((a[i],b[j]))
        elif i and abs(D[i][j]-D[i-1][j]-1)<1e-9: i-=1;o.append((a[i],None))
        else: j-=1;o.append((None,b[j]))
    return o[::-1]
if __name__=='__main__':
    A,B=load('copy_A.txt'),load('copy_B.txt')
    for v in ['v10','v13','v17','v03','v33L','v33R','v24','v20a','v20b']:
        o=align(A[v],B[v]);same=sum(1 for x,y in o if x and y and x[0]==y[0]!='?')
        print(v,len(A[v]),len(B[v]),'same',same,'agree %.3f'%(same/max(len(A[v]),len(B[v]))))
