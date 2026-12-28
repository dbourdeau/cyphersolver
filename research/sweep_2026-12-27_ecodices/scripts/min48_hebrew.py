# Schaffhausen Min. 48 pastedown: rays = Jewish years, signs = Hebrew numerals 1-7 = weekday of (first day of) Rosh Hodesh
import sys
sys.stdout.reconfigure(encoding='utf-8')
def leap(y): return (7*y+1)%19<7
def elapsed(y):
    m=(235*y-234)//19; p=12084+13753*m; d=29*m+p//25920
    return d+1 if (3*(d+1))%7<3 else d
def ny(y):
    a,b,c=elapsed(y-1),elapsed(y),elapsed(y+1)
    corr=2 if c-b==356 else (1 if b-a==382 else 0)
    return b+corr
EP=347998
def start(y): return EP+ny(y)
wd=lambda j:(j+1)%7+1   # 1=Sunday .. 7=Saturday
def months(y):
    L=start(y+1)-start(y)
    ch=30 if L%10==5 else 29; ki=29 if L%10==3 else 30
    m=[30,ch,ki,29,30]+([30,29] if leap(y) else [29])+[30,29,30,29,30,29]
    assert sum(m)==L,(y,L,sum(m)); return L,m
def row(y,first=True):
    L,m=months(y); j=start(y); out=[wd(j)]
    for i in range(len(m)-1):
        j+=m[i]; out.append(wd(j-1) if (m[i]==30 and first) else wd(j))
    return L,out
# sanity: 1 Tishri 5784 = 16 Sep 2023 (Saturday)
print('5784',wd(start(5784)),start(5784),'expect 7, 2460204')
raw=dict(G='???EIN?LSICY',F='EINCLEINYLSI',E='CYEICY?INYLSI',D='CYESINYLSICY',C='EINYEINCLEIN',B='YLSICYEINYSI',A='CYEICYLINCLE',A0='INYL')
val=dict(N=1,C=2,Y=3,L=4,E=5,S=6,I=7)
order=['G','F','E','D','C','B','A','A0']
def match(r,o): 
    n=h=0
    for a,b in zip(r,o):
        if a=='?': continue
        n+=1; h+= val[a]==b
    return h,n
res=[]
for y in range(4000,5600):
    H=N=0
    for k,n in enumerate(order):
        h,t=match(raw[n],row(y+k)[1]); H+=h;N+=t
    res.append((H,N,y))
res.sort(reverse=True); print(res[:12])
inv={b:a for a,b in val.items()}
for H,N,y in res[:2]:
    print('G = AM',y)
    for k,n in enumerate(order):
        L,o=row(y+k); print(n,y+k,'(Tishri',y+k-3761,'CE)',L,''.join(inv[x] for x in o),raw[n],match(raw[n],o))
