"""Polite fetcher: python fetch.py <listfile> (path<TAB>url). 2.1 s per request, stops at the first 403/429."""
import sys,os,subprocess,time
for line in open(sys.argv[1],encoding='utf8'):
    if '\t' not in line: continue
    p,url=line.rstrip('\n').split('\t')[:2]
    if os.path.exists(p) and os.path.getsize(p): continue
    os.makedirs(os.path.dirname(p) or '.',exist_ok=True)
    t0=time.time()
    r=subprocess.run(['curl','-s','-L','-m','30','-A','manuscript-research-script/1.0','-o',p,'-w','%{http_code} %{size_download}',url],capture_output=True,text=True).stdout
    print(p,r,flush=True)
    if r[:3] in('403','429'):
        if os.path.exists(p): os.remove(p)
        print('STOP'); break
    if r[:3]!='200' and os.path.exists(p): os.remove(p)
    time.sleep(max(.5,2.1-(time.time()-t0)))
print('DONE')
