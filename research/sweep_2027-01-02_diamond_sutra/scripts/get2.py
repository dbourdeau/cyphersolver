import subprocess,sys,time,os
b,w,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); bad=[]; ok=0
for l in open(b+'/all.urls').read().splitlines()[w::n]:
    m,i,u=l.split(' ',2); p=f'{b}/img/{m}/{int(i):03d}.jpg'
    if os.path.exists(p) and os.path.getsize(p)>2000: ok+=1; continue
    r=subprocess.run(['curl','-sL','-m','60','-A','Mozilla/5.0','-o',p,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    if r=='200': ok+=1
    else:
        bad.append(f'{m}/{i}:{r}'); os.path.exists(p) and os.remove(p)
        if r in('403','429'): break
    time.sleep(.8)
print('worker',w,'ok',ok,'bad',bad)
