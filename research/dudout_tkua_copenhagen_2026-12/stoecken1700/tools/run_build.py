import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from align import *
pages=set(open(sys.argv[2]).read().strip().split(','))
P=load_passages(sys.argv[1],['gA','gB','gC'],pages)
init=json.load(open(sys.argv[3]))
key,cnt,tot=build_key(P,init)
print('cost',tot,'keysize',len(key))
json.dump(key,open(sys.argv[4],'w'),ensure_ascii=False,indent=0,sort_keys=True)
for c in sorted(cnt,key=lambda x:(len(x),x)):
    print(c, dict(cnt[c].most_common(4)))
