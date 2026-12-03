# Token coverage on descriptions only (no key read). Run before the freeze.
import json,glob,os,sys,collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tokens import token
src=sys.argv[1]; c=collections.Counter(); k=collections.Counter(); n=0
for p in sorted(glob.glob(os.path.join(src,'keys_eye','*.json'))):
    for s in json.load(open(p)).get('shapes') or []:
        if not isinstance(s,dict): continue
        t,kind=token(s.get('description')); n+=1; c[t]+=1; k[kind]+=1
print(n, dict(k)); print(c.most_common(60))
