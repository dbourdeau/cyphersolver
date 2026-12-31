# View DigiVatLib pages at reading size with the shared rate-limited fetcher. usage: vat.py MANIFEST_STEM WIDTH CANVAS...  (set TOOL_DIR and S first)
import json,sys; sys.path.insert(0,'TOOL_DIR')
from pf import get
f,w=sys.argv[1],sys.argv[2]; S='/tmp/claude-0/s/285542918479/scratchpad/geo/'
c=json.load(open(S+f+'.json'))['sequences'][0]['canvases']
for k in sys.argv[3:]:
    k=int(k); u=c[k]['images'][0]['resource']['service']['@id']; print(k,c[k]['label'],get(f'{u}/full/{w},/0/default.jpg',S+f'{f}_{k:03d}.jpg'),flush=True)
