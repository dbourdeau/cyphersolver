# compare transcriptions A (data/) and B (independent, transcription_b/) of nos 5 and 6, group by group; run from verification/
import re,sys,csv
A0='data/';B0='transcription_b/'
def loadA(n):
    r=[]
    for p in (n,n+'b'):
        for l in open(A0+p+'.txt'):
            if l[:2] in('C ','Z '):
                for x in l[2:].split():r.append((x,l[0]))
    return r
def loadB(n):
    s=''
    r=[];pend='';loc=''
    for l in open(B0+n+'.txt'):
        if l.startswith('##'):loc=l[3:].strip();continue
        m=re.match(r'(\d\d): (.*)',l)
        if not m:continue
        for x in m[2].replace('{','').replace('}','').split():
            d='?' in x;x=x.replace('?','')
            if x.startswith('-') :
                x=pend+x.strip('-');pend=''
            if x.endswith('-') and not x.startswith('-'):
                pend=x[:-1];continue
            r.append((x,loc[:12]+' l.'+m[1],d))
    return r
def align(a,b):
    def sim(x,y):
        if x==y:return 2
        if len(x)==len(y):
            k=sum(p==q for p,q in zip(x,y));return k/len(x)*1.2-.6
        return -.6
    n,m=len(a),len(b);S=[[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1):S[i][0]=-i*.7
    for j in range(1,m+1):S[0][j]=-j*.7
    for i in range(1,n+1):
        for j in range(1,m+1):S[i][j]=max(S[i-1][j-1]+sim(a[i-1],b[j-1]),S[i-1][j]-.7,S[i][j-1]-.7)
    i,j=n,m;o=[]
    while i or j:
        if i and j and abs(S[i][j]-S[i-1][j-1]-sim(a[i-1],b[j-1]))<1e-9:i-=1;j-=1;o.append((i,j))
        elif i and abs(S[i][j]-S[i-1][j]+.7)<1e-9:i-=1;o.append((i,None))
        else:j-=1;o.append((None,j))
    return o[::-1]
if __name__=='__main__':
    for n,m in(('n05','n5'),('n06','n6')):
        a=loadA(n);b=loadB(m);o=align([x[0] for x in a],[x[0] for x in b])
        c=[(i,j) for i,j in o if i is None or a[i][1]=='C' ]
        same=sum(1 for i,j in o if i is not None and a[i][1]=='C' and j is not None and a[i][0]==b[j][0]);tot=sum(x[1]=='C' for x in a)
        print('##',n,'A',len(a),'(code',tot,') B',len(b),'agree on code groups',same,f'{same/tot:.4f}')
        for k,(i,j) in enumerate(o):
            if i is None or j is None or a[i][0]!=b[j][0]:
                ctx=[a[p[0]][0] for p in o[max(0,k-2):k+3] if p[0] is not None]
                print(i,a[i] if i is not None else '-', '|',b[j] if j is not None else '-','| ctx',' '.join(ctx))
