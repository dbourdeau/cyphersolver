import cv2, numpy as np
M='C:/Users/dbour/cypher/output/ljs51/master/'
a=cv2.imread(M+'0084_0006.tif'); b=cv2.flip(cv2.imread(M+'0084_0007.tif'),1)
Mx=np.float32([[1,0,-88],[0,1,8]]); b=cv2.warpAffine(b,Mx,(b.shape[1],b.shape[0]),borderMode=cv2.BORDER_REPLICATE)
cv2.imwrite('v/b_al.png',b)
def dark(im,s=25):
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); return cv2.GaussianBlur(g,(0,0),s)-g
db=dark(b)
own=cv2.dilate((db>28).astype(np.uint8),np.ones((7,7),np.uint8))
g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)
inp=cv2.inpaint(g,own*255,7,cv2.INPAINT_TELEA).astype(np.float32)
r=cv2.GaussianBlur(inp,(0,0),30)-inp; r=cv2.GaussianBlur(r,(0,0),1.5)
def crop(y0,y1,x0,x1,name):
    A=a[y0:y1,x0:x1]; s=np.clip(r[y0:y1,x0:x1]*12+128,0,255).astype(np.uint8)
    s=cv2.cvtColor(255-(255-s),cv2.COLOR_GRAY2BGR); s=255-cv2.cvtColor(np.clip(r[y0:y1,x0:x1]*14,0,255).astype(np.uint8),cv2.COLOR_GRAY2BGR)
    cv2.imwrite(name,np.vstack([A,s,b[y0:y1,x0:x1]]))
crop(1150,1500,500,2200,'v/st_ctrl.jpg')   # control: cipher lines 2-4
crop(1700,2100,500,2200,'v/st_plain.jpg')  # plaintext copy
