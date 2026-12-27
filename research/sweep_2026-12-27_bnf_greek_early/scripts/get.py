import json,subprocess,time,os,sys
Q=[q for q in json.load(open('q.json',encoding='utf8')) if q[0]<=11]
def curl(u,o,mn=3000):
    if os.path.exists(o) and os.path.getsize(o)>mn: return True
    for t in range(4):
        r=subprocess.run(['curl','-s','-m','60','-A','manuscript-research-script/1.0','-w','%{http_code}','-o',o,u],capture_output=True,text=True).stdout
        if r=='200': time.sleep(4); return True
        if os.path.exists(o): os.remove(o)
        print(r,u,flush=True)
        if r=='403': sys.exit('BLOCKED')
        if r in('404','400'): time.sleep(5); return False
        if r=='429' and t==3: sys.exit('429 four times')
        time.sleep(60*(t+1) if r=='429' else 10)
    return False
for c,k,a,_,d in Q:
    s=k.replace('Supplément grec','Sg').replace('Grec','G').replace('Coislin','C').replace(' ','').replace('/','_')
    if os.path.exists('done.txt') and s in open('done.txt').read().split(): continue
    m=f'man/{a}.json'
    if not curl(f'https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/{a}/manifest.json',m,300): continue
    try: n=len(json.load(open(m,encoding='utf8'))['items'])
    except Exception as e: print('bad',k); continue
    ok=0
    for v in sorted({v for v in list(range(2,7))+list(range(n-5,n)) if 1<v<=n}):
        ok+=curl(f'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{a}/f{v}/full/900,/0/default.jpg',f'img/{s}_{v:04d}.jpg')
    open('done.txt','a').write(s+'\n'); print(c,k,a,n,ok,flush=True)
