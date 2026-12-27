import json,glob,re,subprocess,time,os,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[l.rstrip('\n').split('\t') for l in open('map.tsv',encoding='utf-8')]
def yr(s):
    m=re.search(r'\b(1[0-6]\d\d|[89]\d\d)\b',s)
    if m: return int(m[1])
    m=re.search(r'(\d{1,2})\.[^0-9]{0,3}(/\d+\.)? ?Jh',s) or re.search(r'(\d{1,2})\./?\d* ?',s); return (int(m[1])-1)*100+50 if m else 1450
B=sorted((yr(r[4].replace('[S.l.]','')),r[0],r[3]) for r in rows if 'graec' in r[3] and int(r[2])>12)
done=set(open('done.txt').read().split()) if os.path.exists('done.txt') else set()
if len(sys.argv)>1: print(len(B),[(y,b,t[-20:]) for y,b,t in B][:40]); sys.exit()
for y,b,t in B:
    if b in done or y>1500: continue
    c=json.load(open(f'man/{b}.json',encoding='utf-8'))['sequences'][0]['canvases']; n=len(c)
    P=list(range(1,8))+list(range(n-9,n-1)) if n>20 else range(n)
    nm=re.sub(r'\W+','',t.split('BSB')[-1]); os.makedirs(f'img/{nm}_{b}',exist_ok=True)
    for i in P:
        f=f'img/{nm}_{b}/{i+1:04d}.jpg'
        if os.path.exists(f) and os.path.getsize(f)>2000: continue
        r=subprocess.run(['curl','-s','-m','40','-o',f,'-w','%{http_code}',f'https://api.digitale-sammlungen.de/iiif/image/v2/{b}_{i+1:05d}/full/700,/0/default.jpg'],capture_output=True,text=True); time.sleep(1.8)
        if r.stdout in('403','429'): sys.exit('BLOCKED')
    open('done.txt','a').write(b+'\n'); print(y,b,t,n,flush=True)
