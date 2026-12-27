# covers.py : Frankfurt fragments that are binding covers, whose canvases the end-leaf filter had left out
import json,os,re,subprocess,time,sys
O=json.load(open('early.json',encoding='utf-8')); W=['Fragm. lat. X 55','Fragm. lat. I 24','Fragm. lat. VII 22','Fragm. lat. VII 90','Fragm. lat. VII 11','Fragm. lat. I 14']
for i,o in O.items():
    if o['sh'] not in W: continue
    n=re.sub('[^0-9A-Za-z]+','_','Frankf_'+o['sh']); os.makedirs('img3/'+n,exist_ok=True)
    cv=json.load(open(f'man/{i}.json',encoding='utf-8'))['sequences'][0]['canvases']
    for j,c in enumerate(cv):
        f=f'img3/{n}/{j:04d}.jpg'
        if os.path.exists(f): continue
        s=c['images'][0]['resource']['service']; s=s[0] if isinstance(s,list) else s
        q=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',s['@id'].rstrip('/')+'/full/700,/0/default.jpg'],capture_output=True,text=True).stdout
        if q in('403','429'): print('BLOCKED'); sys.exit()
        if q!='200': print('fail',q,n,j)
        time.sleep(2)
    print(n,len(cv))
