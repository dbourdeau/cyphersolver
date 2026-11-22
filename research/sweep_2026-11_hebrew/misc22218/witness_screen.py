from pathlib import Path
import sys
from PIL import Image,ImageDraw
import cv2,numpy as np
sys.path.insert(0,str(Path.cwd()/"research/sweep_2026-11_hebrew/misc22218"))
import find_signs as f
root=Path(sys.argv[1])
rows=[("22.218 control",["ts22218-side1.jpg"]),("K24.23",sorted(root.glob("MS-TS-K-00024-00023*.jpg"))),("Misc.11.91",sorted(root.glob("MS-TS-MISC-00011-00091*.jpg"))),("Misc.10.60",sorted(root.glob("MS-TS-MISC-00010-00060*.jpg"))),("ENA 3211.1",["ena3211one0.jpg","ena3211one1.jpg"]),("ENA 3211.2",["ena3211recto.jpg","ena3211verso.jpg"])]
out=Image.new("RGB",(880,len(rows)*122),"white");d=ImageDraw.Draw(out);ex=f.templates()
for r,(name,files) in enumerate(rows):
 for i,file in enumerate(files):
  a=Image.open(root/file).convert("RGB")
  if name.startswith("ENA"):
   boxes={"ena3211one0.jpg":(.20,.29,.62,.85),"ena3211one1.jpg":(.25,.31,.67,.88),"ena3211recto.jpg":(.24,.26,.71,.85),"ena3211verso.jpg":(.20,.26,.65,.85)}
   region=boxes[str(file)]
  else:
   region=(.07,.04,.94,.85)
  a=a.crop(tuple(round(v*(a.width if j%2==0 else a.height)) for j,v in enumerate(region)))
  a.thumbnail((1600,2000))
  candidates=[]
  for rot in (0,90,180,270):
   im=a.rotate(rot,expand=True);gray=cv2.resize(np.asarray(im.convert("L")),None,fx=.6,fy=.6)
   val,x,y,step,h=max(f.rank_runs(gray,f.responses(gray,ex,h),h) for h in (13,19,26,34,43))
   box=[round(v/.6) for v in (x-h,y-h,x+6*step+h,y+h)]
   candidates.append((val,rot,im.crop(box)))
  val,rot,im=max(candidates,key=lambda item:item[0]); print(name,i+1,rot,round(val,3),flush=True)
  im.thumbnail((420,91));out.paste(im,(440*i,r*122+25));d.text((440*i+6,r*122+5),f"{name}  image {i+1}   {rot} degrees CCW   {val:.3f}",fill="black")
out.save(f.HERE/"witness-screen.jpg",quality=94)
