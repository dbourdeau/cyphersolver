import sys,os; sys.path.append('/Users/bdudout/Library/Python/3.9/lib/python/site-packages')
from PIL import Image
# apercu.py NNNN out.jpg [w]  -- refuse 0557-0560 (réserve)
n=sys.argv[1]; assert int(n)<557, 'RESERVE L319-0557'
im=Image.open('/Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/na-20108-319-hd/NL-HaNA_2.01.08_319_%s.jpg'%n)
w=int(sys.argv[3]) if len(sys.argv)>3 else 1600
im.convert('L').resize((w,int(im.size[1]*w/im.size[0]))).save(sys.argv[2],quality=85); print(im.size)
