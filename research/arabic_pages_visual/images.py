"""Page pictures, model marks and practice strips for docs/arabic-pages/img. usage: images.py OUTDIR"""
import sys,os,numpy as np,cv2
from PIL import Image
O=sys.argv[1]+'/img/';os.makedirs(O,exist_ok=True);P='C:/Users/dbour/bnf_arabe_data/pages/';H='C:/Users/dbour/arabic_visual_data/heat/'
for k,a,v in [('2405','btv1b110016405',185),('5097','btv1b10031948k',21),('44','btv1b11000425g',186),('63','btv1b11000396f',140),('1224','btv1b110011247',223),('2828','btv1b11001776g',83),('2340','btv1b11002259f',201),('6139','btv1b10031478x',77),('2685','btv1b10884379s',82),('4940','btv1b10031844d',46)]:
    im=Image.open(P+a+f'/{v}.webp').convert('L');im.save(O+k+'.webp',quality=74,method=6);print(k,im.size,os.path.getsize(O+k+'.webp')//1000,'KB')
h=cv2.imread(H+'btv1b110011247_223.png',0);im=Image.open(P+'btv1b110011247/223.webp');W,Hh=im.size
full=np.zeros((Hh//2,W//2),np.uint8);h=cv2.resize(h,(h.shape[1]//1,h.shape[0]//1));full[:h.shape[0],:h.shape[1]]=h[:full.shape[0],:full.shape[1]];Image.fromarray(full).save(O+'1224-marks.webp',quality=60)
# practice strips: page, what was planted, what the model marked
for n,k in enumerate([6,9,3,11,7,10]):
    c,m,p=np.load(H+f't{k}.npy');ys=np.where(m.any(1))[0] if m.any() else [160];y=int(np.clip(np.mean(ys)-75,0,170))
    c,m,p=(z[y:y+150] for z in (c,m,p));Image.fromarray((255*(1-c)).clip(0,255).astype(np.uint8)).save(O+f'p{n}.webp',quality=72);Image.fromarray((255*p).astype(np.uint8)).save(O+f'p{n}-marks.webp',quality=50);print(n,k,'planted',int(m.sum()))
