import json,sys,subprocess
d=json.load(open('/tmp/claude-0/s/285542918479/scratchpad/sam/barb.json'))['sequences'][0]['canvases']
want=sys.argv[1:]
import os
os.makedirs('/tmp/claude-0/s/285542918479/scratchpad/sam/barb',exist_ok=True)
for x in d:
    if x['label'] in want:
        s=x['images'][0]['resource']['service']['@id']; o=f"/tmp/claude-0/s/285542918479/scratchpad/sam/barb/{x['label']}.jpg"
        subprocess.run(['python3','/tmp/claude-0/s/285542918479/scratchpad/tool/pf.py',s+'/full/900,/0/default.jpg',o]); 
