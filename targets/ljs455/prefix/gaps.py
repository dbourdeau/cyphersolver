import numpy as np
from PIL import Image
from scipy import ndimage as nd
def comps(img,x0,y0,x1,y1):
    im=np.array(Image.open(img).convert('RGB').crop((x0,y0,x1,y1))).astype(float)
    g=im.max(2); b=g<105
    b=nd.binary_closing(b,iterations=2)
    lab,n=nd.label(b,np.ones((3,3))); o=[]
    for i,s in enumerate(nd.find_objects(lab)):
        h=s[0].stop-s[0].start;w=s[1].stop-s[1].start;a=(lab[s]==i+1).sum()
        if a>250: o.append((s[1].stop+x0,s[1].start+x0,s[0].start+y0,s[0].stop+y0,a))
    return sorted(o,reverse=True)
import sys
rows={'16':('img/0294_0123.tif',1330,2520,1360,1480),}
if __name__=='__main__':
    im=Image.open('img/0294_0123.tif'); 
    c=comps('img/0294_0123.tif',1430,2860,2480,2990)
    for r in c: print(r[0]-r[1],r[3]-r[2],r)
