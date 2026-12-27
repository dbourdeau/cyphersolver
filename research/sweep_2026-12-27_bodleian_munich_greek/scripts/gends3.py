# end leaves of the Munich Greek books in map.tsv dated to 1500: from the front until 2 written pages, from the back until 4 (met.py > .3)
import json,re,subprocess,time,os,sys
sys.path.insert(0,'scripts'); sys.stdout.reconfigure(encoding='utf-8')
from met import met
from one import curl
rows=[l.rstrip('\n').split('\t') for l in open('map.tsv',encoding='utf-8')]
def yr(s):
    m=re.search(r'\b(1[0-6]\d\d|[89]\d\d)\b',s)
    if m: return int(m[1])
    m=re.search(r'(\d{1,2})\.[^0-9]{0,3}(/\d+\.)? ?Jh',s) or re.search(r'(\d{1,2})\./?\d* ?',s); return (int(m[1])-1)*100+50 if m else 1450
B=sorted((yr(r[4].replace('[S.l.]','')),r[0],r[3]) for r in rows if 'graec' in r[3] and r[2].isdigit() and int(r[2])>12)
done=set(open('done.txt').read().split())
T=[x for x in B if x[1] not in done and x[0]<=1500]
if '--n' in sys.argv: print(len(T)); [print(*x) for x in T]; sys.exit()
def get(b,nm,i):
    f=f'img/{nm}_{b}/{i+1:04d}.jpg'
    if not(os.path.exists(f) and os.path.getsize(f)>2000):
        r=curl(['-m','40','-o',f,'-w','%{http_code}',f'https://api.digitale-sammlungen.de/iiif/image/v2/{b}_{i+1:05d}/full/700,/0/default.jpg'])
        if r.stdout in('403','429'): sys.exit('BLOCKED '+r.stdout)
    try: return met(f)
    except Exception: return 0
for y,b,t in T:
    n=len(json.load(open(f'man/{b}.json',encoding='utf-8'))['sequences'][0]['canvases'])
    nm=re.sub(r'\W+','',t.split('BSB')[-1]); os.makedirs(f'img/{nm}_{b}',exist_ok=True); w=0; hi=1
    for i in range(1,min(n-1,16)):
        hi=i
        if get(b,nm,i)>.3 and i>2: w+=1
        if w==2: break
    w=0
    for i in range(n-2,max(hi,n-26),-1):
        if get(b,nm,i)>.3: w+=1
        if w==4: break
    open('done.txt','a').write(b+'\n'); print(y,b,t,n,flush=True)
