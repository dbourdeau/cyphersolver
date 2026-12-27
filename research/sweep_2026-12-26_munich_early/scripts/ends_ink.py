from PIL import ImageFilter,ImageChops
def ink(i):
    g=i.convert('L').resize((300,int(300*i.height/i.width))); w,h=g.size; g=g.crop((w//8,h//12,w*7//8,h*11//12))
    d=ImageChops.subtract(g.filter(ImageFilter.GaussianBlur(9)),g); return sum(d.histogram()[14:])/(g.width*g.height)
