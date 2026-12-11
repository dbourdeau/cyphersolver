import sys,re
for f in sys.argv[1:]:
    lines=groups=doubt=cw=clear=0; bad=[]
    for ln in open(f,encoding='utf-8'):
        ln=ln.split('#')[0].strip()
        if not ln: continue
        tag,rest=(ln.split(None,1)+[''])[:2]
        clear+=len(re.findall(r'\{[^}]*\}',rest)); rest=re.sub(r'\{[^}]*\}','',rest)
        toks=rest.split()
        if tag.endswith('CW'): cw+=1
        else: lines+=1
        for t in toks:
            if not re.fullmatch(r'[\^~]?(\d\??)+(_[a-z])?',t): bad.append((tag,t))
            groups+=1; doubt+= '?' in t
    print(f,'lines',lines,'catchword lines',cw,'groups (incl. catchwords)',groups,'doubtful groups',doubt,'clear-word insertions',clear,'malformed',bad)
