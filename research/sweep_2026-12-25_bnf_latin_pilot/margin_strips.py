"""Head and foot strips of fully fetched volumes. Side margins are not covered."""
# margins of fully fetched volumes: top 15% and bottom 24% of each opening, five openings a sheet
import glob,os
from PIL import Image,ImageDraw
os.makedirs('ms',exist_ok=True); t=0
for n in('07','03'):
    F=sorted(glob.glob(f'full/{n}_*.jpg'))
    for j in range(0,len(F),4):
        rows=[]
        for f in F[j:j+4]:
            i=Image.open(f).convert('L'); w,h=i.size
            for nm,a,b in(('top',0,.15),('foot',.77,1)): c=i.crop((0,int(a*h),w,int(b*h))); rows.append((f'{n} view {int(f[-8:-4])} {nm}',c))
        S=Image.new('L',(max(c.width for _,c in rows),sum(c.height+14 for _,c in rows)),255); d=ImageDraw.Draw(S); y=0
        for l,c in rows: d.text((4,y+1),l,fill=0); S.paste(c,(0,y+14)); y+=c.height+14
        S.save(f'ms/{n}_{j//4:02d}.jpg',quality=85); t+=1
print('strips',t,S.size)
