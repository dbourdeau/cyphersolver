import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cv2,numpy as np,json
from faces import L
OUT='../../../docs/ljs51-book/voynich/pages/'
def detect(img_bgr,mask450):
    im=cv2.resize(img_bgr,(450,650),interpolation=cv2.INTER_AREA)
    hsv=cv2.cvtColor(cv2.GaussianBlur(im,(3,3),0),cv2.COLOR_BGR2HSV)
    dark=((hsv[:,:,2]<100)&(hsv[:,:,0]>=5)&(hsv[:,:,0]<=28)).astype(np.uint8)
    inner=cv2.erode(mask450.astype(np.uint8),np.ones((25,25),np.uint8))
    dark=cv2.morphologyEx(dark,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    dark&=inner
    n,lab,st,cen=cv2.connectedComponentsWithStats(dark)
    res=[]
    for k in range(1,n):
        a=st[k,4]
        if a<70: continue
        comp=(lab==k).astype(np.uint8)
        cs,_=cv2.findContours(comp,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); hull=cv2.convexHull(cs[0]); sol=a/max(1,cv2.contourArea(hull))
        ring=cv2.dilate(comp,np.ones((13,13),np.uint8))-cv2.dilate(comp,np.ones((5,5),np.uint8))
        rv=hsv[:,:,2][ring>0].mean(); iv=hsv[:,:,2][comp>0].mean()
        if sol>=0.85 and rv>iv+45 and iv<95: res.append((int(a),int(cen[k][0]),int(cen[k][1]),round(float(sol),2),round(float(iv)),round(float(rv)),comp))
    return res
if __name__=='__main__':
    out={}
    for l in L:
        if l.get('board'): continue
        fid=l['front']['id']; m=np.load(f'work/final_{fid}.npy')
        rf=detect(cv2.imread(OUT+fid+'.jpg'),m)
        bi=cv2.imread(OUT+l['back']['id']+'.jpg')[:,::-1].copy()
        rb=detect(bi,m)
        if rf or rb: print(fid,[r[:6] for r in rf],'| back',[r[:6] for r in rb])
