"""crop.py REGION OUTDIR [scale] [parts]: cut a region of the word-list frames at native resolution,
enlarge (default 2x) with autocontrast, split vertically into PARTS pieces (default: about 450 native px each).
Run from the project root with: python3 output/screen_rebels_2026-12-25/blind/crop.py R03 <your folder>"""
import sys,csv,os,math
from PIL import Image,ImageOps
here=os.path.dirname(os.path.abspath(__file__))
reg,out=sys.argv[1],sys.argv[2]; sc=float(sys.argv[3]) if len(sys.argv)>3 else 2.0
r=[x for x in csv.DictReader(open(here+'/regions.tsv'),delimiter='\t') if x['region']==reg][0]
im=Image.open(f"sources/raw/screen_rebels_2026-12-25/m254/M254-006-{r['frame']}.tif").convert('L')
x0,y0,x1,y1=(int(r[k]) for k in ('x0','y0','x1','y1')); h=y1-y0
n=int(sys.argv[4]) if len(sys.argv)>4 else max(1,math.ceil(h/450)); os.makedirs(out,exist_ok=True)
step=math.ceil(h/n)
for i in range(n):
    a=y0+i*step-(30 if i else 0); b=min(y1,y0+(i+1)*step+30)
    c=im.crop((x0,a,x1,b)); c=ImageOps.autocontrast(c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS))
    p=f"{out}/{reg}_{i+1}of{n}.png"; c.save(p); print(p,c.size)
