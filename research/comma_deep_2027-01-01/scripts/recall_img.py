"""How often does a coded word survive the machine reading?  Real page images, coded words rebuilt from the same scribe's letters.
usage: recall_img.py dir_with_pages.json_and_jpg model.mlmodel df_dir out.json [second_model.mlmodel]
For each page: segment, read, pick common words read without doubt, replace every vowel by the next consonant (a>b e>f i>k o>p u>x)
with letter shapes cut from the same page, read again. 'same' = the same cutting and pasting, but each vowel replaced by another copy of
itself: the damage done by pasting alone. 'line' = every usable word of the line coded."""
import sys,os,json,re,random,glob,warnings,logging
warnings.filterwarnings('ignore');logging.disable(logging.WARNING)
import numpy as np,torch
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kraken import blla
from kraken.lib import models
from kraken.lib.segmentation import extract_polygons
from kraken.lib.dataset import ImageInputTransforms
torch.set_num_threads(4);random.seed(7)
NEXT=dict(zip('aeiou','bfkpx'));BACK={v:k for k,v in NEXT.items()}
def norm(c):return c.lower().replace('v','u').replace('j','i').replace('ſ','s')
def reader(path):
    R=models.load_any(path);b,c,h,w=R.nn.input;pad=16
    tf=ImageInputTransforms(b,h,w,c,(pad,0),R.nn.seg_type=='baselines' and False)
    def read(im):
        t=tf(im);o=R.predict(t.unsqueeze(0))[0];T=R.outputs.shape[2];k=t.shape[2]/T;s=(t.shape[2]-2*pad)/im.width
        return [(ch,((a+z)/2*k+k/2-pad)/s,cf) for ch,a,z,cf in o]
    return read
def clean(li):
    """grey line with the black mask outside the line outline filled with parchment, and the parchment made even"""
    from scipy.ndimage import binary_erosion,label
    a=np.array(li.convert('L')).astype(np.float32);z=a<6;lab,_=label(z);keep=set(lab[0])|set(lab[-1]);m=np.isin(lab,[k for k in keep if k]);
    from scipy.ndimage import binary_dilation
    m=binary_dilation(m,iterations=2);bg=np.percentile(a[~m],80) if (~m).any() else 200
    W=a.shape[1];q=np.array([np.percentile(a[:,max(0,x-25):x+25][~m[:,max(0,x-25):x+25]],80) if (~m[:,max(0,x-25):x+25]).any() else bg for x in range(W)])
    a=a/np.maximum(q,1)*215;a[m]=215;return np.clip(a,0,255).astype(np.uint8)
def ink(a):
    lo,hi=np.percentile(a,2),np.percentile(a,90);return np.clip((hi-a)/max(hi-lo,1),0,1)
