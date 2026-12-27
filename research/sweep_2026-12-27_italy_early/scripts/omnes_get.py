import urllib.request,urllib.error,time,os,sys
os.makedirs('omnes',exist_ok=True); s=set()
for l in open('omnes.tsv',encoding='utf8'):
    i,_,d=l.split('\t')[:3]
    if i in s: continue
    s.add(i); f='omnes/%s_%s.jpg'%(d,i[-6:])
    if os.path.exists(f): continue
    for z in ('01',):
        u='https://omnes.dbseret.com/montecassino/iiif/2/%s_%s/pct:0,50,100,50/600,/0/default.jpg'%(i,z)
        try: open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}),timeout=60).read())
        except urllib.error.HTTPError as e:
            print(e.code,u,flush=True)
            if e.code in (403,429): sys.exit()
        except Exception as e: print(e,u,flush=True)
        time.sleep(2)
print('DONE',len(s))
