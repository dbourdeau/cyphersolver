import sys,numpy as np;from PIL import Image,ImageFilter
def ink(p):
    im=Image.open(p).convert('L');im=im.resize((1200,round(1200*im.height/im.width)))
    a=np.asarray(im,float);b=np.asarray(im.filter(ImageFilter.GaussianBlur(12)),float);par=b>90
    return float(((b-a>28)&par).sum()/max(1,par.sum()))
if __name__=='__main__':
    for p in sys.argv[1:]: print(p.split('/')[-1],round(ink(p),4))
