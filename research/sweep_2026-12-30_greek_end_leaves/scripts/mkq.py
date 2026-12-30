import json,re
N=json.load(open('n.json')); Q=[]
for v in N.values():
    d=v['d'][:230]
    if v['g'] and re.search(r'\b(VIII|IX|X) ?e ?(\(|siècle|s\.|-)',d): Q.append((10,v['s'],v['g'][-1],0,d[:80]))
Q.sort(key=lambda q:(q[1])); json.dump(Q,open('q.json','w'),ensure_ascii=False); print(len(Q),[q[1] for q in Q])
