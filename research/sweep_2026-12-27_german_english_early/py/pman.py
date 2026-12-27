import subprocess,time,os,sys
for a in open('pall.lst'):
    d,s=a.strip().split('\t'); p=f'pk/{d}/m.json'; os.makedirs(f'pk/{d}',exist_ok=True)
    if os.path.exists(p): continue
    c=subprocess.run(['curl','-s','-L','-m','60','-A','Mozilla/5.0','-o',p+'.t','-w','%{http_code}',f'https://purl.stanford.edu/{d}/iiif/manifest'],capture_output=True,text=True).stdout
    if c=='200': os.replace(p+'.t',p)
    else: print(s,c,flush=True)
    if c in('403','429'): sys.exit('STOP')
    time.sleep(2)
print('DONE',flush=True)
