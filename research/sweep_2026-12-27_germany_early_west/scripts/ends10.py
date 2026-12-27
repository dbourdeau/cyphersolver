# ends10.py manifest name n : first and last n leaves of one Kassel book at 10 s, page download paused meanwhile
import json,sys,os,re,subprocess,time
d=json.load(open(sys.argv[1],encoding='utf-8')); n=sys.argv[2]; k=int(sys.argv[3]); cv=d['sequences'][0]['canvases'] if 'sequences' in d else d['items']; N=len(cv); os.makedirs('img3/'+n,exist_ok=True); print(n,N,flush=True)
open('pause_orka','w').close()
try:
    for j in list(range(min(k,N)))+list(range(max(k,N-k),N)):
        c=cv[j]; r=c['images'][0]['resource'] if 'images' in c else c['items'][0]['items'][0]['body']; s=r['service']; s=s[0] if isinstance(s,list) else s
        time.sleep(10); f=f'img3/{n}/{j:04d}_{re.sub("[^0-9A-Za-z]+","_",str(c.get("label")))[:16]}.jpg'
        q=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',(s.get('@id') or s.get('id')).rstrip('/')+'/full/700,/0/default.jpg'],capture_output=True,text=True).stdout
        if q!='200': print(q,j,flush=True); 
        if q in('403','429'): break
finally:
    time.sleep(10); os.remove('pause_orka'); print('END',flush=True)
