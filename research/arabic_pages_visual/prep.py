"""Builds the data files of docs/arabic-pages/ from the thumbnails (thumbs.py) and the sweep's score files.
usage: prep.py OUTDIR [--partial]   (--partial: volumes without thumbnails yet get blank pages, for testing)
Page order: shelf mark, then the order of the photographs. One byte of brightness a page, one of marks, and 12-pixel thumbnails in sheets of 4,096 pages."""
import sys,os,re,json,collections,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
D='C:/Users/dbour/bnf_arabe_data/';TH='C:/Users/dbour/arabic_visual_data/th/';OUT=sys.argv[1]+'/';PART='--partial' in sys.argv
os.makedirs(OUT+'t',exist_ok=True)
name={};
for l in open(D+'queue.tsv',encoding='utf-8'):
    a,n,_=l.rstrip('\n').split('\t');name.setdefault(a,n)
pages=collections.defaultdict(dict)
for l in open(D+'scores.tsv',encoding='utf-8'):
    p=l.split('\t',2);q=p[0].rsplit('/',2);pages[q[1]][int(q[2][:-5])]=float(p[1])
def key(a):
    n=name.get(a,'');m=re.match(r'Arabe\s+(\d+)(.*)',n);return (int(m[1]),m[2],a) if m else (99999,n,a)
V=sorted(pages,key=key);N=sum(len(pages[a]) for a in V);print(len(V),'volumes',N,'pages',V[:2],[name.get(a) for a in V[-3:]])
tree={};
for l in open(D+'tree_v2_scores.tsv',encoding='utf-8'):
    p=l.split('\t');s=float(p[2])
    if s>=2: tree[(p[0],int(p[1][:-5]))]=s
grid={}
for f,c in(('grid_scores.tsv',-2),('grid_scores_big.tsv',-3)):
    for l in open(D+f,encoding='utf-8'):
        p=l.split('\t')
        try:s=float(p[1])
        except ValueError:continue
        if s>=c:
            q=p[0].rsplit('/',2);grid[(q[1],int(q[2][:-5]))]=s
mean=np.full(N,235,np.uint8);flag=np.zeros(N,np.uint8);tall=np.zeros(N,np.uint8);S=12;T=np.full((N,S,S),235,np.uint8);wide=0;meas=0;vt=[];i=0;miss=0
land=[];dye=np.zeros(N,np.uint8);rng=np.random.default_rng(7);BAND=[0,15,0,6,9,0,11,15,0,6,14,0,9,0,15,11,0,6,9,0,14,6,0,15]   # the paper tint is ours, one a volume
for a in V:
    vs=sorted(pages[a]);dye[i:i+len(vs)]=BAND[min(23,i*24//N)] if rng.random()<.62 else rng.integers(0,16);vt.append([re.sub(r'^Arabe\s+','',name.get(a,'?')).split('. ')[0],a,i,vs[0],0 if vs==list(range(vs[0],vs[0]+len(vs))) else 1]);f=TH+a+'.npz'
    if os.path.exists(f):
        z=np.load(f);ix={int(v):k for k,v in enumerate(z['v'])};t=z['t'];s=z['s']
        g=t.astype(np.float32)@np.array([.299,.587,.114],np.float32)
        for j,v in enumerate(vs):
            k=ix.get(v)
            if k is None: miss+=1;continue
            mean[i+j]=g[k].mean();T[i+j]=cv2.resize(g[k],(S,S),interpolation=cv2.INTER_AREA).clip(0,255);land.append(s[k,0]/max(1,s[k,1]));tall[i+j]=s[k,0]<s[k,1]
    else: miss+=len(vs)
    for j,v in enumerate(vs): flag[i+j]=(pages[a][v]>=10)|(((a,v) in tree)<<1)|(((a,v) in grid)<<2)
    i+=len(vs)
if PART:   # stand-ins so that the picture can be tried out before every thumbnail is made
    have=np.where(T.reshape(N,-1).std(1)>0)[0];need=np.where(T.reshape(N,-1).std(1)==0)[0];b=np.random.default_rng(1).integers(0,len(have)-400,len(need)//300+1);src=have[(b[np.arange(len(need))//300]+np.arange(len(need))%300)];T[need]=T[src];mean[need]=mean[src];tall[need]=tall[src]
land=np.array(land);por=land<1;print('missing',miss,'wider than tall',(land>1).sum(),'of',len(land),'two-page photographs (wider than 1.1):',(land>1.1).sum())
assert PART or miss==0,miss
print('marked: signs',(flag&1).sum(),'trees',((flag>>1)&1).sum(),'tables',((flag>>2)&1).sum(),'any',(flag>0).sum())
W=1210;H=(N+W-1)//W;M=np.zeros((H*W),np.uint8);M[:N]=mean;FL=np.zeros(H*W,np.uint8);FL[:N]=(flag|(tall<<3))*16+dye
# marks go in lossless; brightness is a picture
Image.fromarray(M.reshape(H,W)).save(OUT+'light.webp',quality=82,method=6);Image.fromarray(FL.reshape(H,W)).save(OUT+'marks.png',optimize=True)
C=4096
def sheet(c):
    t=T[c*C:(c+1)*C];
    if len(t)<C:t=np.concatenate([t,np.full((C-len(t),S,S),255,np.uint8)])
    Image.fromarray(t.reshape(64,64,S,S).transpose(0,2,1,3).reshape(64*S,64*S)).save(OUT+f't/{c}.webp',quality=32,method=4)
with ThreadPoolExecutor(6) as e: list(e.map(sheet,range((N+C-1)//C)))
start={a:(k,s) for k,(n,a,s,*_) in enumerate(vt)}
def at(a,v): return start[a][1]+sorted(pages[a]).index(v)
odd={a:sorted(pages[a]) for n,a,s,f,o in vt if o}
json.dump(dict(n=N,w=W,h=H,chunk=C,px=S,vols=[[n,a,s,f] for n,a,s,f,o in vt],odd={a:[[j,v] for j,v in enumerate(vs) if j and v!=vs[j-1]+1] for a,vs in odd.items()}),open(OUT+'volumes.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
F=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/finds.json',encoding='utf-8'))
for x in F:
    x['i']=at(x['ark'],x['view']);assert name[x['ark']].split('.')[0]=='Arabe '+x['ms'],(x,name[x['ark']])
open(OUT+'finds.js','w',encoding='utf-8').write('window.FINDS='+json.dumps(F,ensure_ascii=False,indent=0)+';\n')
sz=lambda p:sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(p) for f in fs);print('sheets',sz(OUT+'t')/1e6,'MB light',os.path.getsize(OUT+'light.webp')/1e6,'marks',os.path.getsize(OUT+'marks.png')/1e6,'volumes',os.path.getsize(OUT+'volumes.json')/1e6)
