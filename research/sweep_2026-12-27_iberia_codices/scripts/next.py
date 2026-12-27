# next.py seenfile outprefix n cellw cols files... : contact sheets of up to n files not seen before
import site,sys; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw
import os
sf,o,n,w,c=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
seen=set(open(sf).read().split('\n')) if os.path.exists(sf) else set()
F=[f for f in sys.argv[6:] if f not in seen][:n]; I=[]
for f in F:
    try: i=Image.open(f).convert('RGB')
    except Exception as e: print('bad',f); continue
    if i.width>3.4*i.height:
        a=i.crop((0,0,i.width//2,i.height)); b=i.crop((i.width//2,0,i.width,i.height)); i=Image.new('RGB',(i.width//2+1,2*i.height)); i.paste(a,(0,0)); i.paste(b,(0,a.height))
    i=i.resize((w,int(i.height*w/i.width))) if i.height<1.25*i.width else i.resize((int(i.width*1.1*w/i.height),int(1.1*w)))
    ImageDraw.Draw(i).text((4,4),os.path.basename(f)[:-4],fill='red',stroke_width=2,stroke_fill='white'); I.append(i)
H=[]; 
for k in range(0,len(I),c): H.append(max(i.height for i in I[k:k+c]))
if I:
    S=Image.new('RGB',(w*c,sum(H))); y=0
    for k in range(0,len(I),c):
        for j,i in enumerate(I[k:k+c]): S.paste(i,(j*w,y))
        y+=H[k//c]
    S.save(o); print(o,S.size,len(F)); open(sf,'a').write('\n'.join(F)+'\n')
else: print('none')
