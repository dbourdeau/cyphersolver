"""Fake ciphers planted in whole page images, then the page is read again from the start (layout, lines, letters).
usage: recall_page.py dir model.mlmodel [page number]  (one process per page is safer: the reader sometimes crashes)   (dir: pages.json + NN.jpg, and k/ with pages that hold the letter k)  Writes dir/page/NN.json; a finished page is skipped.
Sizes: word (one word in each of two lines), line (two whole lines), three (three lines running).  Kinds: same (every vowel replaced by another copy of
itself, the damage of pasting alone), v1 (a>b e>f i>k o>p u>x in every word of 3+ letters), rev (letters of every word of 3+ letters turned round).
Places are chosen from line quality only, not from whether the words were read correctly.  Letters come from the same page; a letter the page lacks is
borrowed from the page nearest in date and scaled."""
import sys,os,json,re,random,unicodedata,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from scipy.ndimage import percentile_filter
import recall_img as ri
from recall_img import reader,norm,ink,bounds,tokens,NEXT
from kraken import blla
from kraken.lib.segmentation import extract_polygons
def flat(im):
    a=np.array(im).astype(np.float32);s=im.resize((max(1,im.width//16),max(1,im.height//16)),Image.BILINEAR)
    b=percentile_filter(np.array(s),80,size=9);b=np.array(Image.fromarray(b).resize(im.size,Image.BILINEAR)).astype(np.float32)
    return np.clip(a/np.maximum(b,40)*215,0,255).astype(np.uint8)
def match(g,s):
    """letter g with the parchment and ink tone of strip s"""
    g=g.astype(np.float32);b0,i0=np.percentile(g,70),np.percentile(g,3);b1,i1=np.percentile(s,75),np.percentile(s,3)
    return np.clip(b1-(b0-g)*(b1-i1)/max(b0-i0,20),0,255).astype(np.uint8)
def merge(o):
    """a combining mark belongs to the letter before it"""
    q=[]
    for ch,x,c in o:
        if q and all(unicodedata.combining(k) for k in ch):q[-1]=(q[-1][0]+ch,q[-1][1],min(c,q[-1][2]))
        else:q.append((ch,x,c))
    return q
def full(im,read):
    """the page as the reader sees it: list of (baseline, text)"""
    seg=blla.segment(im,device='cpu');R=[]
    for li,l in extract_polygons(im,seg):
        if li.width<12 or li.height<8:continue
        try:o=read(li)
        except Exception:continue
        R.append(([list(map(int,p)) for p in l.baseline],[list(map(int,p)) for p in l.boundary],''.join(c for c,_,_ in o),float(np.mean([c for *_,c in o])) if o else 0.))
    return R
def strips(a,L,read):
    """every line of the page cut out straight along its baseline"""
    C=[(np.mean([p[0] for p in b]),np.mean([p[1] for p in b]),b[-1][0]-b[0][0]) for b,*_ in L];D=[]
    for i,(x,y,w) in enumerate(C):
        v=[Y-y for X,Y,W in C if Y>y+5 and abs(X-x)<max(W,w)*.5]
        if v:D.append(min(v))
    sp=float(np.median(D)) if D else 50.;up,dn=int(.74*sp),int(.34*sp);S=[]
    for b,_,t,c in L:
        X=[p[0] for p in b];Y=[p[1] for p in b];x0,x1=max(0,min(X)-4),min(a.shape[1],max(X)+6)
        if x1-x0<6*sp or X!=sorted(X):S.append(None);continue
        xs=np.arange(x0,x1);ys=np.interp(xs,X,Y).astype(int);I=np.clip(ys[None]+np.arange(-up,dn)[:,None],0,a.shape[0]-1)
        s=a[I,xs[None]];o=merge(read(Image.fromarray(s)))
        S.append(None if len(o)<8 else dict(s=s,I=I,xs=xs,o=o,B=bounds(s,o),c=float(np.mean([q[2] for q in o]))))
    return S,sp,up
def shapes(S):
    bank={c:[] for c in 'aeioubfkpx'};h=[]
    for q in S:
        if not q:continue
        col=ink(q['s']).sum(0);col=col/max(1e-6,np.percentile(col,75));B=q['B']
        for i,(ch,_,cf) in enumerate(q['o']):
            n=norm(ch);g=q['s'][:,B[i]:B[i+1]]
            if g.shape[1]<3:continue
            if n in 'nmu' and cf>.95:
                r=ink(g).sum(1);r=np.flatnonzero(r>.35*r.max());h.append(r.min())
            if n in bank and len(ch)==1 and cf>.9 and ch==ch.lower() and ch!='v' and g.shape[1]<1.3*g.shape[0]:bank[n].append((col[B[i]]+col[min(B[i+1],len(col)-1)],g))
    for c in bank:bank[c]=[g for _,g in sorted(bank[c],key=lambda t:t[0])[:12]]   # the cleanest cuts
    return bank,(float(np.median(h)) if h else 0.)
def edit(q,W,kind,get,rng):
    """new line image; W = token lists to treat. Returns image and the text written"""
    s,B,o=q['s'],q['B'],q['o'];T={i:t for t in W for i in t};P=[s[:,:B[0]]];txt=''
    i=0;n=len(o)
    while i<n:
        if i in T and kind=='rev':
            t=T[i]
            for k in reversed(t):P.append(s[:,B[k]:B[k+1]]);txt+=o[k][0]
            i=t[-1]+1;continue
        c=norm(o[i][0])
        if i in T and c in NEXT:
            d=NEXT[c] if kind=='v1' else c;P.append(match(get(d,rng),s));txt+=d
        else:P.append(s[:,B[i]:B[i+1]]);txt+=o[i][0]
        i+=1
    P.append(s[:,B[-1]:]);z=np.concatenate([p for p in P if p.shape[1]],1)
    return np.array(Image.fromarray(z).resize((s.shape[1],s.shape[0]),Image.LANCZOS)),txt
if __name__=='__main__':
    d,mod=sys.argv[1:3];only=int(sys.argv[3]) if len(sys.argv)>3 else None;import pickle,torch;torch.set_num_threads(int(os.environ.get('T','4')));torch.backends.mkldnn.enabled=os.environ.get('MKL','1')=='1';os.makedirs(d+'/page',exist_ok=True);read=reader(mod);J=json.load(open(d+'/pages.json'));K=json.load(open(d+'/k/pages.json'));BK=[]
    src=[(f'{d}/{i:02d}.jpg',p[2],i) for i,p in enumerate(J)]+[(f'{d}/k/{i:02d}.jpg',p[2],-1) for i,p in enumerate(K)];PG={}
    for f,y,i in src:
        if not os.path.exists(f) or os.path.getsize(f)<9999:continue
        im=Image.open(f).convert('L');a=flat(im);ca=f'{d}/page/first_{os.path.basename(os.path.dirname(f))}_{os.path.basename(f)}.pkl'
        if os.path.exists(ca):L,S,sp,up,b,xh=pickle.load(open(ca,'rb'))
        else:
            L=full(Image.fromarray(a),read);S,sp,up=strips(a,L,read);b,xh=shapes(S);pickle.dump((L,S,sp,up,b,xh),open(ca+'.part','wb'));os.replace(ca+'.part',ca)
        BK.append((y,b,up-xh,up,f))
        if i>=0 and only in(None,i):PG[i]=(im,a,L,S,sp,up,b,up-xh)
        print(f[-8:],y,'lines',len(L),'usable',sum(q is not None for q in S),'spacing',round(sp),'x-height',round(up-xh),'k',len(b['k']),flush=True)
    for i,(im,a,L,S,sp,up,b,xh) in PG.items():
        out=f'{d}/page/{i:02d}.json'
        if os.path.exists(out):continue
        t0=time.time();rng=random.Random(100+i);y=J[i][2];H=S and next(q['s'].shape[0] for q in S if q)
        bor={}
        for c in 'aeioubfkpx':
            if len(b[c])>=(1 if c in 'bfkpx' else 2):bor[c]=b[c];continue
            G=[]
            for yy,bb,xx,uu,f in sorted(BK,key=lambda t:abs(t[0]-y)):
                if bb[c] and xx>4:
                    for g in bb[c][:4]:
                        r=xh/xx;z=np.array(Image.fromarray(g).resize((max(3,round(g.shape[1]*r)),max(3,round(g.shape[0]*r))),Image.LANCZOS));u=round(uu*r);q=np.full((H,z.shape[1]),int(np.percentile(z,70)),np.uint8)
                        y0=up-u;a0,a1=max(0,y0),min(H,y0+z.shape[0]);q[a0:a1]=z[a0-y0:a1-y0];G.append(q)
                    break
            bor[c]=G
        lent=[c for c in bor if bor[c] is not b[c]];get=lambda c,r:r.choice(bor[c])
        wid=np.median([len(q['xs']) for q in S if q])
        def words(q):return [t for t in tokens(q['o']) if sum(norm(q['o'][k][0]).isalpha() for k in t)>=3]
        ok=[k for k,q in enumerate(S) if q and q['c']>.85 and len(q['xs'])>.75*wid and len(words(q))>=3 and not any(ch.isdigit() for ch,*_ in q['o'])]
        res=dict(i=i,man=J[i][0],id=J[i][1],d=y,p=J[i][3],w=im.width,h=im.height,sp=sp,lent=lent,runs=[dict(size='none',kind='raw',lines=full(im,read),plant=[]),dict(size='none',kind='none',lines=L,plant=[])])
        rng.shuffle(ok);pick={}
        two=ok[:1]+[k for k in ok[1:] if abs(k-ok[0])>=8][:1] if ok else [];pick['word']=pick['line']=two
        tri=[k for k in ok if k+1 in ok and k+2 in ok];pick['three']=[tri[0],tri[0]+1,tri[0]+2] if tri else []
        for size in('word','line','three'):
            if not pick[size]:continue
            sel={}
            for k in pick[size]:
                W=words(S[k])
                if size=='word':
                    W=[t for t in W if len(t)>=6 and sum(norm(S[k]['o'][m][0]) in NEXT for m in t)>=2] or [max(W,key=len)];W=[rng.choice(W)]
                sel[k]=W
            for kind in('same','v1','rev'):
                e=a.copy();pl=[]
                for k,W in sel.items():
                    q=S[k];s,txt=edit(q,W,kind,get,random.Random(i*100+k));e[q['I'],q['xs'][None]]=s
                    pl.append(dict(line=k,base=L[k][0],plain=''.join(c for c,*_ in q['o']),text=txt,words=[''.join(q['o'][m][0] for m in t) for t in W]))
                pi=Image.fromarray(e);res['runs'].append(dict(size=size,kind=kind,plant=pl,lines=full(pi,read)))
                if size=='line':pi.save(f'{d}/page/{i:02d}_{kind}.png')
        json.dump(res,open(out,'w'));print('page',i,J[i][1][-14:],'lent',''.join(lent),round(time.time()-t0),'s',flush=True)
