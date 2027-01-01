"""World map for the globe: signed distance to the coast (R), rivers (G) and lakes (B), from Natural Earth 1:10m (public domain)."""
import json,sys,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
NE,OUT=sys.argv[1:3]; W,H=8192,4096
def polys(f):
    for F in json.load(open(f'{NE}/{f}.geojson',encoding='utf8'))['features']:
        g=F['geometry']
        if g:
            for p in (g['coordinates'] if g['type'].startswith('Multi') else [g['coordinates']]): yield p
xy=lambda r:[((p[0]+180)/360*W,(90-p[1])/180*H) for p in r]
def fill(f):
    m=Image.new('L',(W,H));q=ImageDraw.Draw(m)
    for p in polys(f):
        q.polygon(xy(p[0]),fill=255)
        for r in p[1:]: q.polygon(xy(r),fill=0)
    return np.asarray(m)>127
land=fill('ne_10m_land');lake=fill('ne_10m_lakes')&land
rv=Image.new('L',(W,H));q=ImageDraw.Draw(rv)
for F in json.load(open(f'{NE}/ne_10m_rivers_lake_centerlines.geojson',encoding='utf8'))['features']:
    g=F['geometry']
    if not g: continue
    s=F['properties'].get('scalerank',9)
    if s>6: continue
    for l in (g['coordinates'] if g['type'].startswith('Multi') else [g['coordinates']]): q.line(xy(l),fill=int(255-s*28),width=2)
# distances stop at 96 px (4.2 degrees), so a pad on each side keeps the date line clean
P=128;pad=np.concatenate([land[:,-P:],land,land[:,:P]],1);d=(edt(pad)-edt(~pad))[:,P:-P]
# near the coast a fine step, far from it a coarse one
enc=np.sign(d)*np.sqrt(np.clip(np.abs(d),0,96)/96)
R=np.clip(enc*127+128,0,255);G=gf(np.asarray(rv,'f4'),.8);B=gf(lake.astype('f4')*255,.8)
im=np.stack([R,G,B],-1).astype('u1')
Image.fromarray(im).save(f'{OUT}/earth.webp',quality=90,method=4)
a=im.reshape(H//2,2,W//2,2,3).astype('f4').mean((1,3)).astype('u1');Image.fromarray(a).save(f'{OUT}/earth-small.webp',quality=90,method=4)
