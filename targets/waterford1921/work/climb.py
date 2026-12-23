import array,random,math,sys
Q=array.array('f');Q.frombytes(open('w/quad.bin','rb').read())
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
M=dict(l.split() for l in open('w/msgs.txt'))
def sc(p):
    s=0;m=0
    for i in range(len(p)-3):
        q=p[i:i+4]
        if '?' in q: continue
        x=0
        for c in q:x=x*26+ord(c)-65
        s+=Q[x];m+=1
    return s/m
def pf(sq,c):
    pos={x:i for i,x in enumerate(sq)};o=''
    for i in range(0,len(c)-1,2):
        a,b=c[i],c[i+1]
        if '?' in a+b:o+='??';continue
        a,b=pos[a],pos[b];ar,ac,br,bc=a//5,a%5,b//5,b%5
        if ar==br:o+=sq[ar*5+(ac-1)%5]+sq[br*5+(bc-1)%5]
        elif ac==bc:o+=sq[(ar-1)%5*5+ac]+sq[(br-1)%5*5+bc]
        else:o+=sq[ar*5+bc]+sq[br*5+ac]
    return o
def rec(k,c):return ''.join('?' if x=='?' else k[x] for x in c)
def sq(w):
    s=''
    for c in (w+A).replace('J','I'):
        if c not in s:s+=c
    return s
def an(state,move,dec,it,T0,r):
    s=sc(dec(state));b=(s,state)
    for i in range(it):
        T=T0*(1-i/it)+1e-4;n=move(state,r);t=sc(dec(n))
        if t>s or r.random()<math.exp((t-s)/T):
            state,s=n,t
            if s>b[0]:b=(s,n)
    return b
def swap(s,r):
    s=list(s);i,j=r.sample(range(25),2);s[i],s[j]=s[j],s[i];return ''.join(s)
def rmove(k,r):
    k=dict(k);a,b=r.sample(A.replace('J',''),2);x,y=k[a],k[b]
    if x==b:k[a]=a;k[b]=b;return k
    k[x]=x;k[y]=y;k[a]=b;k[b]=a
    if x!=a and y!=b:k[x]=y;k[y]=x
    return k
if __name__=='__main__':
    r=random.Random(5)
    for z in range(4):
        b=an(sq('JASPONYX'),swap,lambda s:pf(s,M['L']),25000,0.05,r);print(round(b[0],3),b[1],pf(b[1],M['L']).lower(),'| N:',pf(b[1],M['N']).lower())
    def lay(w):
        t=[]
        for c in w+A:
            if c!='J' and c not in t and len(t)<13:t.append(c)
        k={c:c for c in A}
        for a,c in zip(t[:12],[c for c in A[::-1] if c not in t and c!='J']):k[a]=c;k[c]=a
        return k
    c=M['A'][3:-3]
    for z in range(4):
        b=an(lay('ORANGEROOT'),rmove,lambda k:rec(k,c),25000,0.05,r);print(round(b[0],3),''.join(b[1][x] for x in A),rec(b[1],c).lower())
