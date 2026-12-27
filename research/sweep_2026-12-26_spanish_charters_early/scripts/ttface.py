# fetch the written side of each Torre do Tombo charter: file 2 first, others only if it has no text
import json,time,urllib.request,urllib.error,sys,os
sys.path.insert(0,os.path.dirname(__file__));from ink import ink
S=sys.argv[1];H={'User-Agent':'Mozilla/5.0'};A='https://digitarq.arquivos.pt/api/rdigital/'
def get(u):
    for k in range(2):
        try: b=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60).read();time.sleep(2);return b
        except urllib.error.HTTPError as e:
            if e.code in(403,429): print('STOP',e.code,flush=True);sys.exit()
            err=e
        except Exception as e: err=e
        time.sleep(5)
    raise err
rows=json.load(open(S+'/tt.json',encoding='utf8'));mf=S+'/tt_files.json';man=json.load(open(mf,encoding='utf8'));face={}
for r in rows:
    if r['title'].startswith(('Documentos vários','Maço 1','"Timor')): continue
    i=r['id'];k=i[:6]
    try:
        if i not in man: man[i]=[(x['id'],x['name']) for x in json.loads(get(A+i))['results']];json.dump(man,open(mf,'w',encoding='utf8'))
        fs=man[i];best=(0,None)
        for n in ([2,1]+list(range(3,min(len(fs),6)+1))):
            if n>len(fs): continue
            p=f'{S}/tt/{k}_{n}.jpg'
            if not os.path.exists(p): open(p,'wb').write(get(A+'dissemination?fileId='+fs[n-1][0]))
            v=ink(p);best=max(best,(v,n))
            if v>.07: break
        print(k,r['code'],r['date'],len(fs),'face',best[1],round(best[0],3),flush=True)
    except Exception as e: print('ERR',k,r['code'],e,flush=True)
print('DONE')
