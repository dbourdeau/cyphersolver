import re,random,json,hashlib
src='./targets/spens1626/reading.md'
t=open(src).read().split('## Context notes')[0]
t=t[t.index('## 1.'):]
t=re.sub(r'\[ms\.[^\]]*\]','',t); t=re.sub(r'\[\*057R[^\]]*\]','',t)
t=t.replace('[Hugh Mowat, *de Monte Alto*]','').replace('[Marshal Bassompierre]','')
t=t.replace('*','').replace('`','').replace('> ','').replace('>','')
t=t.replace('[115?/125]','[115]').replace('[pecunia-um?]','[pecunia]').replace('amb[29?][29?]ioso','ambitioso')
t=re.sub(r'\(R0002227[^)]*\)','',t)
codes=sorted(set(re.findall(r'\[(\d{3,4})',t)),key=int)
r=random.Random(20261222); lab=['W%02d'%i for i in range(1,len(codes)+1)]; r.shuffle(lab)
m=dict(zip(codes,lab))
def f(x):
    s=x.group(2) or ''
    return '['+m[x.group(1)]+(' +ending "'+s.strip('^')+'"' if s.strip('^?') else '')+']'
t=re.sub(r'\[(\d{3,4})\??(\^[^\]]*)?\]',f,t)
t=t.replace('[conditionem]','conditionem').replace('[pecunia]','pecunia').replace('conditionem um','conditionem')
open('masked.txt','w').write(t); json.dump(m,open('labels-PRIVATE.json','w'),indent=0)
print(len(codes)); print(re.findall(r'\[[^W][^\]]*\]',t)); print(re.findall(r'\d{3,}',t))
