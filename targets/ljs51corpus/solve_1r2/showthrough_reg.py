import cv2, numpy as np
M='C:/Users/dbour/cypher/output/ljs51/master/'
a=cv2.imread(M+'0084_0006.tif'); b=cv2.flip(cv2.imread(M+'0084_0007.tif'),1)
def dark(im):
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
    bg=cv2.GaussianBlur(g,(0,0),25); return bg-g
da,db=dark(a),dark(b)
# recto ink mask (strong), verso residual with own ink removed
ma=(da>35).astype(np.float32)
own=cv2.dilate((db>30).astype(np.uint8),np.ones((9,9),np.uint8))
rb=np.where(own>0,0,db); rb=np.clip(rb,-10,25)
rb-=cv2.GaussianBlur(rb,(0,0),15)
Y0,Y1,X0,X1=1150,1750,500,2150   # recto cipher lines 2-7
T=ma[Y0:Y1,X0:X1]; T=T-T.mean()
best=[]
R=260
S=rb[Y0-R:Y1+R,X0-R:X1+R]
res=cv2.matchTemplate(S,T.astype(np.float32),cv2.TM_CCORR)
res=(res-res.mean())/res.std()
idx=np.argsort(res.ravel())[::-1][:8]
for i in idx:
    y,x=divmod(i,res.shape[1]); print('dy',y-R,'dx',x-R,'z %.1f'%res.ravel()[i])
np.save('v/res.npy',res)
