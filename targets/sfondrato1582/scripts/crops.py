import sys,pathlib
from PIL import Image
S=pathlib.Path(sys.argv[1]); D=S/'suite/bandes'
P=[('p01','3579162/02'),('p02','3579169/02'),('p03','3579169/03'),('p04','3579169/04'),('p05','3579171/02'),('p06','3579171/03'),('p07','3579171/04'),('p08','3579171/05'),('p09','3579177/02'),('p10','3579177/03'),('p11','3579169/01'),('p12','3579169/05'),('p13','3579177/01')]
for n,f in P:
    d=D/n; d.mkdir(parents=True,exist_ok=False); im=Image.open(S/'images-privees'/(f+'.jpg')).convert('RGB'); w,h=im.size
    im.save(d/'page.png')
    hb=210; st=(h-hb)/7
    for i in range(8):
        y=round(i*st)
        for c,(a,b) in {'g':(0,.55),'d':(.45,1)}.items():
            x=im.crop((round(a*w),y,round(b*w),y+hb)); x.resize((x.width*3,x.height*3),Image.LANCZOS).save(d/f'b{i+1}_{c}.png')
