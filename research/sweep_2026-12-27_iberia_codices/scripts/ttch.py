# ttch.py outdir maxfiles tsv... : every image of each small Digitarq record in the list (one request at a time)
import json,time,urllib.request,urllib.error,sys,os
out,mx=sys.argv[1],int(sys.argv[2]); H={'User-Agent':'manuscript-research-script/1.0'}; A='https://digitarq.arquivos.pt/api/rdigital/'
def get(u): time.sleep(2.1); return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=90).read()
R={}
for t in sys.argv[3:]:
    for l in open(t,encoding='utf-8'):
        p=l.rstrip('\n').split('\t')
        if len(p)>5 and p[1].startswith('PT/TT/') and p[4].isdigit() and int(p[4])<=mx: R[p[0]]=p
for i,p in sorted(R.items(),key=lambda x:str(x[1][2])):
    n=p[1].replace('PT/TT/','').replace('/','_'); 
    if any(f.startswith(n+'__') for f in os.listdir(out)): continue
    try:
        F=[x['id'] for x in json.loads(get(A+i+'?max=1000'))['results']]
        for k,f in enumerate(F[:mx]): 
            b=get(A+'dissemination?fileId='+f)
            if b[:2]!=b'\xff\xd8': print('NOTJPG',n,k); continue
            open(f'{out}/{n}__{k+1}.jpg','wb').write(b)
        print('ok',n,p[2],len(F),flush=True)
    except urllib.error.HTTPError as e:
        print('HTTP',e.code,n,flush=True)
        if e.code in(403,429): sys.exit()
    except Exception as e: print('ERR',e,n,flush=True)
print('finished',len(R))
