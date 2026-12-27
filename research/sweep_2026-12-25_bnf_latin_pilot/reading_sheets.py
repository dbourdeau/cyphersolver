"""Reading sheets: one opening or two single pages each, labelled with shelfmark and view."""
# sheets of pages not yet read: python sheet2.py <lo> <hi> <outdir>
import sys,json,os,glob
from PIL import Image,ImageDraw
lo,hi,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; os.makedirs(out,exist_ok=True)
P=json.load(open('pick50.json',encoding='utf8')); tot=0
for n in range(lo,hi):
    if not os.path.exists(f'st2/{n:02d}.json'): continue
    S=json.load(open(f'st2/{n:02d}.json')); old=set(S.get('old',[])); buf=[]; c=0; sm=P[n]['title'].split(' .')[0]
    def flush():
        global buf,c,tot
        if not buf: return
        w=sum(i.width for _,i in buf); h=max(i.height for _,i in buf); I=Image.new('L',(w,h+18),255); d=ImageDraw.Draw(I); x=0
        for v,i in buf: I.paste(i,(x,18)); d.text((x+5,3),f'{sm} view {v}',fill=0); x+=i.width
        I.save(f'{out}/{n:02d}_{c}.jpg',quality=85); c+=1; tot+=1; buf=[]
    for v in sorted(int(k) for k,x in S.items() if k.isdigit() and x in('a','z','faint') and k not in old):
        f=f'img/{n:02d}_{v:04d}.jpg'
        if not os.path.exists(f): continue
        im=Image.open(f).convert('L')
        if im.width>im.height: flush(); buf=[(v,im)]; flush()
        else:
            buf.append((v,im.resize((750,int(im.height*750/im.width)))))
            if len(buf)==2: flush()
    flush()
print(out,tot)
