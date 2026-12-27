# z.py scan image x,y,w,h(pct) width out : zoom of a Munich page (grey, autocontrast); 2 s before each request
import sys,subprocess,site,time; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageOps
b,i,box,w,out=sys.argv[1:6]; time.sleep(2); b=b.strip("/"); r='full' if box=='full' else 'pct:'+box
u=f'https://api.digitale-sammlungen.de/iiif/image/v2/bsb{b}_{int(i):05d}/{r}/{w},/0/default.jpg'; print(u, subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',out,'-w','%{http_code}',u],capture_output=True,text=True).stdout)
ImageOps.autocontrast(ImageOps.grayscale(Image.open(out)),cutoff=1).save(out)
