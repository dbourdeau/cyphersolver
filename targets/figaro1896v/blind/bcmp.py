import json,os
B='./'
src=open('../scripts/read.py',encoding='utf-8').read();ns={};exec(src[:src.index('cnt=')],ns)
me={**{k:v+'??' for k,v in ns['G'].items()},**{k:v+'?' for k,v in ns['B'].items()},**ns['A']}
S={r:json.load(open(B+r+'.json',encoding='utf-8'))['set1'] for r in('r1','r2','r3') if os.path.exists(B+r+'.json')}
import re,collections
t=open(B+'set1_r3.txt',encoding='utf-8').read();c=collections.Counter(re.findall(r'\b[A-Z]{3,}\b',t))
for w in sorted({k for s in S.values() for k in s},key=lambda k:-c[k]):
    print('%-6s %2d %-16s'%(w,c[w],me.get(w.lower(),'-')),' | '.join('%s %d (%s)'%(s[w]['reading'],s[w]['confidence'],', '.join(s[w].get('alternatives',[])[:3])) if w in s else '-' for s in S.values()))
