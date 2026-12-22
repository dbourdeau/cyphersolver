import struct,sys,json,math
def load(p):
    d=open(p,'rb').read();off=struct.unpack('<I',d[10:14])[0];w,h=struct.unpack('<ii',d[18:26]);bpp=struct.unpack('<H',d[28:30])[0]
    pal=None
    st=((w*bpp//8)+3)//4*4;n=bpp//8;H=abs(h)
    rows=[]
    for y in range(H):
        r=(H-1-y) if h>0 else y
        s=off+r*st;row=d[s:s+w*n];rows.append(row[0::n] if n>1 else row)
    return w,H,rows
def save(p,W,H,px):
    st=(W+3)//4*4;pal=b''.join(bytes((i,i,i,0)) for i in range(256))
    size=54+1024+st*H
    with open(p,'xb') as f:
        f.write(b'BM'+struct.pack('<IHHI',size,0,0,1078)+struct.pack('<IiiHHIIiiII',40,W,H,1,8,0,st*H,2835,2835,256,0)+pal)
        for y in range(H-1,-1,-1):f.write(bytes(px[y])+b'\0'*(st-W))
def strip(img,l,Z=3):
    w,h,R=img;x0,y0,x1,y1,up,dn=l[:6];L=math.hypot(x1-x0,y1-y0);ux,uy=(x1-x0)/L,(y1-y0)/L;vx,vy=-uy,ux
    W=int(L*Z);out=[]
    for j in range(-up*Z,dn*Z):
        row=bytearray(W)
        for i in range(W):
            a,b=i/Z,j/Z;x=x0+a*ux+b*vx;y=y0+a*uy+b*vy;xi,yi=int(x),int(y);fx,fy=x-xi,y-yi
            if 0<=xi<w-1 and 0<=yi<h-1:
                r,s=R[yi],R[yi+1];row[i]=int((r[xi]*(1-fx)+r[xi+1]*fx)*(1-fy)+(s[xi]*(1-fx)+s[xi+1]*fx)*fy)
        out.append(row)
    for (a0,a1,b0,b1) in l[6:]:   # masques: le long de la ligne a0..a1, perpendiculaire b0..b1 (px d'origine)
        for j in range(max(0,int((b0+up)*Z)),min(len(out),int((b1+up)*Z))):
            for i in range(max(0,int(a0*Z)),min(W,int(a1*Z))):out[j][i]=255
    return W,out
if __name__=='__main__':
    cfg=json.load(open(sys.argv[1]));dst=sys.argv[2]
    for name,c in cfg.items():
        img=load('bmp/'+c['img']+'.bmp');S=[strip(img,l) for l in c['l']];W=max(s[0] for s in S);px=[]
        for w,o in S:
            for r in o:px.append(r+bytes([255])*(W-w))
            for _ in range(12):px.append(bytearray(W))
        save(f'{dst}/{name}.bmp',W,len(px),px)
