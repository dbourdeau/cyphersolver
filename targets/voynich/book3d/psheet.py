import sys,glob,os,cv2,numpy as np
OUT='../../../docs/ljs51-book/voynich/pages/'
ids=sys.argv[3:]; out=sys.argv[1]; th=int(sys.argv[2]); ims=[]
for i in ids:
    im=cv2.imread(OUT+i+'.jpg'); im=cv2.resize(im,(int(720*th/1040),th),interpolation=cv2.INTER_AREA)
    cv2.putText(im,i[1:],(3,16),0,0.5,(0,255,255),1); ims.append(im)
w=ims[0].shape[1]; cols=2400//w; rows=(len(ims)+cols-1)//cols
S=np.full((rows*th,cols*w,3),50,np.uint8)
for k,im in enumerate(ims): r,c=divmod(k,cols); S[r*th:(r+1)*th,c*w:(c+1)*w]=im
cv2.imwrite(out,S,[cv2.IMWRITE_JPEG_QUALITY,80])
