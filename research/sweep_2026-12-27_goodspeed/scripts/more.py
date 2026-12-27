import json,sys,time,os,subprocess,re
# more.py doc a-b,c ... : extra canvases of one manuscript
doc=sys.argv[1]; d=json.load(open(f'man/{doc}.json',encoding='utf-8')); cv=d['sequences'][0]['canvases'] if 'sequences' in d else d['items']; w=[]
for p in sys.argv[2].split(','):
    a,_,b=p.partition('-'); w+=range(int(a),int(b or a)+1)
for j in w:
    r=cv[j]['images'][0]['resource'] if 'images' in cv[j] else cv[j]['items'][0]['items'][0]['body']; s=r.get('service'); s=s[0] if isinstance(s,list) else s
    f=f'img/{doc}/{j:04d}_x.jpg'
    if os.path.exists(f): continue
    time.sleep(2); c=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',(s.get('@id') or s.get('id'))+'/full/700,/0/default.jpg'],capture_output=True,text=True).stdout
    print(j,c)
    if c in('403','429'): print('STOP'); break
    if c!='200': os.remove(f)
