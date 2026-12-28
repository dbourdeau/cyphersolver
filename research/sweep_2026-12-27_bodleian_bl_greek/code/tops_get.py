"""Fetch the top margin (region pct:0,0,100,<h>) of every recto (or every leaf) of one Digital Bodleian manifest, paced.
usage: /usr/bin/python3 tops_get.py <manifest.json> <outdir> [rectos|all] [h_pct] [width]"""
import sys,json,re,os,subprocess
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fetch.py')
mf,out=sys.argv[1:3]; which=sys.argv[3] if len(sys.argv)>3 else 'rectos'; h=sys.argv[4] if len(sys.argv)>4 else '16'; W=sys.argv[5] if len(sys.argv)>5 else '700'
os.makedirs(out,exist_ok=True); log=open(out+'/log.tsv','a')
for c in json.load(open(mf))['sequences'][0]['canvases']:
    lab=str(c['label'])
    if not re.match(r'fol\. \d+',lab): continue
    if which=='rectos' and not lab.endswith('r'): continue
    iid=c['images'][0]['resource']['service']['@id']; o=f"{out}/{re.sub(r'[^A-Za-z0-9]+','_',lab)}.jpg"
    if os.path.exists(o) and os.path.getsize(o)>2000: continue
    r=subprocess.run(['/usr/bin/python3',P,f'{iid}/pct:0,0,100,{h}/{W},/0/default.jpg',o],capture_output=True,text=True)
    t=(r.stdout+r.stderr).strip().replace('\n',' ')
    log.write(f'{lab}\t{iid}\t{o}\t{t[:60]}\n'); log.flush()
    if r.returncode in (2,3) or 'STOPPED' in t or 'PAUSED' in t: print('halt',t); sys.exit(r.returncode)
print('done')
