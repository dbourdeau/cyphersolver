import json,glob,re,sys,collections
sys.stdout.reconfigure(encoding='utf8')
B='C:/Users/dbour/AppData/Local/Temp/claude/s/012031583514/scratchpad/'
R={}
for f in glob.glob(B+'am/nt/w*.jsonl'):
    for l in open(f,encoding='utf8'):
        r=json.loads(l); R[r['n']]=r
G={r['cote']:r for r in R.values() if re.match(r'(Suppl[ée]ment )?[Gg]rec|Coislin|Smith',r.get('cote',''))}
done={l.split('\t')[0] for l in open(B+'fly/log.tsv',encoding='utf8')}
print(len(G),'scan',sum(1 for r in G.values() if r.get('g')),'done',len(done))

import random
random.seed(4)
for k in random.sample(sorted(G),6):
    t=G[k]['t']; j=t.find('XML'); print(k,len(t),'>>',t[850:2300]); print()
