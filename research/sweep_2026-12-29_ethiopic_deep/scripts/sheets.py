"""Two pages (or one opening) per sheet, 1600 px wide. usage: sheets.py SRC DST PREFIX"""
import sys,os,glob
from PIL import Image
src,dst,pre=sys.argv[1:4]; os.makedirs(dst,exist_ok=True)
F=sorted(glob.glob(src+'/*.jpg')); i=0
while i<len(F):
    a=Image.open(F[i]).convert('RGB'); n=os.path.basename(F[i])[:-4]
    if a.size[0]<a.size[1] and i+1<len(F):
        b=Image.open(F[i+1]).convert('RGB'); m=os.path.basename(F[i+1])[:-4]; h=min(a.size[1],b.size[1]); a=a.resize((a.size[0]*h//a.size[1],h)); b=b.resize((b.size[0]*h//b.size[1],h))
        s=Image.new('RGB',(a.size[0]+b.size[0],h)); s.paste(a,(0,0)); s.paste(b,(a.size[0],0)); i+=2; n+='-'+m
    else: s=a; i+=1
    o=f'{dst}/{pre}_{n}.jpg'
    if not os.path.exists(o): s=s.resize((1600,s.size[1]*1600//s.size[0])) if s.size[0]>1600 else s; s.save(o,quality=82)
print(pre,len(os.listdir(dst)))
