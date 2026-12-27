import sys;from PIL import Image
f,x0,y0,x1,y1,s=sys.argv[1],*map(float,sys.argv[2:7]);im=Image.open(f).convert('RGB');w,h=im.size
im=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h)));im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS);im.save(sys.argv[7]);print(im.size,w,h)
