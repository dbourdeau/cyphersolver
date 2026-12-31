import json,sys,subprocess
d=json.load(open('/tmp/claude-0/s/285542918479/scratchpad/sam/vs2.json'))['sequences'][0]['canvases']
want=sys.argv[1:]
import os
os.makedirs('/tmp/claude-0/s/285542918479/scratchpad/sam/vs2',exist_ok=True)
for x in d:
    if x['label'] in want:
        s=x['images'][0]['resource']['service']['@id']; o=f"/tmp/claude-0/s/285542918479/scratchpad/sam/vs2/{x['label']}.jpg"
        subprocess.run(['python3','/tmp/claude-0/s/285542918479/scratchpad/tool/pf.py',s+'/full/900,/0/default.jpg',o]); 
