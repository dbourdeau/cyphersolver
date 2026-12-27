import re,sys,os
R=re.compile(r"(?i)undecipher|not (been )?decipher|unintelligib|meaningless|jumble|cryptogra|cryptic|at random|no meaning|without meaning|cannot (be )?(read|explain|interpret|make)|unable to (read|explain|interpret|decipher)|baffl|puzzl|enigma|unexplained|riddle|no sense|backwards|confused")
for f in sys.argv[1:]:
    t=open(f,encoding='utf8',errors='replace').read(); t=re.sub(r'-\s*\n+\s*','',t); t=re.sub(r'\s+',' ',t); last=-999; o=[]
    for m in R.finditer(t):
        if m.start()-last<250: continue
        c=t[max(0,m.start()-260):m.end()+200]
        if not re.search(r'(?i)inscri|letters|legend|stamp',c): continue
        last=m.start(); o.append((m.group(0),c))
    print('=====',os.path.basename(f)[:50],len(t),len(o))
    for g,c in o: print('  [%s] %s'%(g,c))
