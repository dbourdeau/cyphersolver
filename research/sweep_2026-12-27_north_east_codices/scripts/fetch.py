# fetch.py listfile(url<TAB>path) gap ; one host per process, stop at 403/429
import sys,os,time,subprocess
gap=float(sys.argv[2]); last=0
for l in open(sys.argv[1],encoding='utf-8'):
    if '\t' not in l: continue
    u,f=l.rstrip('\n').split('\t')
    if os.path.exists(f) and os.path.getsize(f)>300: continue
    os.makedirs(os.path.dirname(f) or '.',exist_ok=True)
    w=gap-(time.time()-last)
    if w>0: time.sleep(w)
    last=time.time()
    r=subprocess.run(['curl','-sL','-m','90','-A','manuscript-research-script/1.0','-o',f+'.part','-w','%{http_code}',u.replace(' ','%20')],capture_output=True,text=True).stdout
    if r in('403','429','405'): print('BLOCKED',r,u,flush=True); break
    if r!='200' or not os.path.exists(f+'.part'): print('fail',r,u,flush=True); continue
    os.replace(f+'.part',f)
print('DONE',flush=True)
