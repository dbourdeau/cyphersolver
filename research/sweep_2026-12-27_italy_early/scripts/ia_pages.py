# pages of an archive.org book as jpg. args: identifier first last width outdir
import sys,time,os,urllib.request,urllib.error
i,a,b,w,d=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]; os.makedirs(d,exist_ok=True)
for n in range(a,b+1):
    f='%s/%04d.jpg'%(d,n)
    if os.path.exists(f): continue
    try: open(f,'wb').write(urllib.request.urlopen(urllib.request.Request('https://archive.org/download/%s/page/n%d_w%s.jpg'%(i,n,w),headers={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}),timeout=90).read())
    except urllib.error.HTTPError as e:
        print(n,e.code,flush=True)
        if e.code in (403,429): sys.exit()
    except Exception as e: print(n,e,flush=True)
    time.sleep(2)
print('DONE')
