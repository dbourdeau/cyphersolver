"""bnf.py ARK WIDTH [from-to]: page images of one BnF volume through openapi.bnf.fr, one every 6 s, stop at a refusal"""
import sys,json,os; sys.path.insert(0,'/tmp/claude-0/s/285542918479/scratchpad/tool'); from pf import get
ark,w=sys.argv[1],sys.argv[2]; m=json.load(open(get(f'https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/{ark}/manifest.json')))
c=m['items']; a,b=map(int,sys.argv[3].split('-')) if len(sys.argv)>3 else (1,len(c)); d=f'/tmp/claude-0/s/285542918479/scratchpad/bnf/{ark}'; os.makedirs(d,exist_ok=True)
lab=lambda x:next(iter((x.get('label') or {'n':['']}).values()))[0]
json.dump([lab(x) for x in c],open(d+'/labels.json','w'),ensure_ascii=False); print(ark,len(c),flush=True)
for i in range(a,min(b,len(c))+1):
    s=c[i-1]['items'][0]['items'][0]['body']; s=s['service'][0]; u=s.get('id') or s.get('@id')
    if not get(f'{u}/full/{w},/0/default.jpg',f'{d}/{i:04d}.jpg'): print('fail',i,flush=True)
print('done',ark,flush=True)
