import sys,re,json,time,os
sys.path.insert(0,'scripts')
from one import curl
sys.stdout.reconfigure(encoding='utf-8')
done={l.split('\t')[0] for l in open('map.tsv',encoding='utf-8')} if os.path.exists('map.tsv') else set()
for a in sys.argv[1:]:
    p,q,s=(list(map(int,a.split('-')))+[1])[:3]
    for n in range(p,q+1,s):
        b=f'bsb{n:08d}'
        if b in done: continue
        r=curl(['-m','40','-w','\n%{http_code}',f'https://api.digitale-sammlungen.de/iiif/presentation/v2/{b}/manifest'],text=False); t=r.stdout.decode('utf-8','replace'); t,c=(t.rsplit('\n',1)+['000'])[:2] if '\n' in t else ('','000')
        if c in('403','429'): sys.exit('BLOCKED '+c)
        L='';k=0;dt=''
        if c=='200':
            try:
                d=json.loads(t); L=d['label'] if isinstance(d['label'],str) else json.dumps(d['label'],ensure_ascii=False); k=len(d['sequences'][0]['canvases'])
                dt='; '.join(str(m.get('value')) for m in d.get('metadata',[]) if re.search('Publi|Dat|Jahr|Erschein|imprint',json.dumps(m.get('label',''))))[:80]
                if 'graec' in L: open(f'man/{b}.json','w',encoding='utf-8').write(t)
            except Exception as e: L='ERR'
        L=re.sub(r'\s+',' ',L)
        open('map.tsv','a',encoding='utf-8').write(f'{b}\t{c}\t{k}\t{L}\t{dt}\n')
