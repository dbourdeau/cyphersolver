# one enlargement in the same lane as the page job. args: cas|bdl, out file, url
import sys,os,urllib.request
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lane import lane
with lane(sys.argv[1]):
    b=urllib.request.urlopen(urllib.request.Request(sys.argv[3],headers={'User-Agent':'manuscript-research-script/1.0'}),timeout=100).read()
open(sys.argv[2],'wb').write(b); print(len(b),sys.argv[2])
