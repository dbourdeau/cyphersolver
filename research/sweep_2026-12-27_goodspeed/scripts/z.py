# z.py doc canvasindex x,y,w,h(pct) width out : zoom of a Goodspeed page
import sys,json,subprocess,os,site; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageOps
doc,j,box,w,out=sys.argv[1:6]; d=json.load(open(f'man/{doc}.json',encoding='utf-8')); cv=(d['sequences'][0]['canvases'] if 'sequences' in d else d['items']); c=cv[int(j)]
if 'images' in c: r=c['images'][0]['resource']; s=r.get('service'); s=s[0] if isinstance(s,list) else s; b=s.get('@id') if s else r['@id']
else: r=c['items'][0]['items'][0]['body']; s=r.get('service'); s=s[0] if isinstance(s,list) else s; b=(s.get('@id') or s.get('id')) if s else r['id']
u=b+f'/pct:{box}/{w},/0/default.jpg'; print(u, subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',out,'-w','%{http_code}',u],capture_output=True,text=True).stdout)
ImageOps.autocontrast(ImageOps.grayscale(Image.open(out)),cutoff=1).save(out)
