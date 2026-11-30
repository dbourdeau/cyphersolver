"""Contact sheet: python -I contact.py out.jpg file1 file2 ... (or a glob list)."""
import sys,os
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
out=sys.argv[1]; fs=sys.argv[2:]
T=260; cols=min(6,len(fs)) or 1; rows=(len(fs)+cols-1)//cols
sheet=Image.new('RGB',(cols*T,rows*(T+16)),'white'); d=ImageDraw.Draw(sheet)
for i,f in enumerate(fs):
    try: im=Image.open(f).convert('RGB')
    except Exception as e: continue
    im.thumbnail((T-6,T-6)); x=(i%cols)*T; y=(i//cols)*(T+16)
    sheet.paste(im,(x+3,y+3)); d.text((x+3,y+T),os.path.basename(f)[:40]+' %dx%d'%Image.open(f).size,fill='black')
sheet.save(out,quality=80)
