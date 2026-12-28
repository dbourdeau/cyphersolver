# bl_ends.py [nfirst nlast] : end leaves of the codices in blpri.json (788x1024 or so), 1 request per 2 s
import json,re,os,sys,time,subprocess
nf=int(sys.argv[1]) if len(sys.argv)>1 else 8; nl=int(sys.argv[2]) if len(sys.argv)>2 else 9
C=json.load(open('blpri.json',encoding='utf8')); last=[0]; os.makedirs('blman',exist_ok=True)
def extra():   # side queue: single larger images asked for while the queue runs, same spacing
    if not os.path.exists('extra_bl.txt'): return
    L=[l.split('\t') for l in open('extra_bl.txt').read().split('\n') if '\t' in l]; os.remove('extra_bl.txt'); os.makedirs('big',exist_ok=True)
    for u,o in L: print('extra',o,get(u,o,True),flush=True)
def get(u,o,side=False):
    if not side: extra()
    if os.path.exists(o) and os.path.getsize(o)>500: return 200
    time.sleep(max(0,3-(time.time()-last[0]))); last[0]=time.time()
    c=subprocess.run(['curl','-s','-L','-m','90','-A','manuscript-research-script/1.0','-w','%{http_code}','-o',o,u],capture_output=True,text=True).stdout[-3:]
    if c in('403','429'): print('STOP',c,u); sys.exit()
    if c!='200' and os.path.exists(o): os.remove(o)
    return int(c or 0)
for r in C:
    if not r['man']: print(r['reference'],'no manifest',flush=True); continue
    b='BL_'+re.sub(r'\W+','_',r['reference']); m=f'blman/{b}.json'
    if get(r['man'][0],m)!=200: print(b,'manifest failed'); continue
    try: I=json.load(open(m,encoding='utf8'))['items']
    except Exception as e: print(b,e); continue
    L=[(c.get('label') or {}).get('en',[''])[0] for c in I]; N=len(I)
    num=[i for i,l in enumerate(L) if re.match(r'ff?\.? ?\d',l)] or list(range(N))
    want=set(num[:nf]+num[-nl:]+[i for i in range(num[0]-2,num[0]) if i>=0]+[i for i in range(num[-1]+1,num[-1]+3) if i<N]+[i for i,l in enumerate(L) if re.search('inside|paste',l,re.I)])
    if N<=30: want=set(range(N))
    os.makedirs('img/'+b,exist_ok=True); k=0
    for i in sorted(want):
        t=I[i]['thumbnail'][0]['service'][0]; s=max(t['sizes'],key=lambda x:x['height']); 
        if get(f"{t['@id']}/full/{s['width']},{s['height']}/0/default.jpg",f"img/{b}/{i+1:04d}_{re.sub(r'\W+','',L[i])[:14]}.jpg")==200: k+=1
    print(b,k,'of',N,flush=True); open('done.txt','a').write(f'{b}\t{k}\t{N}\n')
print('END')
