# hiw.py folder leafindex region width out  : hi-res crop from the manifest's image service (lane west)
import json,sys,re,os,subprocess
n,j,reg,w,out=sys.argv[1:6]; O=json.load(open('early.json',encoding='utf-8')); hid=None
for i,o in O.items():
    if re.sub(r'[^0-9A-Za-z]+','_',(o['city'] or '')[:6]+'_'+(o['sh'] or i))[:60]==n and os.path.exists(f'man/{i}.json'): hid=i
d=json.load(open(f'man/{hid}.json',encoding='utf-8')); cv=d['sequences'][0]['canvases'] if 'sequences' in d else d['items']
def lab(c):
    l=c.get('label')
    if isinstance(l,dict): l=next(iter(l.values()))
    if isinstance(l,list): l=l[0]
    if isinstance(l,dict): l=l.get('@value','')
    return str(l or '')
cv=[c for c in cv if not re.search(r'cover|spine|edge|ruler|scale|colou?r|farb|schnitt|deckel(?!.*innen)|rücken|einband(?!.*innen)|maßstab|target|r.ckseite',lab(c),re.I)]
c=cv[int(j)]
r=c['images'][0]['resource'] if 'images' in c else c['items'][0]['items'][0]['body']
s=r.get('service'); s=s[0] if isinstance(s,list) else s
b=(s.get('@id') or s.get('id')).rstrip('/')
u=f'{b}/{reg}/{w},/0/default.jpg'; print(hid,lab(c),r.get('width'),r.get('height'),u)
print(subprocess.run(['curl','-s','-L','-m','90','-A','manuscript-research-script/1.0','-o',out,'-w','%{http_code} %{size_download}',u],capture_output=True,text=True).stdout)
