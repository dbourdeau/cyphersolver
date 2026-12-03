import os,sys
from PIL import Image
bad=0
for d in sys.argv[1:]:
    r=d+'/img'
    for u in os.listdir(r):
        for f in os.listdir(r+'/'+u):
            p=r+'/'+u+'/'+f
            try:
                with Image.open(p) as im: im.load()
            except Exception:
                os.remove(p); bad+=1
print('removed truncated:',bad)
