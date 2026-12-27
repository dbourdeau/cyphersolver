# plain-text layer of each volume, one request at a time
import urllib.request,urllib.parse,json,time,os,sys,re
sys.stdout.reconfigure(encoding='utf8')
D=json.load(open('ids.json',encoding='utf8'))
def pri(x):
    t=(x.get('title') if isinstance(x.get('title'),str) else ' '.join(x.get('title',['']))).lower()
    p=5
    for i,k in enumerate(['codices latini','codicum latin','manuscriptorum','manuscrits','handschriften','manoscritti','glossen','cavensis','portugaliae','sagrada','chartes','cartul','chartul','diplomat','schreib','palaeog']): 
        if k in t: p=min(p,1 if i<11 else 2)
    if re.search('arab|orient|hebr|syriac|persan|turc|chinois|sanscri|slav|mexic|musi',t): p=9
    return p
D.sort(key=pri); print(len(D))
for x in D:
    i=x['identifier']; f='tx/'+i+'.txt'
    if os.path.exists(f) or pri(x)==9: continue
    u='https://archive.org/download/%s/%s_djvu.txt'%(i,urllib.parse.quote(i))
    r=b''
    for t in range(3):
        try: r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'manuscript-research-script/1.0'}),timeout=90).read(); break
        except urllib.error.HTTPError as e:
            if e.code in(403,429): print('STOP',e.code); sys.exit()
            if e.code in(401,404): break
            time.sleep(15)
        except Exception as e: time.sleep(15)
    open(f,'wb').write(r); print(len(r),i,str(x.get('title'))[:70]); time.sleep(2)
print('END')
