# sequential polite fetch: worker w of n over a url list
import subprocess,sys,time,os
lst,out,w,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); T0=time.time(); bad=[]
for l in open(lst).read().splitlines()[w::n]:
    i,W,H,u=l.split(' ',3); u=u.strip(); p=f'{out}/{int(i):03d}.jpg'
    if os.path.exists(p) and os.path.getsize(p)>2000: continue
    if time.time()-T0>75: bad.append(i+':time'); continue
    r=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0','-o',p,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    if r!='200':
        bad.append(f'{i}:{r}'); os.path.exists(p) and os.remove(p)
        if r in('403','429'): break
    time.sleep(.8)
print('worker',w,'bad',bad)
