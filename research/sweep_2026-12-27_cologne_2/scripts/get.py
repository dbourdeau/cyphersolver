import json,os,re,subprocess,sys,time
sys.stdout.reconfigure(encoding='utf8')
END=sys.argv[1]
def get(u,o,t=40):
    for k in range(3):
        r=subprocess.run(['curl','-s','-L','-m',str(t),'-A','manuscript-research-script/1.0','-w','%{http_code}','-o',o,u],capture_output=True,text=True).stdout
        time.sleep(1.1)
        if r in('403','429'): print('BLOCKED',r,u); sys.exit()
        if r=='200' and os.path.getsize(o)>3000: return True
        print(r,u,flush=True); time.sleep(6)
    if os.path.exists(o): os.remove(o)
    return False
Q=[l.rstrip('\n').split('\t') for l in open('q.tsv',encoding='utf8')]
def canv(i):
    f=f'man/{i}.json'
    if not os.path.exists(f) and not get(f'https://digital.dombibliothek-koeln.de/i3f/v20/{i}/manifest',f,90): return []
    return json.load(open(f,encoding='utf8'))['sequences'][0]['canvases']
def name(r): return 'K'+re.sub(r'\W','',r[1].replace('Cod.',''))
def fetch(r,sel):
    C=canv(r[0]); I=sel(C)
    for k in I:
        o=f'im/{name(r)}_{k:04d}.jpg'
        if os.path.exists(o): continue
        c=C[k]; s=c['images'][0]['resource'].get('service',{}).get('@id')
        get(f'{s}/full/!1200,1200/0/default.jpg',o)
        if time.strftime('%H:%M')>END: sys.exit('TIME')
    print(name(r),len(C),len(I),r[2],flush=True)
def ends(C):
    n=len(C); L=[k for k,c in enumerate(C) if re.match(r'\d+\w?[rv]',str(c.get('label','')))] or list(range(n))
    a,b=L[0],L[-1]
    return [k for k in sorted(set(range(max(0,a-2),min(n,a+3)))|set(range(max(0,b-5),min(n,b+3))))]
for r in Q:
    if '83-II' in r[1]: fetch(r,lambda C:range(len(C)))
for r in Q: fetch(r,ends)
