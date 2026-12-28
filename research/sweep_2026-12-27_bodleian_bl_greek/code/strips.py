"""Stack top-margin strips (from tops_get.py) into sheets: 2 columns x 8 rows, labelled. usage: python3 strips.py <dir> <outdir>"""
import sys,os,re,glob
from PIL import Image,ImageDraw
d,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True)
F=sorted(glob.glob(d+'/fol_*.jpg'),key=lambda f:int(re.search(r'fol_(\d+)',f).group(1)))
W=700; per=16
for k in range(0,len(F),per):
    ims=[(os.path.basename(f)[:-4],Image.open(f).convert('RGB')) for f in F[k:k+per]]
    ims=[(l,i.resize((W,int(i.height*W/i.width)))) for l,i in ims]
    H=max(i.height for _,i in ims)+18; rows=(len(ims)+1)//2
    sh=Image.new('RGB',(2*W+10,rows*H),'white'); dr=ImageDraw.Draw(sh)
    for j,(l,i) in enumerate(ims):
        x,y=(j%2)*(W+10),(j//2)*H; sh.paste(i,(x,y+16)); dr.text((x+3,y+2),l,fill='red')
    sh.save(f'{out}/strips_{k//per:02d}.jpg',quality=80)
print(len(F),'strips')
