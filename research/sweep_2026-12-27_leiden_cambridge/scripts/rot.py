import sys,site
sys.path.append(site.getusersitepackages())
from PIL import Image
im=Image.open(sys.argv[1]);im.rotate(int(sys.argv[3]),expand=True).save(sys.argv[2],quality=92)
