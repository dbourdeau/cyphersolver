import json,time,urllib.request,os,sys
urls=json.load(open('urls.json'))
for cid,u in urls:
    f=f'raw/{cid}.html'
    if os.path.exists(f): continue
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (research harvest)'}),timeout=30)
        open(f,'wb').write(r.read())
    except Exception as ex:
        print(cid,ex,flush=True)
        if '429' in str(ex) or '403' in str(ex): sys.exit(1)
    time.sleep(3)
print('done')
