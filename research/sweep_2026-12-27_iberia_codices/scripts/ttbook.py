# ttbook.py outdir id:label:sel ... ; sel = all | a-b,c-d (1-based, negative from the end as e8 = last 8) ; downloads Digitarq dissemination images
import json,time,urllib.request,urllib.error,sys,os
out=sys.argv[1]; H={'User-Agent':'manuscript-research-script/1.0'}; A='https://digitarq.arquivos.pt/api/rdigital/'
def get(u):
    time.sleep(2.1); return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=90).read()
for a in sys.argv[2:]:
    i,l,sel=a.split(':'); d=out+'/'+l; os.makedirs(d,exist_ok=True); mf=d+'/m.json'
    if not os.path.exists(mf):
        R=[]; 
        r=json.loads(get(A+i+'?max=1000')); R=[(x['id'],x['name']) for x in r['results']]; json.dump(dict(n=len(R),keys=[k for k in r if k!='results'],tot=r.get('total'),f=R),open(mf,'w'))
    F=json.load(open(mf))['f']; n=len(F); S=set()
    for p in sel.split(','):
        if p=='all': S|=set(range(1,n+1))
        elif p[0]=='e': S|=set(range(max(1,n-int(p[1:])+1),n+1))
        else: x,y=p.split('-'); S|=set(range(int(x),min(int(y),n)+1))
    print(l,n,json.load(open(mf))['tot'],flush=True)
    for k in sorted(S):
        f=d+'/%04d.jpg'%k
        if os.path.exists(f): continue
        try: b=get(A+'dissemination?fileId='+F[k-1][0])
        except urllib.error.HTTPError as e:
            print('HTTP',e.code,l,k,flush=True)
            if e.code in(403,429): sys.exit()
            continue
        except Exception as e: print('ERR',e,l,k,flush=True); continue
        open(f,'wb').write(b)
    print('done',l,flush=True)
