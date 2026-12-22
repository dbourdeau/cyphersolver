import json,sys,re
mp=json.load(open('C:/Users/dbour/cypher-hunt500b/targets/solnze1921'+(sys.argv[2] if len(sys.argv)>2 else 'c1')+'/key.json',encoding='utf8'))['map']
from soltest import load
for k,gs in load(sys.argv[1]).items(): print(k, ''.join(mp.get(g[-2:],'.') if re.fullmatch(r'\d{3,4}',g) else '_' for g in gs))
