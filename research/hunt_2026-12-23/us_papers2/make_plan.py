"""Writes retry_plan.json from the Herald dates seen in the cached answers. Offline."""
import re, glob, json, datetime as D, os
S='C:/Users/dbour/AppData/Local/Temp/claude/s/588975942831/scratchpad/h3_us_papers2'; ds=set()
for f in glob.glob(S+'/cache/*'): ds|=set(re.findall(r'sn83030313/(\d{4}-\d\d-\d\d)/ed-1/',open(f,encoding='utf8',errors='replace').read()))
wd=lambda d:D.date.fromisoformat(d).weekday(); known={y:sorted(d for d in ds if d[:4]==y) for y in ('1866','1874','1878')}
A=[]; used=set()
for y in known:                                    # four a year: one a quarter where there is one, a different weekday each time, one Sunday
    L=known[y]; got=[]
    for want,q in ((6,0),(0,1),(2,2),(4,3)):
        c=[d for d in L if d not in got]; c.sort(key=lambda d:(abs((int(d[5:7])-1)//3-q),abs(wd(d)-want))); got.append(c[0])
    A+=got
G=[]                                               # unverified: a Wednesday and a Sunday a year, seasons in turn
for i,y in enumerate([1867,1868,1869,1870,1871,1872,1873,1875,1876,1877]+list(range(1879,1891))):
    for m,w in (((i*3)%12+1,2),((i*3+6)%12+1,6)):
        d=D.date(y,m,10)
        while d.weekday()!=w: d+=D.timedelta(1)
        G.append(str(d))
P=dict(A=A,B=[A[2],A[6],A[10]],C=known,F=['1878-12-30','1874-12-29'],F_steps=40,G=G)
json.dump(P,open(os.path.dirname(os.path.abspath(__file__))+'/retry_plan.json','w'),indent=1)
N='Mon Tue Wed Thu Fri Sat Sun'.split(); print('A',[(d,N[wd(d)]) for d in A]); print('B',P['B']); print({y:len(v) for y,v in known.items()}); print('G',len(G),G[:6])
