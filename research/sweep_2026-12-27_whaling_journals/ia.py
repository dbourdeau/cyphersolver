"""usage: ia.py id from to [step] [width]; 2.5 s apart, stop at 403/429"""
import sys,os,subprocess,time,json
i=sys.argv[1];a=int(sys.argv[2]);b=int(sys.argv[3]);st=int(sys.argv[4]) if len(sys.argv)>4 else 1;w=sys.argv[5] if len(sys.argv)>5 else '1000'
os.makedirs('img/'+i,exist_ok=True)
for n in range(a,b,st):
    f=f'img/{i}/{n:04d}.jpg'
    if os.path.exists(f) or os.path.exists('STOP'): continue
    for t in (1,2):
        c=subprocess.run(['curl','-sSL','-m','90','-o',f+'.p','-w','%{http_code}',f'https://archive.org/download/{i}/page/n{n}_w{w}.jpg'],capture_output=True,text=True).stdout
        time.sleep(2.5)
        if c in('403','429'): sys.exit('STOP '+c)
        if c=='200': os.rename(f+'.p',f);break
        time.sleep(12)
    else: print('fail',i,n,c,flush=True)
print('done',i,flush=True)
