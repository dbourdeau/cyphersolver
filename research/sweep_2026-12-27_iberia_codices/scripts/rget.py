# rget.py outdir first last shelf... : first/last N images of each Escorial codex, 700 px wide, one request at a time
import urllib.request,json,time,sys,os
out,F,L=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
H={'User-Agent':'manuscript-research-script/1.0'}
def get(u,t=90):
    time.sleep(1.6); return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=t).read()
for s in sys.argv[4:]:
    d=os.path.join(out,s.replace('&','et')); os.makedirs(d,exist_ok=True)
    mf=os.path.join(d,'m.json')
    if not os.path.exists(mf):
        b=get('https://rbdigital.realbiblioteca.es/files/manifests/esc_'+s.replace('&','%26')+'.json'); open(mf,'wb').write(b)
    c=json.load(open(mf,encoding='utf-8'))['sequences'][0]['canvases']; n=len(c)
    idx=sorted(set(range(0,min(F,n)))|set(range(max(0,n-L),n)))
    for i in idx:
        f=os.path.join(d,'%04d.jpg'%(i+1))
        if os.path.exists(f): continue
        u=c[i]['images'][0]['resource']['service']['@id']+'/full/700,/0/default.jpg'
        try: b=get(u)
        except urllib.error.HTTPError as e:
            print('HTTP',e.code,u,flush=True)
            if e.code in(403,429): sys.exit('stop')
            continue
        except Exception as e: print('ERR',e,u,flush=True); time.sleep(5); continue
        if b[:2]!=b'\xff\xd8': print('NOTJPG',u,b[:80],flush=True); sys.exit('stop')
        open(f,'wb').write(b)
    print('done',s,n,flush=True)
