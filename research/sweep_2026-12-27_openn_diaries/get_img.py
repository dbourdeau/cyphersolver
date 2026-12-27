"""Download OPenn web JPEGs of whole volumes, one request per 3.05 s; stop at 403/429 or when STOP exists.
usage: get_img.py <volume id> ..."""
import re,subprocess,time,os,sys
H='https://openn.library.upenn.edu'
paths={}
for u in re.findall(r'href="(/Data/[^"]+_TEI\.xml)"',open('diaries.html').read()):
    paths[os.path.basename(u)[:-8]]=u.rsplit('/',1)[0]
for v in sys.argv[1:]:
    os.makedirs('img/'+v,exist_ok=True)
    for i,g in enumerate(re.findall(r'url="(web/[^"]+)"',open(f'tei/{v}_TEI.xml',encoding='utf8').read())):
        f=f'img/{v}/{i:04d}.jpg'
        if os.path.exists(f): continue
        if os.path.exists('STOP'): sys.exit('stopped')
        for t in (1,2):
            c=subprocess.run(['curl','-s','-m','60','-o',f+'.p','-w','%{http_code}',f'{H}{paths[v]}/{g}'],capture_output=True,text=True).stdout
            time.sleep(3.05)
            if c in('403','429'): sys.exit('STOP '+c)
            if c=='200': os.rename(f+'.p',f);break
            time.sleep(20)
        else: print('fail',v,g,c,flush=True)
    print('done',v,flush=True)
