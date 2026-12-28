# mpg.py bsb imgno[,imgno..|a-b] width [x,y,w,h pct 0-100]  -> pg/ (or pg/<dir> with a 5th argument)
import sys,os
sys.path.insert(0,'scripts')
from one import curl
b,I,w=sys.argv[1:4]; r=sys.argv[4] if len(sys.argv)>4 and sys.argv[4]!='-' else None; D=sys.argv[5] if len(sys.argv)>5 else 'pg'
os.makedirs(D,exist_ok=True); reg='pct:'+r if r else 'full'
L=[]
for p in I.split(','):
    a,_,z=p.partition('-'); L+=range(int(a),int(z or a)+1)
for i in L:
    f=f"{D}/{b}_{i:04d}_{(r or '').replace(',','_')}_{w}.jpg"
    if os.path.exists(f) and os.path.getsize(f)>2000: continue
    x=curl(['-m','60','-o',f,'-w','%{http_code}',f'https://api.digitale-sammlungen.de/iiif/image/v2/{b}_{i:05d}/{reg}/{w},/0/default.jpg'])
    if x.stdout in('403','429'): sys.exit('BLOCKED '+x.stdout)
    if len(L)<5: print(x.stdout,f)
