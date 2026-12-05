# v2 : copie de mots_posthoc.py (fichiers v2, J=1977). Descriptif post-hoc (non décisif) : mots de la référence alignée retrouvés exactement / avec écarts.
import re,sys,unicodedata
def n(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if c.isalpha() and ord(c)<128)
    return re.sub(r'([a-z])\1+',r'\1',s.replace('v','u').replace('j','i').replace('y','i'))
d=open('DECODE-TEST-v2.txt').read().strip()
words=[n(w) for w in open('REF-V2.txt').read().split()]
R=''.join(words); J=1977; R=R[:J]
# alignement global d vs R avec traceback
m,k=len(d),len(R); D=[[0]*(k+1) for _ in range(m+1)]
for i in range(m+1): D[i][0]=i
for j in range(k+1): D[0][j]=j
for i in range(1,m+1):
    for j in range(1,k+1): D[i][j]=min(D[i-1][j]+1,D[i][j-1]+1,D[i-1][j-1]+(d[i-1]!=R[j-1]))
ok=[False]*k; i,j=m,k
while i>0 and j>0:
    if D[i][j]==D[i-1][j-1]+(d[i-1]!=R[j-1]):
        ok[j-1]=d[i-1]==R[j-1]; i-=1; j-=1
    elif D[i][j]==D[i-1][j]+1: i-=1
    else: j-=1
pos=0; exact=part=miss=0; out=[]
for w in words:
    if pos>=k: break
    seg=ok[pos:pos+len(w)]; f=sum(seg)/max(1,len(seg))
    if f==1: exact+=1; out.append(w)
    elif f>=0.5: part+=1; out.append('{'+w+'}')
    else: miss+=1; out.append('‹'+w+'›')
    pos+=len(w)
print(exact,part,miss,round(exact/(exact+part+miss),3)); print(' '.join(out))
