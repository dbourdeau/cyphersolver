import sys,glob,json,cv2,numpy as np
# ovl.py out boxesfile th idx...
out,bf,th=sys.argv[1],sys.argv[2],int(sys.argv[3]); idx=[int(a) for a in sys.argv[4:]]
B=json.load(open(bf)); ims=[]
for i in idx:
    im=cv2.imread(glob.glob(f'master/{i:03d}_*.jpg')[0]); s=th/im.shape[0]
    im=cv2.resize(im,(int(im.shape[1]*s),th),interpolation=cv2.INTER_AREA)
    d=B.get(str(i))
    if d:
        x0,y0,x1,y1=[int(v*s) for v in d['box']]
        cv2.rectangle(im,(x0,y0),(x1,y1),(0,0,255),2)
    cv2.putText(im,str(i),(5,22),0,0.7,(0,255,255),2); ims.append(im)
maxw=2400; rows=[];cur=[];wsum=0
for im in ims:
    if wsum+im.shape[1]>maxw: rows.append(cur);cur=[];wsum=0
    cur.append(im);wsum+=im.shape[1]
rows.append(cur)
S=np.full((len(rows)*th,maxw,3),60,np.uint8)
for r,row in enumerate(rows):
    x=0
    for im in row: S[r*th:(r+1)*th,x:x+im.shape[1]]=im; x+=im.shape[1]
cv2.imwrite(out,S,[cv2.IMWRITE_JPEG_QUALITY,80])
