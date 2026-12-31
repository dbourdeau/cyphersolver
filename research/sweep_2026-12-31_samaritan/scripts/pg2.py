"""pg2.py MANIFEST OUTDIR WIDTH LABEL...: Vatican pages by label at a chosen width"""
import json,sys,subprocess,os
S='/tmp/claude-0/s/285542918479/scratchpad/'
d=json.load(open(S+'sam/'+sys.argv[1]))['sequences'][0]['canvases']; o=S+'sam/'+sys.argv[2]; os.makedirs(o,exist_ok=True)
for x in d:
    if x['label'] in sys.argv[4:]:
        subprocess.run(['python3',S+'tool/pf.py',x['images'][0]['resource']['service']['@id']+f'/full/{sys.argv[3]},/0/default.jpg',f"{o}/{x['label']}.jpg"])
