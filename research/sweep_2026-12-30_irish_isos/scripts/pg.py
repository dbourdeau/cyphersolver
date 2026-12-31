import json,subprocess,sys,time,re
# usage: pg.py size MS=label ...
size=sys.argv[1]
for a in sys.argv[2:]:
    ms,lab=a.split('=',1); d=json.load(open(ms+'.json')); hit=[c for c in d['sequences'][0]['canvases'] if c['label']==lab]
    if not hit: print('NO',a,[c['label'] for c in d['sequences'][0]['canvases'] if re.search(r'\d+',lab).group() in c['label']][:8]); continue
    r=hit[0]['images'][0]['resource']; base=r['service']['@id'] if 'service' in r else r['@id'].split('/full/')[0]
    o='img/'+re.sub(r'\W+','_',ms+'_'+lab)+f'.jpg'
    for k in range(2):
        c=subprocess.run(['curl','-sL','-m','45','-A','manuscript-research-script/1.0','-o',o,'-w','%{http_code} %{size_download}',f'{base}/full/{size}/0/default.jpg'],capture_output=True,text=True).stdout; print(a,c,base); time.sleep(3)
        if c[:3]!='000': break
    if c[:3] in('403','429'): break
