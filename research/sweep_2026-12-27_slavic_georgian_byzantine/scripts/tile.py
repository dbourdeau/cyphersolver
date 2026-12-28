import site,sys;sys.path.append(site.getusersitepackages())
from PIL import Image
ims=[Image.open(f).convert('RGB').crop((70,100,860,1330)) for f in sys.argv[2:]]
S=Image.new('RGB',(sum(i.width for i in ims),1230),'white');x=0
for i in ims:S.paste(i,(x,0));x+=i.width
S.save(sys.argv[1])
