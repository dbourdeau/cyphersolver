# Rebuilds table375_K2.json from the six pairs listed in pairs.txt (run from the folder root).
# The output is byte-identical to the frozen file (SHA-256 bbce508f...).
import sys,json
sys.path.insert(0,__file__.rsplit('/',1)[0])
from check import table
P=[tuple(l.split()) for l in open(__file__.rsplit('/',1)[0]+'/pairs.txt')]
d,dn=table(P)
o={f'{k[0]}|{k[1]}':sorted(v) for k,v in sorted(dn.items())}
sys.stdout.write(json.dumps(o,ensure_ascii=False,indent=0))
