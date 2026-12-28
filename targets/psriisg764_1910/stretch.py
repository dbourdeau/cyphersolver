# etirement de contraste (stdlib) d'un recadrage BMP 24/32 bits -> PGM agrandi x4
import sys,struct
src,dst,lo,hi=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
b=open(src,'rb').read();o=struct.unpack('<I',b[10:14])[0];w,h=struct.unpack('<ii',b[18:26]);bpp=struct.unpack('<H',b[28:30])[0]//8
st=(w*bpp+3)//4*4;H=abs(h);out=bytearray()
G=[[b[o+(H-1-y if h>0 else y)*st+x*bpp] for x in range(w)] for y in range(H)]
for y in range(H):
  # fond local par colonne : mediane
  r=[]
  for x in range(w):
    v=(G[y][x]-lo)*255//(hi-lo);r+= [max(0,min(255,v))]*4
  out+=bytes(r)*4
open(dst,'xb').write(b'P5 %d %d 255\n'%(w*4,H*4)+out)
