import sys,json,subprocess,time,os
sys.stdout.reconfigure(encoding='utf-8')
b=sys.argv[1]; f=f'man/{b}.json'
if not os.path.exists(f): time.sleep(2); subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,f'https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb{b}/manifest'])
d=json.load(open(f,encoding='utf-8')); c=d['sequences'][0]['canvases']; print(d.get('label'),len(c))
for q in sys.argv[2:]:
    print([ (i+1,x['label']) for i,x in enumerate(c) if q in str(x['label'])][:8])
