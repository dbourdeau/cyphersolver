import sys,os; from PIL import Image,ImageDraw
out,cols,w,*fs=sys.argv[1:]; cols=int(cols); w=int(w)
ims=[]
for f in fs:
    im=Image.open(f).convert('RGB'); im=im.resize((w,int(im.height*w/im.width))); ImageDraw.Draw(im).text((5,5),os.path.basename(f),fill=(255,0,0)); ims.append(im)
h=max(i.height for i in ims); rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*w,rows*h))
for k,i in enumerate(ims): S.paste(i,((k%cols)*w,(k//cols)*h))
S.save(out,quality=85)
