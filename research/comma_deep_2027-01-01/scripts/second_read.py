"""Second reading of page images: lines found once, each read by two CATMuS models. usage: second_read.py queue_dir out_dir model_a model_b part parts [stop_when_done_file]
queue_dir holds <book>__<page>.jpg as they arrive; each gives out_dir/<name>.json: [x0,y0,x1,y1,text a,conf a,text b,conf b] per line; conf = lowest letter confidence of each word.
Runs until the done file exists and nothing is left. Images are kept."""
import sys,os,json,time,glob,warnings,logging,zlib
warnings.filterwarnings('ignore');logging.disable(logging.WARNING)
import torch;torch.set_num_threads(int(os.environ.get('READ_THREADS','3')))
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from kraken import blla
from kraken.lib.segmentation import extract_polygons
import numpy as np,recall_img as RI
Image.MAX_IMAGE_PIXELS=None
def words(o):return ''.join(c for c,_,_ in o),[round(float(min(o[i][2] for i in t)),2) for t in RI.tokens(o)]
def page(f,A,B):
    im=Image.open(f).convert('L');s=min(1,2000/im.height) if im.width<im.height else min(1,2800/im.width)
    if s<1:im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    seg=blla.segment(im,device='cpu');o=[]
    for li,ln in extract_polygons(im,seg):
        if li.width<25 or li.height<8:continue
        try:a=Image.fromarray(RI.clean(li));ta,ca=words(A(a));tb,cb=words(B(a))
        except Exception:continue
        q=np.array(ln.boundary);o.append([*map(int,(*q.min(0),*q.max(0))),ta,ca,tb,cb])
    return dict(size=im.size,lines=o)
if __name__=='__main__':
    q,od,ma,mb,k,n=sys.argv[1:7];done=sys.argv[7] if len(sys.argv)>7 else None;A,B=RI.reader(ma),RI.reader(mb);k,n=int(k),int(n);os.makedirs(od,exist_ok=True);c=0
    while True:
        end=not done or os.path.exists(done);F=[f for f in sorted(glob.glob(q+'/*.jpg')) if zlib.crc32(os.path.basename(f).encode())%n==k and not os.path.exists(f'{od}/{os.path.basename(f)[:-4]}.json')]
        for f in F:
            t=time.time();b=f'{od}/{os.path.basename(f)[:-4]}.json'
            try:r=page(f,A,B)
            except Exception as e:r=dict(error=repr(e)[:200],lines=[])
            json.dump(r,open(b+'.tmp','w',encoding='utf8'),ensure_ascii=False);os.replace(b+'.tmp',b);c+=1;print(c,os.path.basename(f),len(r['lines']),round(time.time()-t,1),r.get('error',''),flush=True)
        if end and not F:break
        if not F:time.sleep(20)
