import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,cv2,numpy as np
from faces import L
OUT='../../../docs/ljs51-book/voynich'
M=json.load(open(OUT+'/leaf-meshes.json'))
th=int(sys.argv[2]); ids=sys.argv[3:]
leaves={l['front']['id']:l for l in L if not l.get('board')}
tiles=[]
for fid in ids:
    l=leaves[fid]; m=M[fid]; V=m['vertices']
    for side in ('front','back'):
        f=l[side]; im=cv2.imread(f"{OUT}/pages/{f['id']}.jpg"); s=th/1040
        im=cv2.resize(im,(int(720*s),th),interpolation=cv2.INTER_AREA)
        for k,loop in enumerate(m['borders']):
            pts=np.array([[ (V[i][0] if side=='front' else 450-V[i][0])*im.shape[1]/450, V[i][1]*th/650] for i in loop],np.int32)
            cv2.polylines(im,[pts],True,(0,0,255) if k==0 else (255,0,255),1)
        cv2.putText(im,f['id'][1:],(3,15),0,0.5,(0,255,255),1); tiles.append(im)
w=tiles[0].shape[1]; cols=2400//w; rows=(len(tiles)+cols-1)//cols
S=np.full((rows*th,cols*w,3),50,np.uint8)
for k,t in enumerate(tiles): r,c=divmod(k,cols); S[r*th:(r+1)*th,c*w:(c+1)*w]=t
cv2.imwrite(sys.argv[1],S,[cv2.IMWRITE_JPEG_QUALITY,82])
