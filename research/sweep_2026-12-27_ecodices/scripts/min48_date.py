import math,sys
sys.path.insert(0,'scripts')
from min48_gn import Y
sys.stdout.reconfigure(encoding='utf-8')
def jd(y,doy): # julian calendar day number, doy from 1
    y-=1; return 1721424+365*y+y//4+doy-1+0  # JDN of y-01-01 (Julian) = 1721424 for year 1
leap=lambda y:y%4==0
wd=lambda j:(j+1)%7  # 0=Sunday
assert wd(jd(1066,287))==6, wd(jd(1066,287))  # Hastings, 14 Oct 1066, Saturday
rays=['???EIN?LSICY','EINCLEINYLSI','CYEICY?INYLSI','CYESINYLSICY','EINYEINCLEIN','YLSICYEINYLSI','CYEICYLSNCLE','INYL']
seq=[c for r in rays for c in r]; cyc='INCYLES'; v={c:i for i,c in enumerate(cyc)}
S=[v.get(c) for c in seq]; N=sum(x is not None for x in S); print(len(S),N)
def score(L,i0):
    best=(0,0)
    cnt=[0]*7
    for k,x in enumerate(S):
        if x is None or i0+k>=len(L): continue
        cnt[(wd(L[i0+k])-x)%7]+=1
    m=max(cnt); return m,cnt.index(m)
# 1) church table: golden number new moons
L=[];yr=[]
for y in range(800,1500):
    g=y%19+1
    for i,d in enumerate(Y[g]):
        dd=d+(1 if leap(y) and d>59 else 0); L.append(jd(y,dd)); yr.append((y,i+1))
R=sorted([(score(L,i),yr[i]) for i in range(len(L)-95)],reverse=True); print('church',R[:12])
# 2) true conjunctions (Meeus)
def nm(k):
    T=k/1236.85; E=1-.002516*T
    J=2451550.09766+29.530588861*k+.00015437*T*T
    r=math.radians; Ms=r(2.5534+29.1053567*k); Mm=r(201.5643+385.81693528*k+.0107582*T*T); F=r(160.7108+390.67050284*k-.0016118*T*T); O=r(124.7746-1.56375588*k)
    J+=-.4072*math.sin(Mm)+.17241*E*math.sin(Ms)+.01608*math.sin(2*Mm)+.01039*math.sin(2*F)+.00739*E*math.sin(Mm-Ms)-.00514*E*math.sin(Mm+Ms)+.00208*E*E*math.sin(2*Ms)
    dy=(J-2451545)/36525*1.0; t=(J-2385800)/36525; dT=(-20+32*((J-2385800)/36525)**2) # s
    return J-dT/86400+0.024
kk=range(int((800-2000)*12.3685),int((1500-2000)*12.3685))
for name,h in(('conj',0.5),('conj, day from noon/eve',0.75),('first crescent ~ +1 day',1.5),('+2',2.5)):
    LL=[math.floor(nm(k)+h) for k in kk]
    def ylab(j): y=int((j-1721424)/365.25)+1; return y,round((j-jd(y,1))+1)
    R=sorted([(score(LL,i),ylab(LL[i])) for i in range(len(LL)-95)],reverse=True); print(name,R[:8])
