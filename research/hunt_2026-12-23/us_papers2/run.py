"""python run.py jobs.json : each job {tag,q,ops,extra,n,sp?}. One process. Appends index.jsonl."""
from lib import *
import time
IDX='index.jsonl'
seen={json.loads(l)['id'] for l in open(IDX,encoding='utf8')} if os.path.exists(IDX) else set()
for j in json.load(open(sys.argv[1],encoding='utf8')):
    n=j.get('n',50); got=0; sp=j.get('sp',1)
    while got<n:
        r=search(j['q'],j.get('ops','PHRASE'),sp=sp,c=j.get('c',50),extra=j.get('extra'))
        if not r or not r.get('results'): print(j['tag'],'no results',flush=True); break
        if sp==j.get('sp',1): print(time.strftime('%T'),j['tag'],j['q'],j.get('extra'),'total',r['pagination']['of'],flush=True); open('counts.tsv','a',encoding='utf8').write(f"{j['tag']}\t{j['q']}\t{j.get('ops','PHRASE')}\t{j.get('extra')}\t{r['pagination']['of']}\n")
        for x in r['results']:
            if got>=n: break
            got+=1; i=rid(x)
            if i in seen or not alto_url(x): continue
            if os.path.exists('PAUSE'): print('paused',flush=True); sys.exit()
            t=full(x); seen.add(i)
            open(IDX,'a',encoding='utf8').write(json.dumps({'id':i,'tag':j['tag'],'q':j['q'],'date':x.get('date'),'title':(x.get('partof_title') or [''])[0],'alto':alto_url(x),'chars':len(t)})+'\n')
        if r['pagination'].get('next') is None: break
        sp+=1
print('done',flush=True)
