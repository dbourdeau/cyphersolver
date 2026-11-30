import numpy as np,glob,cv2,json,sys
cs=json.load(open('canvases.json'))
def load(i,scale=6):
    f=glob.glob(f'master/{i:03d}_*.jpg')[0]
    im=cv2.imread(f,cv2.IMREAD_GRAYSCALE)
    return im
def box_auto(g):
    s=6
    sm=cv2.resize(g,(g.shape[1]//s,g.shape[0]//s),interpolation=cv2.INTER_AREA)
    sm=cv2.GaussianBlur(sm,(5,5),0)
    m=(sm>45).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    k=1+np.argmax(st[1:,4]); x,y,w,h=st[k,:4]
    H,W=sm.shape
    def scan(prof,start,step,lim,thr=0.82):
        ps=cv2.GaussianBlur(prof.reshape(-1,1).astype(np.float32),(1,5),0).ravel()
        i=start;cnt=0
        while 0<=i<len(ps):
            if ps[i]<thr*ref: cnt+=1
            else: cnt=0
            if cnt>=3: return i-step*2
            i+=step
        return lim
    cy0,cy1=y+int(h*.25),y+int(h*.75); cx0,cx1=x+int(w*.2),x+int(w*.8)
    colp=np.percentile(sm[cy0:cy1,:],80,axis=0); rowp=np.percentile(sm[:,cx0:cx1],85,axis=1)
    def side(prof,lo,length,sgn,thr=0.82):
        # lo = outer coordinate; sgn=+1 if inward is increasing
        pos=lambda f: lo+sgn*int(length*f)
        a,b=sorted((pos(.12),pos(.30)))
        ref=np.median(prof[a:b+1])
        return scan2(prof,pos(.2),-sgn,pos(0),ref,thr)
    def scan2(prof,start,step,lim,ref,thr):
        ps=cv2.GaussianBlur(prof.reshape(-1,1).astype(np.float32),(1,5),0).ravel()
        i=start;cnt=0
        while 0<=i<len(ps):
            cnt=cnt+1 if ps[i]<thr*ref else 0
            if cnt>=3: return i-step*2
            i+=step
        return lim
    L=side(colp,x,w,1); R=side(colp,x+w-1,w,-1); T=side(rowp,y,h,1); B=side(rowp,y+h-1,h,-1)
    def clamp(v,o,length,sgn,cap,dflt=0.012):
        ins=(v-o)*sgn
        if ins<0 or ins>cap*length: ins=dflt*length
        return o+sgn*ins
    L=clamp(L,x,w,1,.10,.03); R=clamp(R,x+w-1,w,-1,.10,.03); T=clamp(T,y,h,1,.045); B=clamp(B,y+h-1,h,-1,.045)
    return [int(v) for v in (L*s,T*s,R*s,B*s)],[int(v) for v in (x*s,y*s,(x+w)*s,(y+h)*s)]
if __name__=='__main__':
    out={}
    for c in cs:
        i=c[0]
        g=load(i)
        b,outer=box_auto(g)
        out[i]={'box':b,'outer':outer,'size':[g.shape[1],g.shape[0]]}
    json.dump(out,open('boxes_auto.json','w'))
