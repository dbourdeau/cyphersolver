import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,glob,cv2,numpy as np
from faces import L,SPINE
OUT='../../../docs/ljs51-book/voynich'
B=json.load(open('boxes.json')); A=json.load(open('boxes_auto.json')); OV=json.load(open('boxes_override.json'))
LEAFW=2544.0   # median measured leaf width in master px at the standard scale
SCALE={129:2760/3528}
# panels: per foldout folio -> list of dicts. fr/bk = [f0,f1] boundaries in canvas fractions (x) on the front / back composite,
# optional y=[f0,f1] canvas fractions for 2-row sheets. hinge=(index|'leaf', edge)
P={
67:[dict(hinge=('leaf',None),fr=[0.028,0.505],bk=[0.496,0.962]),
    dict(hinge=(0,'fore'),fr=[0.505,0.973],bk=[0.027,0.496])],
68:[dict(hinge=('leaf',None),fr=[0.032,0.306],bk=[0.693,0.978]),
    dict(hinge=(0,'fore'),fr=[0.306,0.561],bk=[0.438,0.693]),
    dict(hinge=(1,'fore'),fr=[0.561,0.808],bk=[0.196,0.438]),
    dict(hinge=(2,'fore'),fr=[0.808,0.976],bk=[0.03,0.196],addfold=True)],
70:[dict(hinge=('leaf',None),fr=[0.342,0.596],bk=[0.37,0.893]),
    dict(hinge=(0,'fore'),fr=[0.596,0.833],bk=None),
    dict(hinge=(1,'fore'),fr=[0.833,0.974],bk=[0.033,0.37],addfold=True)],
72:[dict(hinge=('leaf',None),fr=[0.264,0.487],bk=None),
    dict(hinge=(0,'fore'),fr=[0.487,0.678],bk=[0.584,0.955]),
    dict(hinge=(1,'fore'),fr=[0.678,0.85],bk=[0.247,0.584]),
    dict(hinge=(2,'fore'),fr=[0.85,0.985],bk=[0.017,0.247],addfold=True)],
85:[dict(hinge=('leaf',None),fr=None,bk=[0.045,0.383],y=[0.498,0.981]),
    dict(hinge=(0,'head'),fr=None,bk=[0.092,0.40],y=[0.017,0.498])],
86:[dict(hinge=('leaf',None),fr=[0.383,0.713],bk=None,y=[0.498,0.981]),
    dict(hinge=(0,'fore'),fr=[0.713,0.957],bk=None,y=[0.498,0.981]),
    dict(hinge=(0,'head'),fr=[0.40,0.709],bk=None,y=[0.017,0.498]),
    dict(hinge=(2,'fore'),fr=[0.709,0.986],bk=None,y=[0.017,0.498])],
89:[dict(hinge=('leaf',None),fr=[0.314,0.60],bk=[0.44,0.947]),
    dict(hinge=(0,'fore'),fr=[0.60,0.812],bk=None),
    dict(hinge=(1,'fore'),fr=[0.812,0.963],bk=[0.026,0.353],addfold=True)],
95:[dict(hinge=('leaf',None),fr=[0.391,0.702],bk=None),
    dict(hinge=(0,'fore'),fr=[0.702,0.97],bk=None)],
101:[dict(hinge=('leaf',None),fr=[0.39,0.68],bk=None),
    dict(hinge=(0,'fore'),fr=[0.68,0.977],bk=None)],
102:[dict(hinge=('leaf',None),fr=[0.337,0.65],bk=None),
    dict(hinge=(0,'fore'),fr=[0.65,0.885],bk=None),
    dict(hinge=(1,'fore'),fr=[0.885,0.98],bk=None,addfold=True)],
}
FOLDORDER={67:[1],68:[3,2,1],70:[2,1],72:[3,2,1],85:[1],86:[1,3,2],89:[2,1],95:[1],101:[1],102:[2,1]}
CONF={67:'medium',68:'medium',70:'medium',72:'medium',85:'medium',86:'low',89:'low',95:'low',101:'low',102:'low'}
def comp_geometry(c):
    """returns (x0,y0,x1,y1) master px of the composite crop and the canvas size"""
    pass
def make_composites():
    done={}
    for l in L:
        if 'fold' not in l: continue
        for side in ('front','back'):
            cmp_=l['fold'][side]
            if not cmp_ or cmp_['id'] in done: continue
            c=cmp_['canvas']; im=cv2.imread(glob.glob(f'master/{c:03d}_*.jpg')[0]); H,W=im.shape[:2]
            key=cmp_['id']+'F'
            if cmp_['id']=='v126c' or cmp_['id']=='v162c' or key not in B:
                bb=OV.get(str(c),A[str(c)]['box']); y0,y1=bb[1],bb[3]
            else: y0,y1=B[key]['box'][1],B[key]['box'][3]
            xr=cmp_['xr'] if cmp_['xr'] else [A[str(c)]['box'][0]/W,A[str(c)]['box'][2]/W]
            x0,x1=int(xr[0]*W),int(xr[1]*W)
            crop=im[y0:y1,x0:x1]; s=min(1,2800/crop.shape[1])
            r=cv2.resize(crop,(int(crop.shape[1]*s),int(crop.shape[0]*s)),interpolation=cv2.INTER_AREA)
            cv2.imwrite(f"{OUT}/fold/{cmp_['id']}.jpg",r,[cv2.IMWRITE_JPEG_QUALITY,82])
            # mask: vellum vs black background / black holes
            g=cv2.GaussianBlur(cv2.cvtColor(r,cv2.COLOR_BGR2GRAY),(5,5),0)
            m=(g>40).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
            n,lab,st,_=cv2.connectedComponentsWithStats(m); k=1+np.argmax(st[1:,4]); m=(lab==k).astype(np.uint8)
            # fill enclosed holes unless dark (see-through) and big enough
            pad=np.pad(m,1); inv=(1-pad).astype(np.uint8); n2,lab2,st2,_=cv2.connectedComponentsWithStats(inv,connectivity=4); bg=lab2[0,0]
            hsv=cv2.cvtColor(r,cv2.COLOR_BGR2HSV)
            for kk in range(1,n2):
                if kk==bg: continue
                reg=(lab2==kk)[1:-1,1:-1]
                if st2[kk,4]<0.0002*m.size or hsv[:,:,2][reg].mean()>100: m[reg]=1
            m=cv2.erode(m,np.ones((3,3),np.uint8))
            cv2.imwrite(f"{OUT}/fold/{cmp_['id']}.mask.png",m*255)
            done[cmp_['id']]=dict(size=[r.shape[1],r.shape[0]],box=[x0,y0,x1,y1],canvas=c,W=W,H=H,xr=[x0/W,x1/W],y=[y0/H,y1/H])
            del im
    return done
if __name__=='__main__':
    done=make_composites(); json.dump(done,open('work/composites.json','w'))
    print({k:v['size'] for k,v in done.items()})