def base(a):
    p=ink(a).sum(1);p=np.convolve(p,np.ones(3)/3,'same');d=p[:-4]-p[4:];n=len(p);return int(np.argmax(d[n//3:])+n//3+2)
def bounds(a,o):
    """a cut between every two neighbouring letters: the column with least ink near the midpoint"""
    col=ink(a).sum(0);X=[x for _,x,_ in o];B=[max(0,int(X[0]-12))]
    for l,r in zip(X,X[1:]):
        m=(l+r)/2;q=max(1,(r-l)*.28);i=int(max(0,m-q));z=int(min(len(col)-1,m+q))+1;B.append(i+int(np.argmin(col[i:z])) if z>i else int(m))
    B.append(min(len(col),int(X[-1]+12)));return B
def tokens(o):
    W=[];c=[]
    for i,(ch,_,_) in enumerate(o+[(' ',0,1)]):
        if ch.isspace():
            if c:W.append(c)
            c=[]
        else:c.append(i)
    return W
def build(a,o,B,sub,bank,bs):
    parts=[];prev=0
    for i in sorted(sub):
        g=random.choice(bank[sub[i]]);ga,gb=g;H=a.shape[0];bg=215.
        q=np.full((H,ga.shape[1]),bg,np.float32);dy=bs-gb
        y0=max(0,dy);y1=min(H,ga.shape[0]+dy)
        if y1>y0:q[y0:y1]=ga[y0-dy:y1-dy]
        parts+= [a[:,prev:B[i]].astype(np.float32),q];prev=B[i+1]
    parts.append(a[:,prev:].astype(np.float32));return np.clip(np.concatenate(parts,1),0,255).astype(np.uint8)
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1):c.append(min(p[j]+1,c[-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]
if __name__=='__main__':
    d,mod,vd,of=sys.argv[1:5];import core
    DF=np.load(vd+'/df.npy',mmap_mode='r');read=reader(mod);read2=reader(sys.argv[5]) if len(sys.argv)>5 else None;P=json.load(open(d+'/pages.json'));OUT=[]
    def df(w):x=core.enc(w);p,q=core._h(x,0,len(x));return int(min(DF[p],DF[q]))
    for pi,pg in enumerate(P):
        f=f'{d}/{pi:02d}.jpg'
        if not os.path.exists(f):continue
        im=Image.open(f).convert('L');seg=blla.segment(im,device='cpu');L=[]
        for li,_ in extract_polygons(im,seg):
            if li.width<300 or li.height<20:continue
            a=clean(li);o=read(Image.fromarray(a))
            if len(o)>8:L.append((a,o,bounds(a,o),base(a)))
        bank={c:[] for c in 'aeioubfkpx'}
        for a,o,B,b in L:
            col=ink(a).sum(0)/max(1e-6,np.percentile(ink(a).sum(0),75))
            for i,(ch,_,cf) in enumerate(o):
                n=norm(ch)
                if n in bank and cf>.95 and col[B[i]]<.6 and col[min(B[i+1],len(col)-1)]<.6 and ch==ch.lower() and ch!='v' and 3<B[i+1]-B[i]<80:bank[n].append((a[:,B[i]:B[i+1]],b))
        nw=0
        for a,o,B,b in L:
            col=ink(a).sum(0)/max(1e-6,np.percentile(ink(a).sum(0),75));C=[]
            for t in tokens(o):
                w=''.join(norm(o[i][0]) for i in t)
                if len(w)>=6 and re.fullmatch('[a-z]+',w) and min(o[i][2] for i in t)>.7 and all(col[B[i]]<.8 and col[min(B[i+1],len(col)-1)]<.8 for i in t if norm(o[i][0]) in NEXT) and all(bank[NEXT[c]] and len(bank[c])>1 for c in w if c in NEXT) and df(w)>=25:C.append((t,w))
            if not C:continue
            k=random.choice(C)
            for mode,S in [(m,[k]) for k in random.sample(C,min(3,len(C))) for m in('none','code','same')]+[('line',C)]:
                if mode=='line' and len(C)<2:continue
                sub={i:(NEXT[norm(o[i][0])] if mode not in('same','none') else norm(o[i][0])) for t,w in S for i in t if norm(o[i][0]) in NEXT}
                e=a if mode=='none' else build(a,o,B,sub,bank,b);r=read(Image.fromarray(e));R=[''.join(norm(r[i][0]) for i in t) for t in tokens(r)]
                if read2:r2=read2(Image.fromarray(e));R2=[''.join(norm(r2[i][0]) for i in t) for t in tokens(r2)]
                for t,w in S:
                    want=w if mode in('same','none') else ''.join(NEXT.get(c,c) for c in w);h=min(R or [''],key=lambda x:ed(x,want))
                    h2=min(R2 or [''],key=lambda x:ed(x,want)) if read2 else '';OUT.append((pi,pg[2],mode,w,want,h,ed(h,want),h2,ed(h2,want)))
                if mode=='code' and nw<1:Image.fromarray(e).save(f'{d}/ex_{pi:02d}.png')
            nw+=1
        print(pi,pg[1][-14:],pg[2],'lines',len(L),'tests',nw,'k shapes',len(bank['k']),flush=True);json.dump(OUT,open(of,'w'))
