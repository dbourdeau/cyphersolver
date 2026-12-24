"""Writes held.json, attach.json, messages.json of lane mexico5 from items.py. ready.json is empty: no new unread system was found."""
import json,os
from items import H,V
from attach import A
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def url(s): return V+s.replace('.','/')+'/'+s+'.0001.jpg'
def W(f,x): open(f,'w',encoding='utf8',newline='\n').write(json.dumps(x,ensure_ascii=False,indent=1)+'\n')
held=[];msg=[]
for t,k,r,S in H:
    S=sorted(set(S),key=lambda s:[int(x) if x.isdigit() else 0 for x in s.split('.')])
    held.append(dict(title=t,shelfmark='CEHM-Carso, '+', '.join(S),link=url(S[0]),reason=r,kind=k))
    msg.append(dict(system=t,status=k,messages=[dict(shelfmark='CEHM-Carso, '+s,link=url(s)) for s in S],grouping='One key per item unless the reason says otherwise.'))
att=[]
for i,t,S,e in A:
    att.append(dict(id=i,title=t,shelfmark='CEHM-Carso, '+', '.join(S),link=url(S[0]),messages=[dict(shelfmark='CEHM-Carso, '+s,link=url(s)) for s in S],evidence=e))
W('ready.json',[]);W('held.json',held);W('attach.json',att);W('messages.json',msg)
print(len(held),'held',sum(len(m['messages']) for m in msg),'messages',len(att),'attach')
