"""eBL dump: sexagesimal number strings (a.b or runs) inside otherwise syllabic lines near the end of a tablet, or mixed with name determinatives: number-written names."""
import json,re,sys
d=json.load(open(sys.argv[1],encoding='utf8')); n=re.compile(r'^\d+(\.\d+)*$')
for f in d:
    L=[m.group(1) for l in (f.get('atf') or '').split('\n') for m in [re.match(r"^\S+\. (.*)",l)] if m and not l.startswith('#')]
    for i,l in enumerate(L):
        c=re.sub(r'[\[\]#?!*°\\<>]','',l); w=[x for x in c.split() if x not in('...','x')]
        k=[x for x in w if n.match(x)]
        name=re.search(r'\{m\}\s*\d+(\.\d+)*( \d+)|(DUMU|A|ŠU(MIN)?|ṭup-pi|IM|DUB)\s+(\{m\})?\d+(\.\d+)* \d+',c)
        dotted=[x for x in k if '.' in x]
        if (name and 'KAM' not in c) or (len(dotted)>=2 and len(k)>=0.6*len(w) and len(k)>=3 and i>=len(L)*0.6):
            print(f['_id'],f"{i+1}/{len(L)}",'|',(f.get('description') or '')[:70].replace('\n',' '),'|',l[:150])
