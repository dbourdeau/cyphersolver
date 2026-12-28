"""Compare the cipher runs of our frozen copy with the blind second copy, sign by sign. Run: python3 compare.py"""
import os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def blind(f):
    t=''
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n')
        if '\t' in l: l=l.split('\t',1)[1]
        l=re.sub(r'\[(raturé|ajout|manuscrit|signature)[^\]]*\]','',l)
        t+=l+' '
    return re.sub(r'[^A-ZÑ0-9]','',re.sub(r'-\s+','',t).upper())
def align(a,B):
    """a whole against any stretch of B; returns cost, end, pairs"""
    n=len(a); m=len(B)
    D=[[0]*(m+1)]
    for i in range(1,n+1):
        p=D[-1]; r=[i]
        for j in range(1,m+1): r.append(min(p[j-1]+(a[i-1]!=B[j-1]),p[j]+1,r[j-1]+1))
        D.append(r)
    j=min(range(m+1),key=lambda k:D[n][k]); c=D[n][j]; e=j; i=n; out=[]
    while i:
        if j and D[i][j]==D[i-1][j-1]+(a[i-1]!=B[j-1]): 
            if a[i-1]!=B[j-1]: out.append(a[i-1]+'>'+B[j-1])
            i-=1;j-=1
        elif D[i][j]==D[i-1][j]+1: out.append(a[i-1]+'>-'); i-=1
        else: out.append('->'+B[j-1]); j-=1
    return c,j,e,out[::-1]
tot=dif=runs=0
for name,fa,fb in [('791',['transcription_791.txt'],'second_copy/cipher_791.txt'),('858',['transcription_858.txt','transcription_858_p3.txt'],'second_copy/cipher_858.txt')]:
    B=blind(fb)
    for f in fa:
        for l in open(f,encoding='utf-8'):
            if l.startswith('#') or not l.strip(): continue
            c=l.rstrip('\n').split('\t')
            a=re.sub(r'\([^)]*\)|\[[^\]]*\]','',c[2]); a=re.sub(r'[^A-ZÑ0-9]','',a.upper())
            if not a: continue
            k,s,e,o=align(a,B); tot+=len(a); runs+=1; dif+=k
            if k: print(name,c[0],a,'|',B[s:e],' '.join(o))
print('runs',runs,'signs',tot,'different',dif)
