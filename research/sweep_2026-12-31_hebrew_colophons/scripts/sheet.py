"""sheet.py DIR OUT N COLS: contact sheets, N images a sheet, numbered"""
import sys,glob,os; from PIL import Image,ImageDraw
d,o,n,c=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); F=sorted(glob.glob(d+'/*.jpg')); os.makedirs(o,exist_ok=True); a=int(sys.argv[5]) if len(sys.argv)>5 else 0
for k in range(a,len(F),n):
    I=[Image.open(f).convert('L') for f in F[k:k+n]]; w=max(i.width for i in I);h=max(i.height for i in I); r=(len(I)+c-1)//c
    S=Image.new('L',(w*c,(h+16)*r),255); D=ImageDraw.Draw(S)
    for j,i in enumerate(I): S.paste(i,((j%c)*w,(j//c)*(h+16)+16)); D.text(((j%c)*w+4,(j//c)*(h+16)+2),os.path.basename(F[k+j])[:-4],fill=0)
    S.save(f'{o}/s{k:04d}.jpg',quality=80)
