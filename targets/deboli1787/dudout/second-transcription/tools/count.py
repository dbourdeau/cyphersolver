import re,sys
t=open(sys.argv[1]).read()
t='\n'.join(l for l in t.splitlines() if not l.startswith('#'))
toks=re.findall(r'\{[^}]*\}|‹[^›]*›|\[[^\]]*\]|[^\s,.;:!?()«»]+',t)
c={'s':0,'p':0,'r':0,'i':0}
for x in toks:
    k='p' if x[0]=='{' else 'i' if x[0]=='‹' else 'r' if x[0]=='[' else 's'
    c[k]+=len(x.strip('{}‹›[]').split())
n=sum(c.values()); print(sys.argv[1],'mots',n,'sûrs',c['s'],'prob',c['p'],'rest',c['r'],'irr',c['i'],'lu',round((c['s']+c['p'])/(n-c['r']),3))
