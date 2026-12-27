import json,subprocess,time,os,sys
c=json.load(open('z/laud442.json',encoding='utf8'))['sequences'][0]['canvases']
n=len(c); o=[*range(2,12),*range(n-14,n-6)]; o+=[i for i in range(12,n-14) if i not in o]
for i in o:
    p=f"l442/{i:04d}_{c[i]['label'].replace(' ','').replace('fol.','')}.jpg"
    if os.path.exists(p) and os.path.getsize(p)>2000: continue
    t=time.time(); r=subprocess.run(['curl','-s','-L','-m','60','-A','Mozilla/5.0','-o',p,'-w','%{http_code}',c[i]['images'][0]['resource']['service']['@id']+'/full/480,/0/default.jpg'],capture_output=True,text=True).stdout
    print(p,r,round(time.time()-t,1),flush=True)
    if r in('403','429'): sys.exit()
    time.sleep(1.8)
