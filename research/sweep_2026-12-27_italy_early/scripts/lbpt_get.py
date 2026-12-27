import urllib.request,urllib.error,time,os,sys
N={'009':461,'012':273,'017':236,'018':351,'019':190,'021':200,'022':564,'023':600,'026':308,'007':314,'008':318,'040':394,'003':266,'010':868}
def get(k,p):
    f='lbpt/%s/%03d.jpg'%(k,p); os.makedirs('lbpt/'+k,exist_ok=True)
    if os.path.exists(f): return
    u='https://www.librideipatriarchi.it/Archivi/LBPT/Files/pdfs/%s/%03d.jpg'%(k,p)
    try: b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}),timeout=60).read(); open(f,'wb').write(b)
    except urllib.error.HTTPError as e:
        print(e.code,u,flush=True)
        if e.code in (403,429): sys.exit()
    except Exception as e: print(e,u,flush=True)
    time.sleep(2)
for k in N:
    for p in list(range(1,9))+list(range(N[k]-7,N[k]+1)): get(k,p)
for p in range(1,572): get('001',p)
print('DONE')
