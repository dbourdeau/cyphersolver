import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,cv2,numpy as np
import seg2
A=json.load(open('boxes_auto.json'))
ids=[int(a) for a in sys.argv[2:]]; ims=[]
for c in ids:
    sm=seg2.load_small(c); g='R' if c%2 else 'L'
    b=A[str(c)]['box']
    m=seg2.fill_holes(seg2.clean(seg2.grab(sm,b,None,g)),sm)
    ov=sm.copy(); cs,_=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(ov,cs,-1,(0,0,255),1)
    s=700/ov.shape[0]; ov=cv2.resize(ov,(int(ov.shape[1]*s),700)); cv2.putText(ov,str(c),(4,18),0,0.6,(0,255,255),2); ims.append(ov)
W=sum(i.shape[1] for i in ims); S=np.zeros((700,W,3),np.uint8); x=0
for i in ims: S[:,x:x+i.shape[1]]=i; x+=i.shape[1]
cv2.imwrite(sys.argv[1],S)
