import re,html,json
s=open('ec/list.html',encoding='utf8').read()
t=html.unescape(re.sub(r'<[^>]+>','\n',s)); t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
caps=[(m.start(),m.group(0)) for m in re.finditer(r'(Parchment|Paper)[^\n]*·[^\n]*',t)]
out=[]
for p,c in caps:
    k=re.findall(r'Codex (\d+)\((\d+)\)',t[:p]); out.append((k[-1][0],c))
json.dump(out,open('ec/list.json','w'))
for a,b in out: print(a,'|',b[:140])
