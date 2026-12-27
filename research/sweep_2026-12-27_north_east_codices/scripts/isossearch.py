import re,glob,html,os
P=re.compile(r"cipher|cypher|cryptogr|cryptic|ogh?am|secret (?:writing|alphabet|script|letter)|undecipher|unintelligib|unidentified (?:script|character|writing)|indecipher|strange (?:character|letter|alphabet)|unknown (?:character|script|alphabet)|bricriu",re.I)
n=0;nt=0
for f in sorted(glob.glob('isos/ms/*.html')):
    t=open(f,encoding='utf-8',errors='replace').read(); i=t.find('IIIF Manifest'); t=re.sub(r'<script.*?</script>','',t[max(i,0):],flags=re.S)
    x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))); nt+=len(x)>1500
    last=-999
    for m in P.finditer(x):
        if m.start()-last<220: continue
        last=m.start(); n+=1; print(os.path.basename(f)[:-10],'|',x[max(0,m.start()-110):m.start()+150])
print(n,'hits;',nt,'pages with description text')
