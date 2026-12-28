import json,re,sys,collections
sys.stdout.reconfigure(encoding='utf-8'); R='C:/Users/dbour/cypher-wt-oldest/research/'
O=json.load(open('../w3_hsp/early.json',encoding='utf-8'))
seen=set(re.findall(r'(?:bsb)?(\d{8})',open(R+'sweep_2026-12-26_munich_early/seen.jsonl',encoding='utf-8').read())); print('seen',len(seen))
import os
p=R+'sweep_2026-12-26_vatican_munich_inner/'; 
T=[]; 
for i,o in O.items():
    if o['rep']!='Bayerische Staatsbibliothek': continue
    m=next((a for a,b in o['dg'] if a),None)
    if not m: continue
    b=re.search(r'bsb(\d+)',m).group(1)
    if b in seen: continue
    d=' '.join(o['dt'] or []); c=[int(x) for t in re.findall(r'((?:\d+\./)?\d+\.)\s*Jh',d) for x in re.findall(r'\d+',t)]+[int(x)//100+1 for x in re.findall(r'\b(\d{3,4})\b',d)]
    late=max(c) if c else 99; T.append((min(c) if c else 99,late,o['sh'],b,d,(o['ti'] or '')[:80],o['lv']))
T.sort(); print(len(T)); print(collections.Counter(t[0] for t in T)); print(T[:5],T[400:403]); json.dump(T,open('todo.json','w',encoding='utf-8'),ensure_ascii=False)
